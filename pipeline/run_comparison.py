"""
This is a file to run the old vs new data comparison. We run the whole replication on the original inputs of Francois et al.
(1996-2020) and on our WRDS re-estimation (1996-2025). This allows us to compare:

  1. the estimated JIVR parameters and copula,
  2. the historical IV-surface coefficients,
  3. the simulated markets,
  4. the hedging performance of the deep agent and of the delta gamma benchmarks,
     including a cross-evaluation (strategy trained on one market, tested on the other).

Subsequently, everything is written to data/results/comparison/ (tables as CSV, figures as PNG, summary.md).
"""

import argparse
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd

from src.data.load_inputs import load_inputs
from src.features.jivr_simulation import run_simulation
from src.models.experiment import HedgingExperiment
from src.utils import DATA_DIR, load_config, simulation_settings
from src.visualization import evaluation as ev

OUT = DATA_DIR / "results" / "comparison"

# We define a markdown table to store results


def markdown_table(df, digits=4):
    """Small DataFrame -> markdown (avoids an extra dependency)."""
    df = df.copy()
    cols = [str(c) for c in df.columns]
    lines = [
        "| " + " | ".join([df.index.name or ""] + cols) + " |",
        "|" + "---|" * (len(cols) + 1),
    ]
    for idx, row in df.iterrows():
        vals = [
            f"{v:.{digits}f}" if isinstance(v, float) else str(v) for v in row.values
        ]
        lines.append("| " + " | ".join([str(idx)] + vals) + " |")
    return "\n".join(lines)


# We define a main to first specify a report of what is used in each estimated model


def main(quick):
    start = time.time()
    OUT.mkdir(parents=True, exist_ok=True)
    comp = load_config("config_comparison.yml")["comparison"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    if quick:
        settings["number_simulations"] = 6000
    versions = comp["data_versions"]
    report = [
        "# Replication with original vs WRDS data\n",
        f"Simulated paths per market: {settings['number_simulations']:,} "
        f"(train/valid/test = {settings['split']}), horizon {settings['number_days']} days, "
        f"sigma convention: {settings['sigma_convention']}.\n",
    ]

    # We then go onto the estimated model and the related historical series
    print("1) Estimated models")
    inputs = {v: load_inputs(v) for v in versions}
    params = ev.parameter_comparison(inputs)
    params.to_csv(OUT / "parameters_comparison.csv", index=False)
    ev.copula_comparison(inputs).to_csv(OUT / "copula_comparison.csv", index=False)
    ev.plot_historical_series(inputs, OUT / "historical_betas.png")
    report += [
        "## 1. Estimated JIVR parameters\n",
        "Full table: `parameters_comparison.csv`; copula: "
        "`copula_comparison.csv`; series: `historical_betas.png`.\n",
        markdown_table(
            params.assign(name=params.series + " " + params.parameter)
            .set_index("name")
            .drop(columns=["series", "parameter"])
        )
        + "\n",
    ]

    # Consequently we also report the simulated markets
    print("2) Simulated markets")
    sims = {v: run_simulation(dict(settings, data_version=v)) for v in versions}
    market = ev.simulated_market_statistics(sims, settings["number_days"])
    market.to_csv(OUT / "simulated_market_statistics.csv")
    ev.plot_simulated_markets(sims, OUT / "simulated_markets.png")
    report += [
        "## 2. Simulated markets\n",
        "Figure: `simulated_markets.png`.\n",
        markdown_table(market) + "\n",
    ]
    del sims

    # Finally we go into the hedging mechanism (including some plots as before)
    print("3) Hedging experiments")
    tables, histories = [], {}
    for setup, cfg_file in comp["setups"].items():
        agent_cfg = load_config(cfg_file)["agent"]
        if quick:
            agent_cfg["epochs"] = 2
        experiments = {}
        for v in versions:
            exp = HedgingExperiment(v, agent_cfg, settings)
            tables.append(exp.run(train_deep_agent=comp["train_deep_agent"]))
            experiments[v] = exp
            for name, h in exp.histories.items():
                histories[(v, exp.problem, name)] = h
        if comp["cross_evaluation"] and len(versions) == 2:
            a, b = versions
            for trained, tested in [(a, b), (b, a)]:
                t = experiments[trained].evaluate(
                    test=experiments[tested].splits["test"], label=tested
                )
                tables.append(t[~t.strategy.str.contains("daily")])
        problem = experiments[versions[0]].problem
        ev.plot_hedging_errors(
            {v: e.results["errors"] for v, e in experiments.items()},
            problem,
            OUT / f"hedging_errors_{setup}.png",
        )
    # We collect everything to a file representing performance, which we print to csv
    perf = pd.concat(tables, ignore_index=True)
    perf = perf.rename(
        columns={"data_version": "trained_on", "test_paths": "tested_on"}
    )
    perf.to_csv(OUT / "hedging_performance.csv", index=False)
    ev.plot_learning_curves(histories, OUT / "learning_curves.png")

    report.append("## 3. Hedging performance on test paths\n")
    report.append(
        "`trained_on` = market used to fit the strategy, `tested_on` = market of the test paths. "
        "Hedging errors are losses (positive = the hedge lost money).\n"
    )
    for problem, grp in perf.groupby("problem", sort=False):
        cols = [
            "trained_on",
            "tested_on",
            "strategy",
            "Avg P&L",
            "Std P&L",
            "CVaR95",
            "MSE",
            "Avg cost",
            "Rebalancing underlying %",
        ] + (
            ["Rebalancing option %"]
            if "Rebalancing option %" in grp
            and grp["Rebalancing option %"].notna().any()
            else []
        )
        report += [
            f"### {problem}\n",
            markdown_table(grp[cols].reset_index(drop=True)) + "\n",
        ]
    report.append(f"\nRun time: {(time.time() - start) / 60:.1f} minutes.\n")
    (OUT / "summary.md").write_text("\n".join(report), encoding="utf-8")
    print(f"\nDone in {(time.time() - start) / 60:.1f} min - see {OUT / 'summary.md'}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--quick",
        action="store_true",
        help="6,000 paths and 2 epochs, to test the pipeline",
    )
    main(ap.parse_args().quick)
