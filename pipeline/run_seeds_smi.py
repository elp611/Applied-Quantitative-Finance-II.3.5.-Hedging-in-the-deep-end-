"""
Seed sweep for the SMI extension: we retrain the full and the IV-ablated deep agents of run_smi.py with four further
seeds, with the protocol of run_seeds.py (initial weights from 1000 + seed, batch order from seed). Seed 0 is the pair
of agents already trained by run_smi.py, so every comparison has five seeds.

    python pipeline/run_seeds_smi.py train --version smi_jivr      --setup straddle_with_call84 [--seeds 1 2 3 4]
    python pipeline/run_seeds_smi.py train --version smi_jivr_2022 --setup straddle_underlying_only
    python pipeline/run_seeds_smi.py evaluate

Evaluation sets (2% option cost, as in run_smi.py):
    smi_jivr       simulated test paths
    smi_jivr_2022  simulated test paths and the 2023-2026 SMI backtest (822 at-the-money straddles)
For each set we compare (i) the agent with the best Greek benchmark and (ii) the agent without IV inputs with the
full agent, per seed and averaged over seeds.
Results: data/results/smi_seeds/ ; weights: models/<version>/<problem>/seeds/
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd

import pipeline.run_seeds as rs
from pipeline.run_backtest import circular_block_bootstrap
from src.data.backtest_builder import build_backtest
from src.data.smi_backtest import load_or_build
from src.models.experiment import NO_IV_AGENT
from src.models.training import predict
from src.utils import DATA_DIR

OUT = DATA_DIR / "results" / "smi_seeds"
DAILY = DATA_DIR / "raw" / "smi_jivr" / "smi_jivr_daily.csv"
VERSIONS = ["smi_jivr", "smi_jivr_2022"]
SETUPS = ["straddle_underlying_only", "straddle_with_call84"]
N_BOOT = 2000
T975 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776}


def boot_index(n, block, rng):
    """Resampled indices: iid over simulated paths (block None), circular blocks of inception days otherwise."""
    if block is None:
        return rng.integers(0, n, size=(N_BOOT, n))
    return circular_block_bootstrap(n, block, N_BOOT, rng)


def compare(errs_a, errs_b, stat, blocks):
    """errs_a, errs_b: {seed: errors}. Difference A - B per seed and of the seed means, with seed-t and bootstrap CIs."""
    seeds = sorted(set(errs_a) & set(errs_b))
    a = np.array([stat(errs_a[s]) for s in seeds])
    b = np.array([stat(errs_b[s]) for s in seeds])
    d = a - b
    half = T975[len(d)] * d.std(ddof=1) / np.sqrt(len(d))
    row = {"seeds": len(seeds), "mean A": a.mean(), "sd A": a.std(ddof=1), "min A": a.min(), "max A": a.max(),
           "mean B": b.mean(), "sd B": b.std(ddof=1), "diff": d.mean(), "diff sd": d.std(ddof=1),
           "seed-t CI low": d.mean() - half, "seed-t CI high": d.mean() + half, "A lower (seeds)": int((d < 0).sum())}
    n = len(errs_a[seeds[0]])
    for block in blocks:
        idx = boot_index(n, block, np.random.default_rng(0))
        per = np.array([[stat(errs_a[s][i]) - stat(errs_b[s][i]) for s in seeds] for i in idx])  # (boot, seed)
        tag = "iid" if block is None else f"b{block}"
        row[f"boot {tag} low"], row[f"boot {tag} high"] = np.percentile(per.mean(axis=1), [2.5, 97.5])
        lo, hi = np.percentile(per, [2.5, 97.5], axis=0)
        row[f"A sig. lower ({tag})"], row[f"A sig. higher ({tag})"] = int((hi < 0).sum()), int((lo > 0).sum())
    return row, dict(zip(seeds, a)), dict(zip(seeds, b))


def evaluate(seeds):
    daily = pd.read_csv(DAILY, parse_dates=["date"])
    contracts, hist, _ = load_or_build(None, "2023-01-01", daily, "atm")
    summary, per_seed = [], []
    for version in VERSIONS:
        for setup in SETUPS:
            exp, cfg, tc = rs.setup_experiment(version, setup)
            crit, stat = rs.stat_fn(cfg)
            agents = rs.load_agents(exp, seeds)
            missing = [(s, n) for s in [0] + list(seeds) for n in (rs.FULL, NO_IV_AGENT) if (s, n) not in agents]
            if missing:
                raise FileNotFoundError(f"{version} {setup}: agents not trained: {missing}")
            exp.load_trained()
            bench = {k: m for k, m in exp.models.items() if "agent" not in k}
            exp.prepare_data()
            evals = [("simulated", exp.splits["test"], [None])]
            if version == "smi_jivr_2022":
                data, info, _ = build_backtest(version, contracts, hist, daily,
                                               dict(exp.settings, gamma_floor=cfg.get("gamma_floor", 0.001)),
                                               exp.n_assets > 1)
                evals.append(("backtest", data, [21, 63, 126]))
            for label, data, blocks in evals:
                e = {k: predict(m, data, exp.settings, inference=True)["errors"] for k, m in agents.items()}
                full = {s: v for (s, n), v in e.items() if n == rs.FULL}
                noiv = {s: v for (s, n), v in e.items() if n == NO_IV_AGENT}
                be = {k: predict(m, data, exp.settings, inference=True)["errors"] for k, m in bench.items()}
                bv = {k: stat(v) for k, v in be.items()}
                best = min(bv, key=bv.get)
                key = {"simulator": version, "problem": setup, "evaluation": label, "criterion": crit,
                       "n": len(next(iter(e.values())))}
                r1, fa, _ = compare(full, {s: be[best] for s in full}, stat, blocks)
                summary.append({**key, "comparison": f"agent - {best}", "benchmark value": bv[best], **r1})
                r2, na, _ = compare(noiv, full, stat, blocks)
                summary.append({**key, "comparison": "no IV - agent", **r2})
                per_seed += [{**key, "seed": s, "agent": fa[s], "no IV": na[s], "best benchmark": bv[best]} for s in fa]
                print(f"{version} {setup} {label}: agent {r1['mean A']:.3f}±{r1['sd A']:.3f} vs {best} {bv[best]:.3f}; "
                      f"no IV - agent {r2['diff']:+.3f} [{r2['seed-t CI low']:+.3f}, {r2['seed-t CI high']:+.3f}], "
                      f"no IV lower in {r2['A lower (seeds)']}/{r2['seeds']}", flush=True)
            del exp
    OUT.mkdir(parents=True, exist_ok=True)
    s, p = pd.DataFrame(summary), pd.DataFrame(per_seed)
    s.to_csv(OUT / "summary.csv", index=False)
    p.to_csv(OUT / "per_seed.csv", index=False)
    with pd.option_context("display.width", 250, "display.max_columns", 40):
        text = "# SMI seed sweep\n\n" + s.round(4).T.to_string() + "\n\n## Per seed\n\n" + p.round(4).to_string(index=False)
    (OUT / "summary.md").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["train", "evaluate"])
    ap.add_argument("--version", choices=VERSIONS)
    ap.add_argument("--setup", choices=SETUPS)
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4])
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    if a.stage == "train":
        rs.OUT = OUT
        rs.stage_train(a.version, a.setup, None, a.seeds, a.threads)
    else:
        evaluate(a.seeds)
