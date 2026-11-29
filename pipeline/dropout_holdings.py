"""
In this file we research how do policies trained with active dropout differ from those trained without it.
We analyse mean absolute hedge-call holding, mean daily stock turnover and learned no-trade threshold of the
seed-repetition policies (with stock plus call, at 2% option cost) on the simulated test paths.

The output is going to be: data/results/seeds_drop/holdings.csv
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
import torch

import pipeline.run_seeds as rs
from src.models.training import predict
from src.utils import DATA_DIR

OUT = DATA_DIR / "results" / "seeds_drop" / "holdings.csv"


# The main function to run this important check, as we think the authors might have made a mistake.
def main(versions=("wrds_2022", "wrds_sp_2022"), seeds=(0, 1, 2, 3, 4)):
    rows = []
    for version in versions:  # We get the data and split it
        exp, cfg, tc = rs.setup_experiment(version, "straddle_with_call84", None)
        exp.prepare_data()
        nf = exp.splits["test"]["features"].shape[2]
        # We loop on drop being active or not and then we simulate and fetch the results to get the comparison
        for drop in (False, True):
            rs.DROP = drop
            for seed in seeds:
                f = (
                    (exp.model_dir / "deep_agent.pt")
                    if (seed == 0 and not drop)
                    else rs.seed_file(exp, seed, False)
                )
                if not f.exists():
                    continue
                m = rs.new_agent(exp, nf, False)
                m.load_state_dict(torch.load(f))
                out = predict(m, exp.splits["test"], exp.settings, inference=True)
                pos = out["positions"]  # with (N, T, 2): stock, call
                rows.append(
                    {
                        "simulator": version,
                        "dropout": drop,
                        "seed": seed,
                        "mean |call holding|": np.abs(pos[:, :, 1]).mean(),
                        "mean |stock trade|": np.abs(
                            np.diff(pos[:, :, 0], axis=1)
                        ).mean(),
                        "threshold": float(m.no_trade.threshold.item()),
                    }
                )
                print(rows[-1], flush=True)
    # We then set the dropout back to False as it is the standard
    rs.DROP = False
    df = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(
        df.groupby(["simulator", "dropout"])[
            ["mean |call holding|", "mean |stock trade|", "threshold"]
        ]
        .mean()
        .round(3)
    )


if __name__ == "__main__":
    main()
