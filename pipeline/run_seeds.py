"""
We repeat the training of the deep agents ( for both the full and ablated surface) with different seeds, to measure how much of
the results comes from training variability. (We are basically sweeping the seeds to look for robustness of the results)

For each simulator, hedging problem and seed, we retrain the full agent and the agent without IV inputs with
identical settings except the seed, which now fixes both the initial weights and the mini-batch order.
HedgingExperiment now uses the same protocol (initial weights from 1000 + 0, batch order from 0), so the default
strategies trained by run_comparison.py / run_backtest.py are exactly what we call "seed 0" of this protocol and enter the
summaries as such. (We specify that in a dumb fashion, the strategies trained before this change fixed only the batch order and were selected on the
smooth no-trade rule, thus we retrained them before doing this and we did not use the cached saves.)

We also note that the outputs go to new folders only:
    models/<version>/<problem>/seeds/deep_agent[_no_iv]_s<seed>.pt
    data/results/seeds/train/<version>__<problem>__s<seed>.csv     training histories
    data/results/seeds/eval_*.csv, summary_*.csv, summary.md

Usage (from the project root):
    python pipeline/run_seeds.py train --version wrds_2022 --setup straddle_with_call84 [--tc-options 0.5] --seeds 1 2 3 4
    python pipeline/run_seeds.py evaluate          # simulated test paths and both backtests, all seeds

--standardize: agents with standardized inputs (DeepHedgingAgent(standardize=True), mean and sd of each
feature over the training paths). All seeds are new (default 0-4, no original run), the files end in _std.pt
and the results go to data/results/seeds_std/. Example:
    python pipeline/run_seeds.py train --standardize --version wrds_2022 --setup straddle_with_call84 --seeds 0 1 2 3 4
    python pipeline/run_seeds.py evaluate --standardize --versions wrds_2022 --seeds 0 1 2 3 4

--dropout: agents trained with active dropout (rate dropout_par of the config; the original code defines dropout
but never activates it). As with --standardize, all seeds are new (no original run), the files end in _drop.pt
and the results go to data/results/seeds_drop/. Example:
    python pipeline/run_seeds.py train --dropout --version wrds_2022 --setup straddle_with_call84 --seeds 0 1 2 3 4
    python pipeline/run_seeds.py evaluate --dropout --seeds 0 1 2 3 4
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
import torch

from src.models.deep_agent import DeepHedgingAgent, no_iv_feature_idx
from src.models.experiment import NO_IV_AGENT, NO_IV_FILE, HedgingExperiment
from src.models.training import hedging_statistics, predict, train_model
from src.utils import DATA_DIR, load_config, loss_value, simulation_settings

OUT = DATA_DIR / "results" / "seeds"
# These two switches are changed at the bottom of the file from the command line
STD = False  # set by standardize
DROP = False  # set by dropout
VERSIONS = ["wrds_2022", "wrds_sp_2022"]
SEEDS = [
    1,
    2,
    3,
    4,
]  # seed 0 is the strategy already trained by the main pipelines so we dont include it here
FULL = "Deep RL agent"
DAILY = {
    "wrds_2022": "wrds",
    "wrds_sp_2022": "wrds_sp",
}  # these are for the coefficient series used in the backtest


# These are just functions for naming sense and clarity
# We set up the experiment of one simulator and one hedging problem, with the option cost we want
def setup_experiment(version, setup, tc_options=None):
    comp = load_config("config_comparison.yml")["comparison"]
    cfg = load_config(comp["setups"][setup])["agent"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    default_tc = settings["tc_options"]
    tc = default_tc if tc_options is None else tc_options
    settings["tc"] = [settings["tc"][0], tc / 100]
    # Strategies trained with a non-default option cost live in their own folder (e.g. "__tcO0.5")
    tag = (
        f"__tcO{tc:g}"
        if (cfg["hedging_instruments_maturity"] and tc != default_tc)
        else ""
    )
    return HedgingExperiment(version, cfg, settings, tag=tag), cfg, tc


# The file name of the agent of a given seed, e.g. deep_agent_no_iv_s3_std.pt
def seed_file(exp, seed, no_iv):
    return (
        exp.model_dir
        / "seeds"
        / f"deep_agent{'_no_iv' if no_iv else ''}_s{seed}{variant_suffix()}.pt"
    )


# The suffix marks the variants, so their files never overwrite the standard ones
def variant_suffix():
    return f"{'_std' if STD else ''}{'_drop' if DROP else ''}"


# We build a new, untrained agent
def new_agent(exp, n_features, no_iv, train_features=None):
    """Same agent as HedgingExperiment._new_agent. If standardize is on, we get an agent with standardized inputs
    whose mean and sd are computed on the training features. Likewise,  with dropout on, an agent whose dropout layers
    are active during training (rate dropout_par of the config, which was switched off by model.eval() in predict).
    """
    if not (STD or DROP):
        return exp._new_agent(
            n_features, no_iv
        )  # this is just the standard agent, exactly as in the main pipelines
    c = exp.cfg
    m = DeepHedgingAgent(
        n_features=n_features,
        n_assets=exp.n_assets,
        nbs_units=c["nbs_units"],
        dropout=c["dropout_par"],
        network=c["network"],
        apply_dropout=DROP or c.get("apply_dropout", False),
        initial_threshold=c.get("agent_initial_threshold", 0.001),
        sharpness=c.get("sharpness", 1000.0),
        feature_idx=no_iv_feature_idx(n_features) if no_iv else None,
        standardize=STD,
    )
    if STD and train_features is not None:
        m.set_standardization(
            train_features
        )  # note that the mean and sd come from the training paths only (we dont want data leakage)
    return m


# The risk measure of each problem: CVaR95 for the stock + call problem, MSE for the stock-only problem
def stat_fn(cfg):
    if cfg["loss_type"] == "CVaR":
        return "CVaR95", lambda e: loss_value(e, "CVaR", 0.95)
    return "MSE", lambda e: float(np.mean(e**2))


# Now we go onto the training
# We train the full and the ablated agent for every seed we are given
def stage_train(version, setup, tc_options, seeds, threads):
    torch.set_num_threads(
        threads
    )  # few threads per run, so that several runs can go in parallel. This was suggested by AI! basically I can choose how many cores on to use for each computational thread, and thus have multiple strats in parallel!
    exp, cfg, _ = setup_experiment(version, setup, tc_options)
    exp.prepare_data()
    nf = exp.splits["train"]["features"].shape[
        2
    ]  # This is just the number of input features
    (OUT / "train").mkdir(parents=True, exist_ok=True)
    for seed in seeds:
        for no_iv in (False, True):
            path = seed_file(exp, seed, no_iv)
            if (
                path.exists()
            ):  # we skip what is already trained, so a run can be restarted
                print(f"{path} exists", flush=True)
                continue
            torch.manual_seed(1000 + seed)  # These are the initial weights
            model = new_agent(exp, nf, no_iv, exp.splits["train"]["features"])
            print(
                f"[{version} {exp.problem}{exp.model_dir.name[len(exp.problem):]}] seed {seed} "
                f"{'no IV' if no_iv else 'full'}",
                flush=True,
            )
            # We highlight that the seed passed to train_model fixes the mini-batch order
            hist = train_model(
                model,
                exp.splits,
                cfg,
                exp.settings,
                path,
                seed=seed,
                log=lambda *a: None,
            )
            name = f"{version}__{exp.model_dir.name}__s{seed}{'_no_iv' if no_iv else ''}{variant_suffix()}.csv"
            hist.to_csv(OUT / "train" / name, index=False)
            print(
                f"    best valid {hist.valid_loss.min():.4f} (epoch {int(hist.valid_loss.idxmin()) + 1})",
                flush=True,
            )


# Now onto the evaluation of robustness
# We load every trained agent of one experiment, for all seeds
def load_agents(exp, seeds):
    """{(seed, agent name): model} including the original strategies as seed 0 and without --standardize / --dropout."""
    nf = 16 + (exp.n_assets - 1)  # 16 features, plus the price of each hedging option
    out = {}
    fresh = STD or DROP  # the variants have no "seed 0" from the main pipelines
    for seed in (
        list(seeds) if fresh else [0] + [s for s in seeds if s != 0]
    ):  # we could have used enumerate? Gets tricky
        for no_iv, name in [(False, FULL), (True, NO_IV_AGENT)]:
            # Seed 0 is the file of the main pipelines, the other seeds are in the seeds/ folder
            f = (
                (exp.model_dir / (NO_IV_FILE if no_iv else "deep_agent.pt"))
                if (seed == 0 and not fresh)
                else seed_file(exp, seed, no_iv)
            )
            if not f.exists():
                continue
            m = new_agent(exp, nf, no_iv)
            m.load_state_dict(torch.load(f))
            out[(seed, name)] = m
    return out


# This is where we compare the full and the ablated agent, seed by seed and on average
def evaluate_set(errs, stat, groups=None, n_boot=2000, block=21, seed=0):
    """This is a per seed values and paired differences (ablated - full) comparison, plus the seed averaged difference with a
    bootstrap over test paths / inception days (blocks) applied jointly to all seeds."""
    from pipeline.run_backtest import circular_block_bootstrap

    # We keep the seeds for which both agents exist
    seeds = sorted(
        {s for s, _ in errs if (s, FULL) in errs and (s, NO_IV_AGENT) in errs}
    )
    rows = [
        {
            "seed": s,
            "full": stat(errs[(s, FULL)]),
            "no_iv": stat(errs[(s, NO_IV_AGENT)]),
        }
        for s in seeds
    ]
    per = pd.DataFrame(rows)
    per["diff"] = (
        per.no_iv - per.full
    )  # If this is positive then the IV information helps
    rng = np.random.default_rng(seed)
    n = len(errs[(seeds[0], FULL)])
    # We draw the bootstrap samples once, and use the same ones for every seed (so that the comparison is paired):
    #   simulated paths are independent and thus we resample single paths
    #   backtest straddles overlap in time and thus we resample blocks of consecutive inception days
    #   we have +-10% strikes and thus the straddles of the same day stay together inside the blocks
    if groups is None and block is None:
        idx = rng.integers(0, n, size=(n_boot, n))
    elif groups is None:
        idx = circular_block_bootstrap(n, block, n_boot, rng)
    else:
        codes, uniq = pd.factorize(pd.Series(groups), sort=True)
        members = [np.flatnonzero(codes == j) for j in range(len(uniq))]
        days = circular_block_bootstrap(len(uniq), block, n_boot, rng)
        idx = [np.concatenate([members[j] for j in row]) for row in days]
    # The bootstrap distribution of the difference averaged over the seeds
    boot = np.array(
        [
            np.mean(
                [
                    stat(errs[(s, NO_IV_AGENT)][i]) - stat(errs[(s, FULL)][i])
                    for s in seeds
                ]
            )
            for i in idx
        ]
    )
    # And the interval of the difference for each seed on its own
    per_ci = []
    for s in seeds:
        d = np.array(
            [stat(errs[(s, NO_IV_AGENT)][i]) - stat(errs[(s, FULL)][i]) for i in idx]
        )
        per_ci.append(np.percentile(d, [2.5, 97.5]))
    per["diff CI low"], per["diff CI high"] = [c[0] for c in per_ci], [
        c[1] for c in per_ci
    ]
    sd = per["diff"].std(ddof=1)
    # The following are just 97.5% quantile of the Student t with (number of seeds - 1) degrees of freedom, for the interval over seeds
    tq = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776, 6: 2.571}.get(len(seeds), 2.0)
    summary = {  # we save everything into a big final summary!
        "seeds": len(seeds),
        "full mean": per.full.mean(),
        "full sd": per.full.std(ddof=1),
        "full min": per.full.min(),
        "full max": per.full.max(),
        "no_iv mean": per.no_iv.mean(),
        "no_iv sd": per.no_iv.std(ddof=1),
        "no_iv min": per.no_iv.min(),
        "no_iv max": per.no_iv.max(),
        "diff mean": per["diff"].mean(),
        "diff sd": sd,
        # The seed-t interval treats each seed as one observation: it measures the training variability
        "diff seed-t CI low": per["diff"].mean() - tq * sd / np.sqrt(len(seeds)),
        "diff seed-t CI high": per["diff"].mean() + tq * sd / np.sqrt(len(seeds)),
        # The bootstrap interval measures the sampling variability of the test paths / straddles
        "diff boot CI low": np.percentile(boot, 2.5),
        "diff boot CI high": np.percentile(boot, 97.5),
        # And we count in how many seeds the IV information helps, and in how many significantly
        "seeds IV helps (diff > 0)": int((per["diff"] > 0).sum()),
        "seeds IV helps significantly": int((per["diff CI low"] > 0).sum()),
        "seeds IV hurts significantly": int((per["diff CI high"] < 0).sum()),
    }
    return per, summary


# We evaluate all seeds on the simulated test paths and on the backtests
def stage_evaluate(seeds, versions=VERSIONS):
    from src.data.backtest_builder import build_backtest, load_or_download

    OUT.mkdir(parents=True, exist_ok=True)
    # The three problems: stock only, stock + call at 2% option cost, stock + call at 0.5% option cost
    jobs = [
        ("straddle_underlying_only", None),
        ("straddle_with_call84", None),
        ("straddle_with_call84", 0.5),
    ]
    per_rows, sum_rows = [], []
    base_daily = pd.read_csv(
        DATA_DIR / "raw" / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    )
    # The historical straddles (cached), for the ATM backtest and the +-10% strike backtest
    contracts = {
        s: load_or_download(None, "2023-01-01", base_daily, s)[:2]
        for s in ["atm", "range"]
    }

    for version in versions:
        # Each simulator is evaluated with the betas of the surface fit it was estimated on
        daily = pd.read_csv(
            DATA_DIR / "raw" / DAILY[version] / "spx_jivr_daily_wrds.csv",
            parse_dates=["date"],
        )
        daily = daily.drop(
            columns=[c for c in daily.columns if c.startswith("h_")]
        )  # we dont want the conditional variances h
        for setup, tc in jobs:
            exp, cfg, tcv = setup_experiment(version, setup, tc)
            crit, stat = stat_fn(cfg)
            agents = load_agents(exp, seeds)
            with_call = exp.n_assets > 1
            # Which evaluations make sense for each problem: always the simulated test paths. Namely, the ATM backtest at
            # 2% option cost, the +-10% backtest for the stock-only problem and at 0.5% option cost
            evals = [("simulated", None)]
            if tcv == 2:
                evals.append(("backtest ATM", "atm"))
            if not with_call or tcv == 0.5:
                evals.append(("backtest +-10%", "range"))
            exp.prepare_data()
            for label, strikes in evals:
                if strikes is None:
                    data, groups, block = exp.splits["test"], None, None
                else:
                    c, h = contracts[
                        strikes
                    ]  # we now get the useful quantities such as the variances
                    data, info, _ = build_backtest(
                        version,
                        c,
                        h,
                        daily,
                        dict(exp.settings, gamma_floor=cfg.get("gamma_floor", 0.001)),
                        with_call,
                    )
                    groups = info.inception.values if strikes == "range" else None
                    block = 21
                # And finally we compute the hedging errors of every couple (seed, agent) on this evaluation set
                errs = {
                    k: predict(m, data, exp.settings, inference=True)["errors"]
                    for k, m in agents.items()
                }
                per, summ = evaluate_set(errs, stat, groups=groups, block=block)
                key = {
                    "simulator": version,
                    "problem": exp.problem,
                    "option cost %": tcv if with_call else np.nan,
                    "evaluation": label,
                    "criterion": crit,
                }
                per_rows += [{**key, **r} for r in per.to_dict("records")]
                sum_rows.append({**key, **summ})
                print(
                    f"{version} {exp.problem} tc={tcv} {label}: full {summ['full mean']:.3f}±{summ['full sd']:.3f}, "
                    f"no IV {summ['no_iv mean']:.3f}±{summ['no_iv sd']:.3f}, diff {summ['diff mean']:+.3f} "
                    f"[{summ['diff seed-t CI low']:+.3f}, {summ['diff seed-t CI high']:+.3f}] "
                    f"IV helps in {summ['seeds IV helps (diff > 0)']}/{summ['seeds']}",
                    flush=True,
                )
            del exp  # we free the memory of the simulated paths before the next problem (AI suggestion)
    per, summ = pd.DataFrame(per_rows), pd.DataFrame(
        sum_rows
    )  # we store all the info in a dataframe
    per.to_csv(OUT / "per_seed.csv", index=False)
    summ.to_csv(OUT / "summary.csv", index=False)
    cols = [
        "simulator",
        "problem",
        "option cost %",
        "evaluation",
        "criterion",
        "full mean",
        "full sd",
        "no_iv mean",
        "no_iv sd",
        "diff mean",
        "diff seed-t CI low",
        "diff seed-t CI high",
        "diff boot CI low",
        "diff boot CI high",
        "seeds IV helps (diff > 0)",
        "seeds IV helps significantly",
        "seeds IV hurts significantly",
    ]
    lines = [
        "# Seed repetitions: full vs no-IV deep agent\n",
        "diff = no-IV minus full (positive: IV information helps). seed-t CI: t-interval over seeds; "
        "boot CI: bootstrap over test paths / inception days of the seed-averaged difference.\n",
        summ[cols].round(4).to_string(index=False),
        "\n\n## Per seed\n",
        per.round(4).to_string(index=False),
    ]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print(
        summ[cols].round(3).to_string(index=False)
    )  # We create a table with the help of AI to put in the latex, I did not know you could automatize to this extent, pretty convenient and faster!


# Logically, to put the seed results in context, we also need the best benchmark on the same evaluation sets
def stage_benchmarks():
    """Best benchmark (daily or no-trade delta / delta-gamma) for every evaluation set of stage_evaluate,
    so that the seed results can be compared with it (benchmarks.csv)."""
    from src.data.backtest_builder import build_backtest, load_or_download

    base_daily = pd.read_csv(
        DATA_DIR / "raw" / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    )
    contracts = {
        s: load_or_download(None, "2023-01-01", base_daily, s)[:2]
        for s in ["atm", "range"]
    }  # Again we fetch all the needed data
    rows = []
    for version in VERSIONS:
        daily = pd.read_csv(
            DATA_DIR / "raw" / DAILY[version] / "spx_jivr_daily_wrds.csv",
            parse_dates=["date"],
        )
        daily = daily.drop(
            columns=[c for c in daily.columns if c.startswith("h_")]
        )  # we again drop the h_ columns otherwise we get future info for some models, which we dont want in the backtest
        for setup, tc in [
            ("straddle_underlying_only", None),
            ("straddle_with_call84", None),
            ("straddle_with_call84", 0.5),
        ]:
            exp, cfg, tcv = setup_experiment(version, setup, tc)
            crit, stat = stat_fn(cfg)
            exp.load_trained()
            bench = {
                k: m for k, m in exp.models.items() if "agent" not in k
            }  # here we want only the benchmarks, not all the agents
            with_call = exp.n_assets > 1
            # but of course we use the same evaluation sets as in stage_evaluate
            evals = (
                [("simulated", None)]
                + ([("backtest ATM", "atm")] if tcv == 2 else [])
                + (
                    [("backtest +-10%", "range")]
                    if (not with_call or tcv == 0.5)
                    else []
                )
            )
            exp.prepare_data()
            for label, strikes in evals:
                if strikes is None:
                    data = exp.splits["test"]
                else:
                    c, h = contracts[strikes]
                    data, _, _ = build_backtest(
                        version,
                        c,
                        h,
                        daily,
                        dict(exp.settings, gamma_floor=cfg.get("gamma_floor", 0.001)),
                        with_call,
                    )
                vals = {
                    k: stat(predict(m, data, exp.settings, inference=True)["errors"])
                    for k, m in bench.items()
                }
                best = min(
                    vals, key=vals.get
                )  # This just gets the benchmark with the lowest risk measure
                rows.append(
                    {
                        "simulator": version,
                        "problem": exp.problem,
                        "option cost %": tcv if with_call else np.nan,
                        "evaluation": label,
                        "criterion": crit,
                        "best benchmark": best,
                        "value": vals[best],
                    }
                )
                print(rows[-1], flush=True)
    pd.DataFrame(rows).to_csv(OUT / "benchmarks.csv", index=False)


# We choose the stage and the variant from the command line
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["train", "evaluate", "benchmarks"])
    ap.add_argument("--version", choices=VERSIONS)
    ap.add_argument(
        "--setup", choices=["straddle_underlying_only", "straddle_with_call84"]
    )
    ap.add_argument("--tc-options", type=float, default=None)
    ap.add_argument("--seeds", type=int, nargs="+", default=SEEDS)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument(
        "--standardize", action="store_true", help="agents with standardized inputs"
    )
    ap.add_argument(
        "--dropout",
        action="store_true",
        help="agents trained with active dropout (rate dropout_par)",
    )
    ap.add_argument("--versions", nargs="+", choices=VERSIONS, default=VERSIONS)
    a = ap.parse_args()
    # The variants switch the module settings and write their results to their own folder (This structure was suggested by AI)
    # (this block runs at module level, so these assignments change the global STD, DROP and OUT used above)
    if a.standardize:
        STD = True
        OUT = DATA_DIR / "results" / "seeds_std"
    if a.dropout:
        DROP = True
        OUT = DATA_DIR / "results" / ("seeds_std_drop" if STD else "seeds_drop")
    if a.stage == "train":
        stage_train(a.version, a.setup, a.tc_options, a.seeds, a.threads)
    elif a.stage == "evaluate":
        stage_evaluate(a.seeds, a.versions)
    else:
        stage_benchmarks()
