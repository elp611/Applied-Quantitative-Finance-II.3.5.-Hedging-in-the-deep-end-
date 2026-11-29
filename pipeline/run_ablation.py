"""
Now we want to test for surface ablation, namely equipping the deep agent WITH NO implied-volatility information.

This follows footnote 11 of Francois et al. (2025), where the ablated agent is identical to the deep agent
(same architecture, objective, simulated paths, training budget and mini-batch order) except that the
surface coefficients beta_1..beta_5 and their conditional variances h_1..h_5 are removed from
its state. Nevertheless, It still sees log S, the time to horizon, the return variance h_R, the value / delta /
gamma of the hedged straddle and the hedging-call price.

We note that for each simulator and hedging problem this script does the following:
  1. trains the ablated agent (models/<version>/<problem>/deep_agent_no_iv.pt), unless it exists;
  2. evaluates the benchmarks, the full agent and the ablated agent on the same 7,500 test paths;
  3. computes paired iid-bootstrap intervals (ablated - full, ablated - best benchmark).
`--collect` merges the per-run files and also tabulates the learned no-trade thresholds of every
saved strategy (data/results/ablation/thresholds.csv).

We also note that the historical backtest picks the ablated agents up automatically (pipeline/run_backtest.py).

"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
import torch

from pipeline.run_diagnostics import bootstrap
from src.models.delta_gamma import DeltaGammaNoTrade
from src.models.experiment import NO_IV_AGENT, NO_IV_FILE, HedgingExperiment
from src.models.training import hedging_statistics, predict
from src.utils import (
    DATA_DIR,
    MODELS_DIR,
    load_config,
    loss_value,
    problem_name,
    simulation_settings,
)

OUT = DATA_DIR / "results" / "ablation"

# We use main data versions only; the stronger-prior variants (wrds_sp, wrds_sp_2022) are
# run through this same code from pipeline/run_strong_prior.py (stage "simulated").

VERSIONS = ["original", "wrds", "wrds_2022"]


# We define which criterion we are using.


def criterion(cfg):
    if cfg["loss_type"] == "CVaR":
        return "CVaR95", lambda e: loss_value(e, "CVaR", 0.95)
    return "MSE", lambda e: np.mean(e**2)


# We run one version for the multiple we have and apply bootstrap to it


def run_one(version, setup, retrain=False):
    comp = load_config("config_comparison.yml")["comparison"]
    cfg = load_config(comp["setups"][setup])["agent"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    exp = HedgingExperiment(version, cfg, settings)
    exp.prepare_data()
    exp.load_trained()  # we have the benchmarks + full agent
    if retrain or NO_IV_AGENT not in exp.models:
        exp.fit_deep_agent(no_iv=True)
        exp.histories[NO_IV_AGENT].to_csv(
            exp.result_dir / "history_Deep_RL_agent_no_IV.csv", index=False
        )

    test = exp.splits["test"]
    crit, stat = criterion(cfg)
    rows, errs = [], {}
    for name, model in exp.models.items():
        out = predict(model, test, exp.settings, inference=True)
        errs[name] = out["errors"]
        rows.append(
            {
                "data_version": version,
                "problem": exp.problem,
                "strategy": name,
                **hedging_statistics(out),
            }
        )
    perf = pd.DataFrame(rows)

    bench = [k for k in errs if "agent" not in k]
    best = min(bench, key=lambda k: stat(errs[k]))
    boots = []
    for name, ref in [
        (NO_IV_AGENT, "Deep RL agent"),
        (NO_IV_AGENT, best),
        ("Deep RL agent", best),
    ]:
        ci, diff = bootstrap(errs[name], errs[ref], stat)
        boots.append(
            {
                "data_version": version,
                "problem": exp.problem,
                "criterion": crit,
                "strategy": name,
                "value": stat(errs[name]),
                "CI low": ci[0],
                "CI high": ci[1],
                "vs": ref,
                "vs value": stat(errs[ref]),
                "diff CI low": diff[0],
                "diff CI high": diff[1],
                "test paths": len(errs[name]),
            }
        )
    OUT.mkdir(parents=True, exist_ok=True)
    tag = f"{version}__{exp.problem}"
    perf.to_csv(OUT / f"performance_{tag}.csv", index=False)
    pd.DataFrame(boots).to_csv(OUT / f"bootstrap_{tag}.csv", index=False)
    np.savez_compressed(OUT / f"errors_{tag}.npz", **errs)
    print(perf.round(4).to_string())
    print(pd.DataFrame(boots).round(4).to_string())


# We now go onto the learned no-trade threshold of every saved strategy (sum over assets of |change in position|).


def thresholds():

    rows = []
    # The subsequent .glob method goes into any folders in models_dir, then into the folders contained in them,
    # and then fetches any .pt file. Did not know it before doing this project!

    for f in sorted(MODELS_DIR.glob("*/*/*.pt")):
        sd = torch.load(f)
        if "no_trade.threshold" not in sd:
            continue
        hist = (
            DATA_DIR
            / "results"
            / f.parts[-3]
            / f.parts[-2]
            / {
                "deep_agent.pt": "history_Deep_RL_agent.csv",
                NO_IV_FILE: "history_Deep_RL_agent_no_IV.csv",
            }.get(f.name, "x")
        )
        start = None
        if f.name == "delta_gamma_no_trade.pt":
            start = 2.7 if "underlying" not in f.parts[-2] else 0.001
        else:
            start = 0.001
        rows.append(
            {
                "data_version": f.parts[-3],
                "problem": f.parts[-2],
                "strategy": {
                    "deep_agent.pt": "Deep RL agent",
                    NO_IV_FILE: NO_IV_AGENT,
                }.get(
                    f.name,
                    (
                        "Delta-gamma no-trade"
                        if "underlying" not in f.parts[-2]
                        else "Delta no-trade"
                    ),
                ),
                "initial threshold": start,
                "learned threshold": float(sd["no_trade.threshold"][0]),
                "file": str(f.relative_to(MODELS_DIR.parent)).replace("\\", "/"),
            }
        )
    return pd.DataFrame(rows)


# We now setup a grid to do a grid search!

GRID = sorted({0.0, 0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 2.7, 3.0, 3.1, 3.2, 3.25, 3.3, 3.35, 3.4, 3.5, 4.0, 5.0, 7.5, 10.0})

# We want to know: is the learned delta-gamma threshold (which barely moves from its start, 2.7) an optimum?
# Thus we  evaluate the delta-gamma no-trade hedge on a grid of fixed thresholds (validation and test paths).


def threshold_grid(versions=("original", "wrds", "wrds_2022"), tc_options=None):

    comp = load_config("config_comparison.yml")["comparison"]
    cfg = load_config(comp["setups"]["straddle_with_call84"])["agent"]
    settings = simulation_settings(load_config("config_simulation.yml"))
    suffix = ""
    if tc_options is not None and tc_options != settings["tc_options"]:
        settings["tc"] = [settings["tc"][0], tc_options / 100]
        suffix = f"_tcO{tc_options:g}"
    rows, sizes = [], []
    # historical 2023-2025 straddles (diagnostic only: never used to choose the benchmark threshold)
    bt = None
    try:
        from src.data.backtest_builder import build_backtest, load_or_download
        daily = pd.read_csv(DATA_DIR / "raw" / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"])
        bt = (daily,) + tuple(load_or_download(None, "2023-01-01", daily)[:2])
    except Exception as e:      # no cached quotes: simulated paths only
        print(f"  backtest columns skipped ({e})")
    for version in versions:
        exp = HedgingExperiment(version, cfg, settings)
        exp.prepare_data()
        # This is the size of the initial delta-gamma trade (from zero holdings): above it the hedge is never set up
        x = np.abs(exp.splits["valid"]["dg_positions"][:, 0, :]).sum(axis=1)
        sizes.append(
            {
                "data_version": version,
                "median": np.median(x),
                "p5": np.percentile(x, 5),
                "p95": np.percentile(x, 95),
                "min": x.min(),
                "max": x.max(),
            }
        )
        bt_data = None
        if bt is not None and version in ("original", "wrds_2022"):
            daily, contracts, hist = bt
            bt_data = build_backtest(version, contracts, hist, daily,
                                     dict(exp.settings, gamma_floor=cfg.get("gamma_floor", 0.001)), True)[0]
            xb = np.abs(bt_data["dg_positions"][:, 0, :]).sum(axis=1)
            sizes[-1] |= {"backtest median": np.median(xb), "backtest p5": np.percentile(xb, 5),
                          "backtest min": xb.min(), "backtest share below 3.3": (xb < 3.3).mean()}
        model = DeltaGammaNoTrade(2.7, cfg.get("sharpness", 1000.0))
        for c in GRID:
            with torch.no_grad():
                model.no_trade.threshold.fill_(c)
            row = {
                "data_version": version,
                "option cost %": settings["tc"][1] * 100,
                "threshold": c,
            }
            for split in ["valid", "test"]:
                e = predict(model, exp.splits[split], exp.settings, inference=True)[
                    "errors"
                ]
                row[f"CVaR95 {split}"] = loss_value(e, "CVaR", 0.95)
            if bt_data is not None:
                e = predict(model, bt_data, exp.settings, inference=True)["errors"]
                row["CVaR95 backtest 2023-25"] = loss_value(e, "CVaR", 0.95)
            rows.append(row)
    out = pd.DataFrame(rows)
    out.to_csv(OUT / f"delta_gamma_threshold_grid{suffix}.csv", index=False)
    if not suffix:
        pd.DataFrame(sizes).to_csv(
            OUT / "delta_gamma_initial_trade_size.csv", index=False
        )
    print(out.round(4).to_string(index=False))
    print(pd.DataFrame(sizes).round(3).to_string(index=False))


# We now define the collect function which collects all the information gained above into a useful summary


def collect():
    perf = pd.concat(
        [pd.read_csv(f) for f in sorted(OUT.glob("performance_*.csv"))],
        ignore_index=True,
    )
    boot = pd.concat(
        [pd.read_csv(f) for f in sorted(OUT.glob("bootstrap_*.csv"))], ignore_index=True
    )
    thr = thresholds()
    perf.to_csv(OUT / "ablation_performance.csv", index=False)
    boot.to_csv(OUT / "ablation_bootstrap.csv", index=False)
    thr.to_csv(OUT / "thresholds.csv", index=False)
    lines = [
        "# Surface ablation: deep agent without IV information\n",
        "Test paths of each simulator (7,500); ablated agent = no beta_1..5 and h_1..h_5 in the state.\n",
        "## Performance\n",
        perf.round(4).to_string(index=False),
        "\n",
        "## Paired bootstrap intervals (iid over test paths, 2,000 resamples)\n",
        boot.round(4).to_string(index=False),
        "\n",
        "## Learned no-trade thresholds\n",
        thr.round(5).to_string(index=False),
    ]
    (OUT / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", choices=VERSIONS)
    ap.add_argument(
        "--setup", choices=["straddle_underlying_only", "straddle_with_call84"]
    )
    ap.add_argument("--retrain", action="store_true")
    ap.add_argument("--collect", action="store_true")
    ap.add_argument(
        "--grid",
        action="store_true",
        help="delta-gamma threshold grid (stock + call problem)",
    )
    ap.add_argument(
        "--tc-options", type=float, default=None, help="option cost in %% for --grid"
    )
    a = ap.parse_args()
    if a.grid:
        (
            threshold_grid(tc_options=a.tc_options)
            if a.tc_options is not None
            else threshold_grid()
        )
    elif a.collect:
        collect()
    else:
        run_one(a.version, a.setup, a.retrain)
