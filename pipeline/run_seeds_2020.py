"""
Seed sweep for the 2021-2023 backtest: stock + call agents at 0.5% option cost, trained on our 1996-2020 JIVR
estimates ('wrds_2020') and on the published ones ('original'). Training protocol of run_seeds.py; seed 0 is the pair
of agents already trained by the main pipelines. Evaluation on the straddles of run_2020.py with strikes within +-10%.

    python pipeline/run_seeds_2020.py train --version wrds_2020 | original [--seeds 1 2 3 4] [--threads 4]
    python pipeline/run_seeds_2020.py evaluate
Results: data/results/seeds_2020/ ; weights: models/<version>/<problem>__tcO0.5/seeds/
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd

import pipeline.run_2020 as r20
import pipeline.run_backtest as rb
import pipeline.run_seeds as rs
from src.data.backtest_builder import build_backtest
from src.models.experiment import NO_IV_AGENT
from src.models.training import hedging_statistics, predict
from src.utils import DATA_DIR, loss_value

OUT = DATA_DIR / "results" / "seeds_2020"
VERSIONS = ["wrds_2020", "original"]
SETUP, TC = "straddle_with_call84", 0.5
N_BOOT = 2000
STATS = {"CVaR95": lambda e: loss_value(e, "CVaR", 0.95), "MSE": lambda e: float(np.mean(e**2))}
T975 = {2: 12.706, 3: 4.303, 4: 3.182, 5: 2.776}


def evaluate(seeds):
    daily = pd.read_csv(rb.DAILY_FILE, parse_dates=["date"])
    contracts, hist, _ = r20.loader(None, r20.START, daily, "range")
    all_seeds = [0] + [s for s in seeds if s != 0]
    rows, errs, inception = [], {}, None
    for version in VERSIONS:
        exp, cfg, _ = rs.setup_experiment(version, SETUP, TC)
        data, info, dropped = build_backtest(version, contracts, hist, daily,
                                             dict(exp.settings, gamma_floor=cfg.get("gamma_floor", 0.001)), True,
                                             tau_clock="trading", selection="ex_post")
        assert inception is None or (inception == info.inception.values).all()   # paired straddles
        inception = info.inception.values
        agents = rs.load_agents(exp, all_seeds)
        missing = [(s, n) for s in all_seeds for n in (rs.FULL, NO_IV_AGENT) if (s, n) not in agents]
        if missing:
            raise FileNotFoundError(f"{version}: agents not trained: {missing}")
        for (seed, name), model in agents.items():
            res = predict(model, data, exp.settings, inference=True)
            errs[version, seed, name] = res["errors"]
            rows.append({"simulator": version, "seed": seed, "agent": name, **hedging_statistics(res, 0.95)})
        exp.load_trained()
        for name, model in exp.models.items():
            if "agent" not in name:
                res = predict(model, data, exp.settings, inference=True)
                rows.append({"simulator": version, "seed": np.nan, "agent": name, **hedging_statistics(res, 0.95)})
    OUT.mkdir(parents=True, exist_ok=True)
    per = pd.DataFrame(rows)
    per.to_csv(OUT / "per_seed.csv", index=False)
    np.savez_compressed(OUT / "errors.npz", inception=inception.astype(str),
                        **{"|".join(map(str, k)): v for k, v in errs.items()})

    # Differences of seed means. Initial weights and batch order of a given seed are common to both simulators, but the
    # training paths differ, so seeds are treated as independent (Welch t) for the simulator comparison.
    from scipy import stats as st
    codes, uniq = pd.factorize(pd.Series(inception), sort=True)
    members = [np.flatnonzero(codes == j) for j in range(len(uniq))]
    boots = {b: [np.concatenate([members[j] for j in row]) for row in
                 rb.circular_block_bootstrap(len(uniq), b, N_BOOT, np.random.default_rng(0))] for b in rb.BLOCKS}
    comparisons = [(f"wrds_2020 - original, {n}", ("wrds_2020", n), ("original", n)) for n in (rs.FULL, NO_IV_AGENT)]
    comparisons += [(f"no IV - full, {v}", (v, NO_IV_AGENT), (v, rs.FULL)) for v in VERSIONS]
    summary = []
    for label, (va, na), (vb, nb) in comparisons:
        for crit, f in STATS.items():
            a = np.array([f(errs[va, s, na]) for s in all_seeds])
            b = np.array([f(errs[vb, s, nb]) for s in all_seeds])
            row = {"comparison": label, "criterion": crit, "mean A": a.mean(), "sd A": a.std(ddof=1), "mean B": b.mean(),
                   "sd B": b.std(ddof=1), "diff": a.mean() - b.mean(), "A lower, same seed": int((a < b).sum()),
                   "A lower, all pairs %": 100 * float((a[:, None] < b[None, :]).mean())}
            if va != vb:
                ci = st.ttest_ind(a, b, equal_var=False).confidence_interval()
                row["seed CI low"], row["seed CI high"] = ci.low, ci.high
            else:
                d = a - b
                half = T975[len(d)] * d.std(ddof=1) / np.sqrt(len(d))
                row["seed CI low"], row["seed CI high"] = d.mean() - half, d.mean() + half
            for block, idx in boots.items():
                x = [np.mean([f(errs[va, s, na][i]) - f(errs[vb, s, nb][i]) for s in all_seeds]) for i in idx]
                row[f"boot{block} low"], row[f"boot{block} high"] = np.percentile(x, [2.5, 97.5])
            summary.append(row)
    summary = pd.DataFrame(summary)
    summary.to_csv(OUT / "summary.csv", index=False)
    with pd.option_context("display.width", 260, "display.max_columns", 30):
        print(per.pivot_table(index="seed", columns=["simulator", "agent"], values=["CVaR95", "MSE"]).round(4).T.to_string())
        print(per[per.seed.isna()][["simulator", "agent", "CVaR95", "MSE"]].to_string())
        print(summary.round(4).T.to_string())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["train", "evaluate"])
    ap.add_argument("--version", choices=VERSIONS)
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4])
    ap.add_argument("--threads", type=int, default=4)
    a = ap.parse_args()
    if a.stage == "train":
        rs.OUT = OUT
        rs.stage_train(a.version, SETUP, TC, a.seeds, a.threads)
    else:
        evaluate(a.seeds)
