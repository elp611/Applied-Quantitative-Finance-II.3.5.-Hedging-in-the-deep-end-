"""
We repeat the whole study on the Swiss Market Index (SMI) instead of the S&P 500.

We create two data versions, with the same file layout as 'wrds' / 'wrds_2022', so that the simulator, the strategies
and the backtest are the S&P 500 code without changes:
    smi_jivr       JIVR estimated on SMI data 2010-09 -> 2026-08   (counterpart of 'wrds')
    smi_jivr_2022  JIVR estimated on SMI data 2010-09 -> 2022-12   (counterpart of 'wrds_2022', for the backtest)
The constant r and q of the simulator are the SMI sample averages (version_overrides in config_simulation.yml).
For how the SMI inputs replace the OptionMetrics fields, see src/data/smi_build.py and src/data/smi_backtest.py.

The stages are run one by one (from deep_hedging_replication/):
    python pipeline/run_smi.py build                       # daily SMI betas + excess returns (smi_build.py)
    python pipeline/run_smi.py estimate                    # JIVR on both samples
    python pipeline/run_smi.py train --version smi_jivr    # both hedging problems, full + IV-ablated agent
    python pipeline/run_smi.py train --version smi_jivr_2022
    python pipeline/run_smi.py simulated                   # test paths + surface ablation (smi_jivr)
    python pipeline/run_smi.py backtest                    # 2023-2026 SMI straddles (smi_jivr_2022)
    python pipeline/run_smi.py collect                     # SMI vs S&P 500 tables -> data/results/smi/summary.md
Everything is written to data/raw/smi_jivr*/, data/processed/smi_jivr*/, models/smi_jivr*/, data/results/smi*/.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd

from src.utils import DATA_DIR, load_config, simulation_settings

RAW = DATA_DIR / "raw"
OUT = DATA_DIR / "results" / "smi"
DAILY = RAW / "smi_jivr" / "smi_jivr_daily.csv"
# For each version, the last day used in the estimation (None = the whole sample)
VERSIONS = {"smi_jivr": None, "smi_jivr_2022": "2022-12-31"}
LABELS = {"smi_jivr": "JIVR SMI 2010-09 to 2026-08", "smi_jivr_2022": "JIVR SMI 2010-09 to 2022-12 (all pre-test days)"}


# First stage: we build the daily file of betas and excess returns
def stage_build(start):
    from src.data import smi_build
    smi_build.main(start)


# Second stage: we estimate the JIVR model with jivr_estimation.py, once on each sample
def stage_estimate():
    from src.features import jivr_estimation
    for version, end in VERSIONS.items():
        print(f"\n=== {version}", flush=True)
        jivr_estimation.main(False, RAW / version, False, end_date=end, daily=DAILY)


# Third stage: we train the strategies, as run_backtest.py --train-only does for the SPX
def stage_train(version):
    """Delta(-gamma) benchmarks, the deep agent and the IV-ablated agent on both hedging problems."""
    from src.models.experiment import NO_IV_AGENT, HedgingExperiment
    comp = load_config("config_comparison.yml")["comparison"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    for setup, cfg_file in comp["setups"].items():
        cfg = load_config(cfg_file)["agent"]
        exp = HedgingExperiment(version, cfg, settings)
        # We only train what is not saved yet, so the stage can be run again after an interruption
        if not exp.models_exist():
            print(f"Training on '{version}' - {setup}", flush=True)
            exp.run(train_deep_agent=True)
        if not (exp.model_dir / "deep_agent_no_iv.pt").exists():
            exp.prepare_data()
            exp.fit_deep_agent(no_iv=True)
            exp.histories[NO_IV_AGENT].to_csv(exp.result_dir / "history_Deep_RL_agent_no_IV.csv", index=False)


# Fourth stage: we evaluate the strategies on the simulated test paths, reusing run_ablation.py
def stage_simulated():
    """Test-path performance and surface ablation (same procedure and bootstrap as run_ablation.py)."""
    import pipeline.run_ablation as ra
    ra.OUT = OUT / "simulated"  # we redirect its output folder, so the SPX ablation results are not touched
    for setup in load_config("config_comparison.yml")["comparison"]["setups"]:
        ra.run_one("smi_jivr", setup)
    ra.collect()


# Fifth stage: the historical backtest, reusing run_backtest.py with the SMI market plugged in
def stage_backtest(strikes="atm", tc_options=None):
    """run_backtest.py with the SMI market: contracts from the SMI option file, strategies of smi_jivr_2022."""
    import pipeline.run_backtest as rb
    from src.data.smi_backtest import load_or_build
    # We replace the module settings of run_backtest.py: output folder, daily file, contract loader,
    # simulator version and title of the summary
    rb.OUT = OUT / "backtest"
    rb.DAILY_FILE = DAILY
    rb.LOADER = load_or_build
    rb.VERSIONS = {"smi_jivr_2022": LABELS["smi_jivr_2022"]}
    rb.TITLE = "Historical backtest, SMI straddles from 2023"
    rb.main(None, False, strikes, tc_options, ["smi_jivr_2022"])


# Last stage: we gather everything in one summary, with the S&P 500 numbers next to the SMI ones
def stage_collect():
    """Side-by-side tables: SMI vs S&P 500 parameters, simulated-path and backtest performance."""
    lines = ["# SMI replication\n"]
    d = pd.read_csv(DAILY, parse_dates=["date"])
    lines += [f"Daily SMI data: {len(d):,} days {d.date.min().date()} -> {d.date.max().date()}, "
              f"{int(d.n_options.sum()):,} option quotes, mean surface-fit RMSE {100 * d.fit_rmse.mean():.2f} vol pts.\n"]
    checks = DATA_DIR / "interim" / "smi_cache" / "build_checks.csv"
    if checks.exists():
        lines += ["## Data checks by year (smi_build.py)\n", pd.read_csv(checks).round(3).to_string(index=False), "\n"]
    # We put the SMI parameters next to the SPX parameters estimated on the corresponding sample
    for smi, spx in (("smi_jivr", "wrds"), ("smi_jivr_2022", "wrds_2022")):
        f = RAW / smi / "Parameters_wrds.csv"
        if f.exists():
            p = pd.concat({"SMI": pd.read_csv(f, index_col=0),
                           "S&P 500": pd.read_csv(RAW / spx / "Parameters_wrds.csv", index_col=0)}, axis=1)
            lines += [f"## JIVR parameters: {smi} vs {spx}\n", p.round(4).to_string(), "\n"]
            c = pd.read_csv(RAW / smi / "Copula_wrds.csv", index_col=0)
            lines += [f"## Copula {smi}\n", c.round(2).to_string(), "\n"]
    # And we append the summaries written by the simulated and backtest stages
    for name, f in (("Simulated test paths and surface ablation (smi_jivr)", OUT / "simulated" / "summary.md"),
                    ("Historical backtest (smi_jivr_2022)", OUT / "backtest" / "summary.md")):
        if f.exists():
            lines += [f"## {name}\n", f.read_text(encoding="utf-8"), "\n"]
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


# We choose the stage from the command line
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["build", "estimate", "train", "simulated", "backtest", "collect"])
    ap.add_argument("--start", default="2010-09-01")
    ap.add_argument("--version", choices=list(VERSIONS))
    ap.add_argument("--strikes", choices=["atm", "range"], default="atm")
    ap.add_argument("--tc-options", type=float, default=None)
    a = ap.parse_args()
    if a.stage == "build":
        stage_build(a.start)
    elif a.stage == "estimate":
        stage_estimate()
    elif a.stage == "train":
        for v in [a.version] if a.version else VERSIONS:
            stage_train(v)
    elif a.stage == "simulated":
        stage_simulated()
    elif a.stage == "backtest":
        stage_backtest(a.strikes, a.tc_options)
    else:
        stage_collect()
