"""
We run the historical out-of-sample backtest on SPX straddles traded from January 2023 to May 2025
(and actually hedged until August 2025 at the latest).

Consequently, the previously defined strategies are trained on simulators estimated with information available before the test:
  * 'wrds_2022' : We use the JIVR model re-estimated on all observations from 1996-01-05 to 2022-12-30
                  (python -m src.features.jivr_estimation --end-date 2022-12-31 --out data/raw/wrds_2022)
  * 'original'  : We use the published JIVR model, 1996-2020 (strategies from run_comparison.py)
Naturally, the 1996-2025 'wrds' model is excluded because it is estimated on the test period.

THe results are kept in: data/results/backtest/ (performance tables, block-bootstrap intervals, hedging errors,
figure, summary.md).

We allow for variants for the (which are as in the reference study's backtest):
  --strikes range     namely, straddles at strikes within +-10% of the index (targets are 0.90 ... 1.10 x index and 1.00 = closest to the forward)
                      instead of one ATM straddle per day; bootstrap blocks are blocks of inception days
  --tc-options 0.5    which represents the option transaction cost in % (where the default is: cfgs/config_simulation.yml, 2%); the
                      stock + call strategies are then trained with that cost (models/<v>/<problem>__tcO0.5/)
  --train-only        which only trains the strategies needed by the variant (this is to run versions in parallel)
Results of a variant go to data/results/backtest_<strikes>_tcO<cost>/.

We have some conventions for the robustness of the backtest (which is evaluation only, the trained strategies are reused):
  --tau-clock calendar     The Greeks follow calendar days / 365 (the clock of the surface fit) instead of trading days / 252
  --selection ex_ante      We keep every contract selected at inception (which means that stale quotes are forward-filled) instead of
                           dropping contracts with missing quotes later in their life (ex-post condition)
  --liquidate-underlying   We also charge the cost of closing the stock position at the trading horizon
For each non-default choice we add a suffix to the output folder so that it is more easily recognizable. Bootstrap intervals are reported for
blocks of 21, 63 and 126 inception days (with 63-day straddles started daily overlapping heavily).
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.data.backtest_builder import HORIZON, build_backtest, load_or_download
from src.models.experiment import NO_IV_AGENT, HedgingExperiment
from src.models.training import hedging_statistics, predict
from src.utils import DATA_DIR, load_config, loss_value, simulation_settings

OUT = DATA_DIR / "results" / "backtest"
START = "2023-01-01"
VERSIONS = {
    "wrds_2022": "JIVR 1996-2022 (the all pre-test observations)",
    "original": "JIVR 1996-2020 (the published model)",
}
# Market of the backtest; pipeline/run_smi.py replaces these four to run the same backtest on the SMI
DAILY_FILE = DATA_DIR / "raw" / "wrds" / "spx_jivr_daily_wrds.csv"
LOADER = load_or_download
TITLE = "Historical backtest, SPX straddles from 2023"


# We define a circular block bootstrap, at first we define random block starts for the inception dates,
# then we wrap around till the end of the sample and then we cap it at n. Basically we get which observation to include in each bootstrap sample
def circular_block_bootstrap(n, block, n_boot, rng):
    starts = rng.integers(
        0, n, size=(n_boot, int(np.ceil(n / block)))
    )  # drawing random starting positions from the blocks (n_boot is the bootstrap length)
    idx = (starts[:, :, None] + np.arange(block)[None, None, :]).reshape(n_boot, -1)[
        :, :n
    ]  # This .reshape puts everything into one row per bootstrap sample
    return idx % n  # With no remainder the block becomes circular because it wraps to 0


# This function estimates confidence intervals for the risk measure of each strategy,by applying the indices defined before.
def interval(errors_a, errors_b, stat, block=21, n_boot=2000, seed=0, groups=None):

    rng = np.random.default_rng(seed)
    if groups is None:
        idx = circular_block_bootstrap(len(errors_a), block, n_boot, rng)
    else:
        codes, uniq = pd.factorize(pd.Series(groups), sort=True)
        members = [np.flatnonzero(codes == j) for j in range(len(uniq))]
        days = circular_block_bootstrap(len(uniq), block, n_boot, rng)
        idx = [np.concatenate([members[j] for j in row]) for row in days]
    a = np.array([stat(errors_a[i]) for i in idx])
    d = np.array([stat(errors_a[i]) - stat(errors_b[i]) for i in idx])
    return np.percentile(a, [2.5, 97.5]), np.percentile(d, [2.5, 97.5])


BLOCKS = [21, 63, 126]


# This is the main function which is the substantial backtest, we will go into detail for each of the section of this function.
def main(
    user,
    retrain,
    strikes="atm",
    tc_options=None,
    versions=None,
    train_only=False,
    tau_clock="trading",
    selection="ex_post",
    liquidate_underlying=False,
):
    # We fetch from the config_simulation the settings, setting the transaction costs and how to save and name the output file specifying the variant
    settings = simulation_settings(load_config("config_simulation.yml"))
    settings["liquidate_underlying"] = liquidate_underlying
    default_tc = settings["tc_options"]
    tc_options = default_tc if tc_options is None else tc_options
    settings["tc"] = [settings["tc"][0], tc_options / 100]
    out = (
        OUT
        if (strikes == "atm" and tc_options == default_tc)
        else OUT.parent / f"{OUT.name}_{strikes}_tcO{tc_options:g}"
    )
    variant = (
        ("_tau" + tau_clock if tau_clock != "trading" else "")
        + ("_" + selection if selection != "ex_post" else "")
        + ("_liqS" if liquidate_underlying else "")
    )
    if variant:
        out = out.parent / (out.name + variant)
    out.mkdir(parents=True, exist_ok=True)
    versions = versions or list(VERSIONS)
    # We then fetch the comparison and the jivr daily model
    comp = load_config("config_comparison.yml")["comparison"]
    daily = pd.read_csv(DAILY_FILE, parse_dates=["date"])
    # This is for the parallel training and trains only the policies a variant needs to then stop
    if train_only:
        for setup, cfg_file in comp["setups"].items():
            cfg = load_config(cfg_file)["agent"]
            tag = (
                f"__tcO{tc_options:g}"
                if (cfg["hedging_instruments_maturity"] and tc_options != default_tc)
                else ""
            )
            for version in versions:
                exp = HedgingExperiment(version, cfg, settings, tag=tag)
                if retrain or not exp.models_exist():
                    print(
                        f"Training on simulator '{version}' - {setup}{tag}", flush=True
                    )
                    exp.run(train_deep_agent=True)
                    exp.fit_deep_agent(no_iv=True)
                    exp.histories[NO_IV_AGENT].to_csv(
                        exp.result_dir / "history_Deep_RL_agent_no_IV.csv", index=False
                    )
        return
    # We then specify the contracts since the START date that are downloadable and save them in a summary
    print("1) Historical contracts")
    contracts, hist, skipped = LOADER(user, START, daily, strikes)
    print(
        f"  {len(contracts)} straddles, inception {contracts.inception.min().date()} -> "
        f"{contracts.inception.max().date()}; skipped days: {skipped}"
    )
    contracts.assign(maturity_td=contracts.maturity_td).describe(include="all").to_csv(
        out / "contracts_summary.csv"
    )
    # From here on we first load or train the policies
    rows, boots, all_errors, by_m, stale_rows = [], [], {}, [], []
    for setup, cfg_file in comp["setups"].items():
        cfg = load_config(cfg_file)["agent"]
        with_call = len(cfg["hedging_instruments_maturity"]) > 0
        tag = f"__tcO{tc_options:g}" if (with_call and tc_options != default_tc) else ""
        loss = cfg["loss_type"]
        stat = (
            (lambda e: loss_value(e, "CVaR", 0.95))
            if loss == "CVaR"
            else (lambda e: np.mean(e**2))
        )
        for version in versions:
            label = VERSIONS[version]
            exp = HedgingExperiment(version, cfg, settings, tag=tag)
            if (version != "original" or tag) and (retrain or not exp.models_exist()):
                print(f"2) Training on simulator '{version}' - {setup}")
                exp.run(train_deep_agent=True)
            else:
                exp.load_trained()
            # To then build the backtest
            data, info, dropped = build_backtest(
                version,
                contracts,
                hist,
                daily,
                dict(settings, gamma_floor=cfg.get("gamma_floor", 0.001)),
                with_call,
                tau_clock=tau_clock,
                selection=selection,
            )
            # So that we can afterwards highlight the stale quotes
            stale = (
                info.stale_days_straddle.sum() / (2 * (HORIZON + 1) * len(info)),
                (
                    info.stale_days_call.sum() / ((HORIZON + 1) * len(info))
                    if with_call
                    else 0.0
                ),
            )
            print(
                f"  [{version}] {setup}: {len(info)} straddles in the backtest (dropped: {dropped}); "
                f"stale quote-days: straddle legs {100 * stale[0]:.2f}%, hedge call {100 * stale[1]:.2f}%"
            )
            stale_rows.append(
                {
                    "problem": exp.problem,
                    "simulator": version,
                    "straddles": len(info),
                    **dropped,
                    "stale straddle quote-days %": 100 * stale[0],
                    "stale call quote-days %": 100 * stale[1],
                }
            )
            # But more importantly run the strategies to get the losses and statistics!
            p0 = data["portfolio_value"][:, 0]
            errs = {}
            groups = info.inception.values if strikes != "atm" else None
            for name, model in exp.models.items():
                res = predict(model, data, settings, inference=True)
                stats = hedging_statistics(res, cfg["riskaversion"])
                e = res["errors"]
                errs[name] = e
                rows.append(
                    {
                        "problem": exp.problem,
                        "simulator": version,
                        "trained on": label,
                        "strategy": name,
                        "option cost %": tc_options if with_call else np.nan,
                        "straddles": len(e),
                        **stats,
                        "Mean loss / P0": np.mean(e / p0),
                        "CVaR95 / P0": loss_value(e / p0, "CVaR", 0.95),
                    }
                )
                if "target_moneyness" in info:
                    for m, sel in info.groupby("target_moneyness").indices.items():
                        by_m.append(
                            {
                                "problem": exp.problem,
                                "simulator": version,
                                "strategy": name,
                                "target moneyness": m,
                                "straddles": len(sel),
                                "MSE": np.mean(e[sel] ** 2),
                                "CVaR95": loss_value(e[sel], "CVaR", 0.95),
                                "Avg P&L": -e[sel].mean(),
                                "Avg premium P0": p0[sel].mean(),
                            }
                        )
            # When that is over, we can now compare the strategies!
            bench = [k for k in errs if "no-trade" in k][0]
            pairs = [(name, bench) for name in errs]
            best = min(
                (k for k in errs if "agent" not in k), key=lambda k: stat(errs[k])
            )
            if (
                best != bench and strikes != "atm"
            ):  # noting that also range variants are against the best benchmark
                pairs += [(name, best) for name in errs if "agent" in name]
            daily_bench = [k for k in errs if "(daily)" in k][
                0
            ]  # And that neural policies can also be compared against the daily hedge
            pairs += [
                (name, daily_bench)
                for name in errs
                if "agent" in name and (name, daily_bench) not in pairs
            ]
            if (
                NO_IV_AGENT in errs
            ):  # Without forgetting about comparting ablated minus full agent
                pairs.append((NO_IV_AGENT, "Deep RL agent"))
            for name, ref in pairs:
                e = errs[name]
                for (
                    block
                ) in (
                    BLOCKS
                ):  # We can then use the interval function defined before to get CI
                    ci, diff = interval(e, errs[ref], stat, block=block, groups=groups)
                    boots.append(
                        {
                            "problem": exp.problem,
                            "simulator": version,
                            "strategy": name,
                            "criterion": "CVaR95" if loss == "CVaR" else "MSE",
                            "block": block,
                            "value": stat(e),
                            "CI low": ci[0],
                            "CI high": ci[1],
                            "vs": ref,
                            "diff CI low": diff[0] if name != ref else np.nan,
                            "diff CI high": diff[1] if name != ref else np.nan,
                        }
                    )
            all_errors[(setup, version)] = (info.inception.values, errs, p0)
    # We save the perfomance and the bootstrap
    perf, boot = pd.DataFrame(rows), pd.DataFrame(boots)
    if strikes == "atm" and tc_options == default_tc:
        perf = perf.drop(
            columns="option cost %"
        )  # Only in this case we keep the original file layout
    perf.to_csv(out / "backtest_performance.csv", index=False)
    boot.to_csv(out / "backtest_bootstrap.csv", index=False)
    pd.DataFrame(stale_rows).to_csv(out / "backtest_sample.csv", index=False)
    if by_m:
        pd.DataFrame(by_m).to_csv(out / "backtest_by_moneyness.csv", index=False)
    np.savez_compressed(
        out / "backtest_errors.npz",
        **{
            f"{s}|{v}|{k}": e
            for (s, v), (_, errs, _) in all_errors.items()
            for k, e in errs.items()
        },
    )

    # This is a plot of the hedging error by inception date (the average over the strikes of a date in the range variant)
    fig, axes = plt.subplots(1, len(comp["setups"]), figsize=(12, 3.6), squeeze=False)
    for ax, setup in zip(axes[0], comp["setups"]):
        dates, errs, _ = all_errors[(setup, versions[0])]
        for name, e in errs.items():
            s = pd.Series(e).groupby(pd.to_datetime(dates)).mean()
            ax.plot(s.index, s.values, lw=0.8, label=name)
        ax.axhline(0, color="k", lw=0.5)
        ax.set_title(setup.replace("_", " "))
        ax.set_ylabel("hedging error (index = 100 at inception)")
    axes[0, 0].legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(out / "backtest_errors_by_inception.png", dpi=130)
    plt.close(fig)
    # Finally, we get all the ingredients to then store in the summary MD!
    cols = [
        "simulator",
        "strategy",
        "straddles",
        "Avg P&L",
        "Std P&L",
        "MSE",
        "CVaR95",
        "Avg cost",
        "Rebalancing underlying %",
        "Mean loss / P0",
        "CVaR95 / P0",
    ]
    lines = [
        f"# {TITLE}\n",
        f"Inceptions {contracts.inception.min().date()} to {contracts.inception.max().date()}, "
        f"horizon {HORIZON} trading days, observed index and option mid-quotes. "
        f"Strikes: {strikes}; option cost {tc_options:g}%; maturity clock {tau_clock}; "
        f"contract selection {selection}; stock liquidated at a cost: {liquidate_underlying}.\n",
        "## Sample and stale quotes\n",
        pd.DataFrame(stale_rows).round(3).to_string(index=False),
        "\n",
    ]
    for prob, g in perf.groupby("problem", sort=False):
        lines += [f"## {prob}\n", g[cols].round(4).to_string(index=False), "\n"]
    lines += [
        f"## Block-bootstrap intervals (paired, blocks of {', '.join(map(str, BLOCKS))} inception days)\n",
        boot.round(4).to_string(index=False),
    ]
    if by_m:
        lines += [
            "\n## By target moneyness\n",
            pd.DataFrame(by_m).round(4).to_string(index=False),
        ]
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print(
        perf[
            [
                "problem",
                "simulator",
                "strategy",
                "straddles",
                "Avg P&L",
                "MSE",
                "CVaR95",
                "Avg cost",
            ]
        ]
        .round(4)
        .to_string()
    )
    print(boot.round(4).to_string())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=None, help="WRDS username (default: PGUSER or the pgpass file)")
    ap.add_argument("--retrain", action="store_true")
    ap.add_argument("--strikes", choices=["atm", "range"], default="atm")
    ap.add_argument(
        "--tc-options",
        type=float,
        default=None,
        help="option cost in %% (default: config)",
    )
    ap.add_argument("--versions", nargs="+", choices=list(VERSIONS), default=None)
    ap.add_argument("--train-only", action="store_true")
    ap.add_argument("--tau-clock", choices=["trading", "calendar"], default="trading")
    ap.add_argument("--selection", choices=["ex_post", "ex_ante"], default="ex_post")
    ap.add_argument("--liquidate-underlying", action="store_true")
    a = ap.parse_args()
    main(
        a.user,
        a.retrain,
        a.strikes,
        a.tc_options,
        a.versions,
        a.train_only,
        a.tau_clock,
        a.selection,
        a.liquidate_underlying,
    )
