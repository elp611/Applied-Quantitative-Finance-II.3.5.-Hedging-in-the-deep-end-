"""
We run a sensitivity analysis on the daily IV-surface fit, giving it a stronger prior (src/data/surface_prior_variant.py).

We leave the baseline pipeline (wrds_download.py -> jivr_estimation.py -> data versions 'wrds', 'wrds_2022')
untouched. This script builds two additional data versions from the same quote cache:
    wrds_sp        stronger-prior betas, JIVR estimated on 1996-2025   (counterpart of 'wrds')
    wrds_sp_2022   stronger-prior betas, JIVR estimated on 1996-2022   (counterpart of 'wrds_2022')
and repeats the hedging experiments on them. Everything is written to new folders:
    data/raw/wrds_sp*/, data/processed/wrds_sp*/, models/wrds_sp*/, data/results/wrds_sp*/,
    data/results/strong_prior/  (comparison tables, figure, summary.md)

"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import matplotlib

matplotlib.use(
    "Agg"
)  # we only save the figures to files, so we do not need a window to display them
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.data.surface_prior_variant import (
    DEFAULT_CACHE,
    daily_statistics,
    fit_sequential,
    series_diagnostics,
)
from src.data.wrds_download import BETAS
from src.utils import DATA_DIR, load_config, loss_value, simulation_settings

RAW = DATA_DIR / "raw"
OUT = DATA_DIR / "results" / "strong_prior"
# These are the two choices of the variant: how much stronger the prior is, and the extra prior on beta_4
SCALE = 10.0  # prior precision x 10 (Lambda / 10)
BETA4_VAR = 1.0e-4  # prior beta_4 ~ N(beta_4,t-1, 1e-4 / SCALE), same variance as the beta_5 prior
# The values we try in the calibration grid (None = no prior on beta_4, as in the paper)
GRID_SCALE = [1, 3, 10, 30, 100, 300, 1000]
GRID_B4 = [None, 1.0e-4]
# For each new data version, the last day used in the estimation (None = the whole sample)
VERSIONS = {"wrds_sp": None, "wrds_sp_2022": "2022-12-31"}
START = "2023-01-01"  # first inception day of the backtest


# We load the published beta series of the original repository, which we use as the reference
def reference_betas():
    ref = pd.read_csv(RAW / "original" / "Time_series_of_betas_random.csv")
    # the original files mix date formats, so we parse them in a day first
    ref.index = pd.DatetimeIndex(
        pd.to_datetime(ref.Dates, format="mixed", dayfirst=True), name="date"
    )
    return ref[BETAS]


# This measures how well a series of betas fits the observed implied volatilities
def ivrmse(st, B):
    """Average daily IV RMSE (vol. points) of coefficient series B on the quotes of the statistics."""
    # We find, for every day of B, its row in the daily statistics (-1 if that day is not there) and keep the found ones
    pos = pd.Index(pd.DatetimeIndex(st["date"])).get_indexer(B.index)
    keep = pos >= 0
    pos, b = pos[keep], B[BETAS].values[keep]
    # We do not need the individual quotes: the sum of squared errors of the fit is
    # SSE = Y'Y - 2 b'X'Y + b'X'X b, and we stored Y'Y, X'Y and X'X for every day.
    # np.einsum does these products for all days at once ("ti,ti->t" is a dot product for each day t)
    sse = (
        st["YtY"][pos]
        - 2 * np.einsum("ti,ti->t", b, st["XtY"][pos])
        + np.einsum("ti,tij,tj->t", b, st["XtX"][pos], b)
    )
    # Then the RMSE of each day is sqrt(SSE / n), and we average it over the days (in vol points)
    return 100 * np.mean(np.sqrt(np.maximum(sse, 0) / st["n"][pos]))


# We start the first stage: fitting
# This does the same as jivr_estimation.main, but on a daily table we pass in directly
def estimate_and_save(daily, out, end_date=None):
    """JIVR estimation (src/features/jivr_estimation.estimate, BIC selection as in the baseline);
    same output files and layout as jivr_estimation.main."""
    from src.features.jivr_estimation import ROWS, estimate

    # As in the baseline, the published parameters are the starting values and the fixed Theta pattern
    P2 = pd.read_csv(RAW / "original" / "Parameters_2.csv", index_col=0)
    P2.index = ROWS
    d = daily if end_date is None else daily[daily.date <= pd.Timestamp(end_date)]
    d = d.dropna(subset=BETAS + ["Ret_m_Rf_dvdy"]).reset_index(drop=True)
    print(
        f"Estimating JIVR on {len(d):,} days {d.date.min().date()} -> {d.date.max().date()} -> {out}",
        flush=True,
    )
    P, SE, cop, H, summ = estimate(
        d.date.values,
        d[BETAS].values,
        d.Ret_m_Rf_dvdy.values,
        P2,
        select=True,
        fixed_pattern=P2,
    )
    # We save the same files, with the same names, as the baseline versions, so load_inputs can read them
    out.mkdir(parents=True, exist_ok=True)
    P.to_csv(out / "Parameters_wrds.csv", index_label="Row")
    SE.to_csv(out / "Parameters_wrds_stderr.csv", index_label="Row")
    cop.to_csv(out / "Copula_wrds.csv")
    summ.to_csv(out / "Estimation_summary_wrds.csv")
    d = d.copy()
    d[[f"h_{c}" for c in BETAS] + ["h_SP500"]] = (
        H  # we add the filtered conditional variances
    )
    d.to_csv(out / "spx_jivr_daily_wrds.csv", index=False, date_format="%Y-%m-%d")
    dates = d.date.dt.strftime("%d-%b-%Y")
    pd.DataFrame({"Date": dates, "Ret_m_Rf_dvdy": d.Ret_m_Rf_dvdy}).to_csv(
        out / "SP500_wrds.csv", index=False
    )
    pd.concat([dates.rename("Dates"), d[BETAS]], axis=1).to_csv(
        out / "Time_series_of_betas_wrds.csv", index=False
    )
    h = pd.DataFrame(H, columns=BETAS + ["SP500"])
    h.insert(0, "Date", dates)
    h.to_csv(out / "Time_series_of_h_wrds.csv", index=False)
    print(
        P.round(4).to_string(),
        "\n",
        cop.round(2).to_string(),
        "\n",
        summ.to_string(),
        flush=True,
    )


# The first stage chooses the strength of the prior, fits the new betas, compares them and estimates the JIVR model
def stage_fit(cache, estimate=True):
    OUT.mkdir(parents=True, exist_ok=True)
    # The daily statistics enable us to redo the whole daily fit for any prior in seconds
    st = daily_statistics(range(1996, 2026), cache)
    ref = reference_betas()
    base = pd.read_csv(
        RAW / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    ).set_index("date")

    # calibration grid on 1996-2020 (the period of the published series)
    # For each prior we measure how rough the skew/smile betas are (sd of their daily changes) and how well the
    # surface still fits the quotes; we look for the prior whose roughness matches the published series
    rows = []
    for b4 in GRID_B4:
        for k in GRID_SCALE:
            B = fit_sequential(st, k, b4).loc[:"2020-12-31"]
            d = series_diagnostics(B, ref)
            rows.append(
                {
                    "scale": k,
                    "beta4_prior_var": b4 if b4 else np.nan,
                    **{f"roughness_{b}": d.loc["roughness", b] for b in BETAS[2:]},
                    **{f"ac1_{b}": d.loc["ac1_changes", b] for b in BETAS[2:]},
                    **{
                        f"corr_changes_ref_{b}": d.loc["corr_changes_ref", b]
                        for b in BETAS[2:]
                    },
                    "IVRMSE": B.fit_rmse.mean() * 100,
                }
            )
    grid = pd.DataFrame(rows)
    # We add the published series as the last row of the table, as the target to compare with
    rr = series_diagnostics(ref.loc[:"2020-12-31"]).loc["roughness"]
    grid.loc[len(grid)] = {
        "scale": np.nan,
        **{f"roughness_{b}": rr[b] for b in BETAS[2:]},
        **{
            f"ac1_{b}": series_diagnostics(ref).loc["ac1_changes", b] for b in BETAS[2:]
        },
        "IVRMSE": ivrmse(st, ref.loc[:"2020-12-31"]),
    }
    grid.to_csv(OUT / "calibration_grid.csv", index=False)
    print(grid.round(4).to_string(), flush=True)

    # we run the stronger-prior betas on 1996-2025, same daily-file layout as the baseline
    B = fit_sequential(st, SCALE, BETA4_VAR)
    B[[f"{b}_ols" for b in BETAS]] = st["b_ols"]
    B["atm_1m_prior"], B["atm_1y_prior"] = st["a1m"], st["a1y"]
    und = pd.read_csv(cache / "underlying.csv", parse_dates=["date"])
    daily = und.merge(B.reset_index(), on="date", how="inner")
    daily = daily[
        ["date", "close", "r_pct", "r_days", "q_pct", "log_return", "Ret_m_Rf_dvdy"]
        + BETAS
        + ["n_options", "fit_rmse"]
        + [f"{c}_ols" for c in BETAS]
        + ["atm_1m_prior", "atm_1y_prior"]
    ]
    # We check that only the betas changed: same days and same index prices as the baseline file. I did not know how .align worked and that it existed
    common = daily.set_index("date")["close"].align(base["close"], join="inner")
    assert np.allclose(*common) and len(common[0]) == len(
        base
    )  # We find the same days and prices as the baseline (sneakpeak into what we will see in the results)

    # Now onto the surface diagnostics: published series vs baseline vs stronger prior
    # We compare the three series on the published period (1996-2020) and on the new years (2021-2025)
    sp = daily.set_index("date")
    diag = []
    for label, S in [
        ("Published (reference)", ref),
        ("Baseline fit", base),
        ("Stronger prior", sp),
    ]:
        for period, lo, hi in [
            ("1996-2020", "1996", "2020-12-31"),
            ("2021-2025", "2021", "2025-12-31"),
        ]:
            x = S.loc[lo:hi]
            if (
                len(x) < 10
            ):  # the published series stops in 2020, so it has no 2021-2025 row
                continue
            d = series_diagnostics(x, None if label.startswith("Published") else ref)
            row = {
                "series": label,
                "period": period,
                "days": len(x),
                "IVRMSE": ivrmse(st, x),
            }
            for b in BETAS:
                row[f"roughness_{b}"] = d.loc["roughness", b]
                row[f"ac1_{b}"] = d.loc[
                    "ac1_changes", b
                ]  # if the autocorrelation is very negative we get zig zags in the betas
                # The correlations with the published series only exist where the two overlap (would be crazy otherwise)
                if "corr_level_ref" in d.index and period == "1996-2020":
                    row[f"corr_level_ref_{b}"] = d.loc["corr_level_ref", b]
                    row[f"corr_changes_ref_{b}"] = d.loc["corr_changes_ref", b]
            diag.append(row)
    pd.DataFrame(diag).to_csv(OUT / "surface_diagnostics.csv", index=False)
    print(pd.DataFrame(diag).round(4).T.to_string(), flush=True)
    plot_series(ref, base, sp)

    # and finally the JIVR estimation on the new betas, on both samples
    if estimate:
        for version, end in VERSIONS.items():
            estimate_and_save(daily, RAW / version, end)


# We plot beta_3, beta_4 and beta_5 of the three series over a crisis year and a calm year for comparison
def plot_series(ref, base, sp):
    fig, axes = plt.subplots(3, 2, figsize=(12, 8), sharex="col")
    windows = [("2008-07-01", "2009-06-30"), ("2018-01-01", "2018-12-31")]
    for i, b in enumerate(BETAS[2:]):  # one row per beta
        for j, (lo, hi) in enumerate(windows):  # one column per window
            ax = axes[i, j]
            ax.plot(ref.loc[lo:hi, b], color="tab:blue", lw=0.9, label="published")
            ax.plot(
                base.loc[lo:hi, b],
                color="tab:red",
                lw=0.7,
                alpha=0.8,
                label="baseline fit",
            )
            ax.plot(sp.loc[lo:hi, b], color="black", lw=0.9, label="stronger prior")
            ax.set_ylabel(
                b.replace("beta_", r"$\beta_") + "$"
            )  # turns "beta_3" into the LaTeX symbol, this is useful for the table
            if i == 0:
                ax.set_title(f"{lo[:4]}-{hi[:4]}" if lo[:4] != hi[:4] else lo[:4])
    axes[0, 0].legend(fontsize=8)
    fig.autofmt_xdate()
    fig.tight_layout()
    fig.savefig(OUT / "betas_strong_prior.png", dpi=150)
    plt.close(fig)


# Now onto stage 2: training
# The second stage trains the strategies on a stronger-prior simulator, exactly as for the baseline versions
def stage_train(version, tc_options=None, setups=None):
    from src.models.experiment import NO_IV_AGENT, HedgingExperiment

    comp = load_config("config_comparison.yml")["comparison"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    # The option transaction cost can be changed from the command line (e.g. 0.5%)
    default_tc = settings["tc_options"]
    tc = default_tc if tc_options is None else tc_options
    settings["tc"] = [settings["tc"][0], tc / 100]
    for setup in setups or comp["setups"]:
        cfg = load_config(comp["setups"][setup])["agent"]
        # Strategies trained with a non-default option cost are saved in their own folder (e.g. "__tcO0.5")
        tag = (
            f"__tcO{tc:g}"
            if (cfg["hedging_instruments_maturity"] and tc != default_tc)
            else ""
        )
        exp = HedgingExperiment(version, cfg, settings, tag=tag)
        # We skip what is already trained, so the stage can be run again after an interruption
        if exp.models_exist() and (exp.model_dir / "deep_agent_no_iv.pt").exists():
            print(f"{version} {setup}{tag}: already trained", flush=True)
            continue
        print(f"Training on '{version}' - {setup}{tag}", flush=True)
        exp.run(train_deep_agent=True)
        exp.fit_deep_agent(
            no_iv=True
        )  # and the ablated agent, without the IV-surface inputs
        exp.histories[NO_IV_AGENT].to_csv(
            exp.result_dir / "history_Deep_RL_agent_no_IV.csv", index=False
        )


# Stage 2 was quick, so we can go to stage 3: simulated paths
# The third stage evaluates the strategies on the simulated test paths, reusing run_ablation.py
def stage_simulated():
    """Test-path performance and surface ablation on the stronger-prior simulator
    (same procedure and bootstrap as pipeline/run_ablation.py, output in data/results/strong_prior/).
    """
    import pipeline.run_ablation as ra

    ra.OUT = (
        OUT / "simulated"
    )  # we redirect its output folder, so the baseline ablation results are not touched (this is a clever AI suggestion I was having problems with this)
    comp = load_config("config_comparison.yml")["comparison"]
    for version in ["wrds_sp", "wrds_sp_2022"]:
        for setup in comp["setups"]:
            ra.run_one(version, setup)


# So after that we go onto the stage 4 which is the backtest
# The fourth stage is the historical backtest. Here we cannot just reuse run_backtest.main, because each strategy
# has to be fed the betas of the surface fit it was trained on
def stage_backtest(strikes="atm", tc_options=None, user=None):
    """Same backtest as pipeline/run_backtest.py. Each strategy is evaluated with the surface
    coefficients of the fit it was trained on:
        wrds_2022     baseline betas       (existing models, for a side-by-side comparison)
        wrds_sp_2022  stronger-prior betas
        original      published model, evaluated with both beta series."""
    from pipeline.run_backtest import interval
    from src.data.backtest_builder import build_backtest, load_or_download
    from src.models.experiment import NO_IV_AGENT, HedgingExperiment
    from src.models.training import hedging_statistics, predict

    settings = simulation_settings(load_config("config_simulation.yml"))
    default_tc = settings["tc_options"]
    tc = default_tc if tc_options is None else tc_options
    settings["tc"] = [settings["tc"][0], tc / 100]
    comp = load_config("config_comparison.yml")["comparison"]
    # The two daily files: the baseline betas and the stronger-prior betas (without the h columns that the
    # estimation added, since build_backtest filters h itself with the parameters of each strategy's model)
    base_daily = pd.read_csv(
        RAW / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    )
    sp_daily = pd.read_csv(
        RAW / "wrds_sp" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    )
    sp_daily = sp_daily.drop(
        columns=[c for c in sp_daily.columns if c.startswith("h_")]
    )
    contracts, hist, _ = load_or_download(
        user, START, base_daily, strikes
    )  # these are the cached contracts
    # Each run is specified as : simulator the strategies were trained on, which betas, the daily file with those betas
    runs = [
        ("wrds_2022", "baseline", base_daily),
        ("wrds_sp_2022", "stronger prior", sp_daily),
        ("original", "baseline", base_daily),
        ("original", "stronger prior", sp_daily),
    ]
    out = OUT / f"backtest_{strikes}_tcO{tc:g}"
    out.mkdir(parents=True, exist_ok=True)

    rows, boots, by_m = [], [], []
    for setup, cfg_file in comp["setups"].items():
        cfg = load_config(cfg_file)["agent"]
        with_call = len(cfg["hedging_instruments_maturity"]) > 0
        if not with_call and tc != default_tc:
            continue  # the stock-only results do not depend on the option cost
        tag = f"__tcO{tc:g}" if (with_call and tc != default_tc) else ""
        # The criterion is the loss the strategies were trained on: CVaR95 or MSE
        stat = (
            (lambda e: loss_value(e, "CVaR", 0.95))
            if cfg["loss_type"] == "CVaR"
            else (lambda e: np.mean(e**2))
        )
        crit = "CVaR95" if cfg["loss_type"] == "CVaR" else "MSE"
        for version, betas, daily in runs:
            exp = HedgingExperiment(version, cfg, settings, tag=tag)
            if not exp.models_exist():
                print(f"  skip {version}{tag} {setup}: no trained models")
                continue
            exp.load_trained()
            data, info, dropped = build_backtest(
                version,
                contracts,
                hist,
                daily,
                dict(settings, gamma_floor=cfg.get("gamma_floor", 0.001)),
                with_call,
            )
            # In the +-10% strike variant, the straddles of the same day are bootstrapped together
            groups = info.inception.values if strikes != "atm" else None
            errs = {}
            # We run every strategy on the historical straddles and store its hedging errors and statistics
            for name, model in exp.models.items():
                res = predict(model, data, settings, inference=True)
                e = res["errors"]
                errs[name] = e
                rows.append(
                    {
                        "problem": exp.problem,
                        "simulator": version,
                        "betas": betas,
                        "strategy": name,
                        "option cost %": tc if with_call else np.nan,
                        "straddles": len(e),
                        **hedging_statistics(res, cfg["riskaversion"]),
                    }
                )
                if "target_moneyness" in info:
                    for m, sel in info.groupby("target_moneyness").indices.items():
                        by_m.append(
                            {
                                "problem": exp.problem,
                                "simulator": version,
                                "betas": betas,
                                "strategy": name,
                                "target moneyness": m,
                                "straddles": len(sel),
                                "MSE": np.mean(e[sel] ** 2),
                                "CVaR95": loss_value(e[sel], "CVaR", 0.95),
                            }
                        )
            # The comparisons: the agent against the best benchmark, and the ablated agent against both
            best = min(
                (k for k in errs if "agent" not in k), key=lambda k: stat(errs[k])
            )
            pairs = [("Deep RL agent", best)] + (
                [(NO_IV_AGENT, "Deep RL agent"), (NO_IV_AGENT, best)]
                if NO_IV_AGENT in errs
                else []
            )
            # For each pair we get the block-bootstrap interval of the risk measure and of the difference
            # (the pair (best, best) only gives the interval of the best benchmark itself)
            for name, ref in [(best, best)] + pairs:
                ci, diff = interval(errs[name], errs[ref], stat, groups=groups)
                boots.append(
                    {
                        "problem": exp.problem,
                        "simulator": version,
                        "betas": betas,
                        "strategy": name,
                        "criterion": crit,
                        "value": stat(errs[name]),
                        "CI low": ci[0],
                        "CI high": ci[1],
                        "vs": ref,
                        "vs value": stat(errs[ref]),
                        "diff CI low": diff[0] if name != ref else np.nan,
                        "diff CI high": diff[1] if name != ref else np.nan,
                    }
                )
            print(
                f"  [{version} / {betas}] {setup}{tag}: {len(info)} straddles (dropped {dropped})",
                flush=True,
            )
    pd.DataFrame(rows).to_csv(out / "backtest_performance.csv", index=False)
    pd.DataFrame(boots).to_csv(out / "backtest_bootstrap.csv", index=False)
    if by_m:
        pd.DataFrame(by_m).to_csv(out / "backtest_by_moneyness.csv", index=False)
    print(pd.DataFrame(boots).round(4).to_string())


# The final stage 5: collection
# The last stage gathers the comparison tables and writes the summary
def stage_collect():
    from src.data.load_inputs import load_inputs
    from src.visualization import evaluation as ev

    inputs = {
        v: load_inputs(v)
        for v in ["original", "wrds", "wrds_sp", "wrds_2022", "wrds_sp_2022"]
    }
    ev.parameter_comparison(inputs).to_csv(
        OUT / "parameters_comparison.csv", index=False
    )
    ev.copula_comparison(inputs).to_csv(OUT / "copula_comparison.csv", index=False)

    # the key dynamics are the following: own-lag persistence, long-run scale, selected copula correlations
    rows = []
    for v, inp in inputs.items():
        P = inp.parameters.values.astype(float)
        C = inp.copula
        row = {"version": v}
        for i, b in enumerate(BETAS):
            row[f"own_lag_{b}"] = P[
                1 + i, i
            ]  # here we have theta_i of beta_i which measures how persistent the beta is
            row[f"sigma_{b}"] = P[
                7, i
            ]  # And then we get the long-run scale of its conditional volatility
        lab = ["R"] + BETAS  # following the order of the copula matrix
        for a, b in [
            ("R", "beta_1"),
            ("R", "beta_2"),
            ("beta_3", "beta_4"),
            ("beta_3", "beta_5"),
            ("beta_4", "beta_5"),
        ]:
            row[f"copula_{a}_{b}"] = C[lab.index(a), lab.index(b)]
        rows.append(row)
    pd.DataFrame(rows).to_csv(
        OUT / "dynamics_summary.csv", index=False
    )  # we get everything into a dataframe

    lines = [
        "# Stronger-prior surface fit: sensitivity analysis\n",
        f"Prior precision x{SCALE:g}; beta_4 prior centred on the previous day with variance "
        f"{BETA4_VAR:g}/{SCALE:g}. Baseline pipeline unchanged.\n",
    ]
    for f in [
        "calibration_grid.csv",
        "surface_diagnostics.csv",
        "dynamics_summary.csv",
    ]:
        lines += [
            f"## {f}\n",
            pd.read_csv(OUT / f).round(4).to_string(index=False),
            "\n",
        ]
    # We append every bootstrap table found in the output folders (simulated and each backtest variant)
    for f in sorted(OUT.glob("simulated/bootstrap_*.csv")) + sorted(
        OUT.glob("backtest_*/backtest_bootstrap.csv")
    ):
        lines += [
            f"## {f.relative_to(OUT)}\n",
            pd.read_csv(f).round(4).to_string(index=False),
            "\n",
        ]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


# We choose the stage from the command line
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "stage", choices=["fit", "train", "simulated", "backtest", "collect"]
    )
    ap.add_argument(
        "--cache",
        type=Path,
        default=DEFAULT_CACHE,
        help="quote cache of wrds_download.py",
    )
    ap.add_argument(
        "--no-estimate", action="store_true", help="fit stage: skip the JIVR estimation"
    )
    ap.add_argument("--version", choices=list(VERSIONS), default="wrds_sp")
    ap.add_argument("--setups", nargs="+", default=None)
    ap.add_argument("--strikes", choices=["atm", "range"], default="atm")
    ap.add_argument("--tc-options", type=float, default=None)
    ap.add_argument("--user", default=None, help="WRDS username (default: PGUSER or the pgpass file)")
    a = ap.parse_args()
    if a.stage == "fit":
        stage_fit(a.cache, not a.no_estimate)
    elif a.stage == "train":
        stage_train(a.version, a.tc_options, a.setups)
    elif a.stage == "simulated":
        stage_simulated()
    elif a.stage == "backtest":
        stage_backtest(a.strikes, a.tc_options, a.user)
    else:
        stage_collect()
