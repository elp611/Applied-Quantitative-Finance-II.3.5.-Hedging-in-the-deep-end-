"""
This is a file for the diagnostics used in the written report (we highlight that no model is re-trained) we check for the following:

  1. The IV-surface fit quality: namely, the IV-RMSE of the original and of the WRDS betas on the same quotes, along with
     the coefficient roughness (std. of daily changes)
  2. The JIVR scores: Which are the average marginal and joint (copula) log scores of the original and WRDS
     parameter sets, in-sample and on 2021-2025 (which represents the out of sample for the original model)
  3. The behaviour of residuals : PIT uniformity (Kolmogorov-Smirnov) and Ljung-Box on squared residuals
  4. The nature of the simulated markets: such as the frequency of the 1% IV floor or the initial straddle premium
  5. THe hedging itself: the bootstrap 95% intervals of test-set risk measures and of the paired difference
     deep agent - best benchmark

Output: data/results/comparison/diagnostics_*.csv
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import numpy as np
import pandas as pd
from scipy.stats import kstest, norm
from statsmodels.stats.diagnostic import acorr_ljungbox

from src.data.load_inputs import BETAS, load_inputs
from src.features.jivr_estimation import (
    COLS,
    ROWS,
    Marginal,
    nig_cdf,
    nig_logpdf,
    start_values,
)
from src.features.jivr_simulation import run_simulation
from src.features.market_simulator import iv_surface
from src.utils import (
    DATA_DIR,
    load_config,
    problem_name,
    simulation_settings,
    loss_value,
)

OUT = DATA_DIR / "results" / "comparison"
DELTA = 1 / 252
SPLIT_DATE = pd.Timestamp("2021-01-01")


# We measure the surface fit, namely, how well the daily betas fit the option quotes
def surface_fit(cache, wrds_daily, original):
    """Daily IV-RMSE of both sets of betas on the standard-monthly OTM quotes."""
    w = wrds_daily.set_index("date")[BETAS]
    o = pd.DataFrame(original.betas, index=original.dates, columns=BETAS)
    rows = []
    # We fetch the monthly SPX quotes, drop the weekly, compare our betas and the paper's betas in 1996 to 2020 to them, and also our betas in 2021-2025
    for f in sorted(Path(cache).glob("quotes_*.parquet")):
        q = pd.read_parquet(
            f, columns=["date", "tau", "M", "iv", "expiry_indicator", "symbol"]
        )
        q = q[q.expiry_indicator.isna() & ~q.symbol.str.startswith("SPXW")]
        for date, g in q.groupby("date"):
            near = (g.M.abs() <= 0.2) & (
                g.tau <= 0.25
            )  # We want them near the money and close to maturity
            rec = {"date": date, "n": len(g)}
            for label, betas in (("wrds", w), ("original", o)):
                if date not in betas.index:
                    continue
                b = np.repeat(betas.loc[[date]].values, len(g), axis=0)
                err = g.iv.values - iv_surface(
                    g.M.values, g.tau.values, b, lower_bound=None
                )
                rec[f"rmse_{label}"] = np.sqrt(np.mean(err**2))
                rec[f"rmse_near_{label}"] = (
                    np.sqrt(np.mean(err[near.values] ** 2)) if near.any() else np.nan
                )
            rows.append(rec)
        print(f"  surface fit {f.stem}", flush=True)
    d = pd.DataFrame(rows)
    d["date"] = pd.to_datetime(d.date)
    pre, post = (
        d[d.date < SPLIT_DATE],
        d[d.date >= SPLIT_DATE],
    )  # We split them pre and post 2020 and make a dataframe
    table = pd.DataFrame(
        {
            "original betas, 1996-2020": [
                pre.rmse_original.mean(),
                pre.rmse_near_original.mean(),
            ],
            "WRDS betas, 1996-2020": [pre.rmse_wrds.mean(), pre.rmse_near_wrds.mean()],
            "WRDS betas, 2021-2025": [
                post.rmse_wrds.mean(),
                post.rmse_near_wrds.mean(),
            ],
        },
        index=["daily IV-RMSE (all quotes)", "daily IV-RMSE (|M|<=0.2, tau<=3m)"],
    )
    return table


# We go onto the roughness, which is just the standard deviation of the daily differences in betas
def roughness(wrds_daily, original):
    w = wrds_daily.set_index("date")[BETAS]
    o = pd.DataFrame(original.betas, index=original.dates, columns=BETAS)
    return pd.DataFrame(
        {
            "original, 1996-2020": o.diff().std(),
            "WRDS, 1996-2020": w[w.index < SPLIT_DATE].diff().std(),
            "WRDS, 2021-2025": w[w.index >= SPLIT_DATE].diff().std(),
        }
    ).T.add_prefix("sd of daily change ")


# We then go onto the scores: first we filter the series of parameters,
# then we construct a table and lastly we test if the residuals behave as we would expect
def filtered_scores(P, copula, B, Y):
    """Here we do firstly the daily marginal log scores(NIG log density adjusted for the conditional variance) (T x 6, order beta_1..beta_5, SP500),
    Gaussian scores z (we add the copula factor) (T x 6,order SP500, beta_1..beta_5) and residuals, for a parameter table P on series (B, Y).
    """
    P = pd.DataFrame(P, index=ROWS, columns=COLS)
    scores, eps_all, z = [], [], []
    for i, name in enumerate(BETAS + ["SP500"]):
        if name == "SP500":
            m = Marginal("SP500", B, Y=Y)  # We use the marginal class defined elsewhere
        else:
            free = [j for j in range(5) if j == i or P.iloc[1 + j, i] != 0]
            m = Marginal(name, B, i=i, free_theta=free)
        x = np.asarray(start_values(m, P), float)
        p = m.unpack(x)
        eps, h = m.filt(x)
        eps, h = eps[2:], h[2 : len(B)]
        scores.append(
            nig_logpdf(eps, p["zeta"], p["phi"]) - 0.5 * np.log(h * DELTA)
        )  # From the class we already have the tolls to calculate the logNIG
        eps_all.append(eps)
        z.append(
            norm.ppf(np.clip(nig_cdf(eps, p["zeta"], p["phi"]), 1e-10, 1 - 1e-10))
        )  # The ppf is the inverse of the cdf
    S = np.column_stack(scores)
    Z = np.column_stack([z[5]] + z[:5])
    C = copula
    copula_term = -0.5 * np.log(np.linalg.det(C)) - 0.5 * np.einsum(
        "ti,ij,tj->t", Z, np.linalg.inv(C) - np.eye(6), Z
    )  # This copula term was done with the aid of AI, I did not even know of the existence of this Einstein summation for the copula and its syntax
    return S, S.sum(axis=1) + copula_term, np.column_stack(eps_all), Z


# This function just averages the results and reports them in a table
def score_table(original, wrds, wrds_daily):
    d = wrds_daily.dropna(subset=BETAS + ["Ret_m_Rf_dvdy"]).reset_index(drop=True)
    B, Y, dates = d[BETAS].values, d.Ret_m_Rf_dvdy.values, d.date.values[2:]
    post = dates >= np.datetime64(SPLIT_DATE)
    pre = ~post
    rows = {}
    for label, inp in (("original parameters", original), ("WRDS parameters", wrds)):
        S, J, _, _ = filtered_scores(inp.P, inp.copula, B, Y)
        rows[label] = {
            "return log score 1996-2020": S[pre, 5].mean(),
            "return log score 2021-2025": S[post, 5].mean(),
            "joint log score 1996-2020": J[pre].mean(),
            "joint log score 2021-2025": J[post].mean(),
        }
    # We also give the original model on its own series for reference
    S, J, _, _ = filtered_scores(
        original.P, original.copula, original.betas, original.returns
    )
    rows["original parameters on original series"] = {
        "return log score 1996-2020": S[:, 5].mean(),
        "joint log score 1996-2020": J.mean(),
    }
    return pd.DataFrame(rows).T


# This function runs statistical tests on the residuals to check sanity
def residual_checks(wrds, wrds_daily):
    d = wrds_daily.dropna(subset=BETAS + ["Ret_m_Rf_dvdy"]).reset_index(drop=True)
    _, _, eps, Z = filtered_scores(
        wrds.P, wrds.copula, d[BETAS].values, d.Ret_m_Rf_dvdy.values
    )
    rows = []
    for k, name in enumerate(BETAS + ["SP500"]):
        u = norm.cdf(Z[:, [1, 2, 3, 4, 5, 0][k]])  # We transform
        lb = acorr_ljungbox(eps[:, k] ** 2, lags=[10])
        rows.append(
            {
                "series": name,
                "KS stat (PIT)": kstest(
                    u, "uniform"
                ).statistic,  # And then with a Kolmogorov Smirnov test we check if we have a uniform distribution
                "KS p-value": kstest(u, "uniform").pvalue,
                "Ljung-Box(10) eps^2 p-value": float(lb["lb_pvalue"].iloc[0]),
                "corr(eps_t, eps_t-1)": np.corrcoef(eps[1:, k], eps[:-1, k])[0, 1],
            }
        )
    return pd.DataFrame(rows)


# Now we start checking the simulations, we want to check how many times we hit the lower bound of 1% for the IV (we risk producing surfaces which are unrealistic)
def simulation_checks(settings):
    rows = []
    for v in ("original", "wrds"):
        # We use the same cache as the training pipelines (file name carries the settings/input fingerprint);
        # We simulate only if no matching cache exists
        z = run_simulation(dict(settings, data_version=v))
        B, S = z["B"], z["S"]
        iv1m = B[:, :, 0] + B[:, :, 1] * np.exp(-np.sqrt(4 / 12))
        # This is the IV of the 63-day ATM straddle strike along the path (moneyness and maturity change)
        tau = (63 - np.arange(S.shape[1] - 1)) / 252
        F = S[:, :-1] * np.exp((settings["r"] - settings["q"]) * tau)
        M = np.log(F / S[:, [0]]) / np.sqrt(tau)
        raw = np.stack(
            [
                iv_surface(M[:, t], tau[t], B[:, t], lower_bound=None)
                for t in range(len(tau))
            ],
            1,
        )
        rows.append(
            {
                "data_version": v,
                "1m ATM IV floored (% path-days)": 100 * (iv1m < 0.01).mean(),
                "straddle-strike IV floored (% path-days)": 100 * (raw < 0.01).mean(),
                "paths with any floored straddle IV (%)": 100
                * (raw < 0.01).any(1).mean(),
            }
        )
    return pd.DataFrame(rows)


# We run a bootstrap over the test paths, we return a 95% interval for strategies's risk and their spread difference
def bootstrap(errors_a, errors_b, stat, n_boot=2000, seed=0):
    rng = np.random.default_rng(seed)
    n = len(errors_a)
    a, b, d = np.empty(n_boot), np.empty(n_boot), np.empty(n_boot)
    for k in range(n_boot):
        idx = rng.integers(0, n, n)
        a[k], b[k] = stat(errors_a[idx]), stat(errors_b[idx])
        d[k] = a[k] - b[k]
    return np.percentile(a, [2.5, 97.5]), np.percentile(d, [2.5, 97.5])


# This function calculates intervals on the test hedging errors from different strategies
def hedging_intervals():
    comp = load_config("config_comparison.yml")["comparison"]
    rows = []
    for setup, cfg_file in comp["setups"].items():  # We fetch the loss type from config
        cfg = load_config(cfg_file)["agent"]
        loss = cfg["loss_type"]
        stat = (
            (lambda e: loss_value(e, "CVaR", 0.95))
            if loss == "CVaR"
            else (lambda e: np.mean(e**2))
        )
        for v in comp["data_versions"]:  # We fetch the hedging errors
            errs = dict(
                np.load(
                    DATA_DIR
                    / "results"
                    / v
                    / problem_name(cfg)
                    / "test_hedging_errors.npz"
                )
            )
            bench = [
                k for k in errs if k != "Deep RL agent"
            ]  # We set a benchmark which cannot be the RL agent
            best = min(
                bench, key=lambda k: stat(errs[k])
            )  # The second argument is telling the minimum what to compare
            for name, e in errs.items():
                ci, diff = bootstrap(
                    e, errs[best], stat
                )  # We use the function defined above to get the difference we were looking for
                rows.append(
                    {
                        "problem": problem_name(cfg),
                        "data_version": v,
                        "strategy": name,
                        "criterion": "CVaR95" if loss == "CVaR" else "MSE",
                        "value": stat(e),
                        "CI low": ci[0],
                        "CI high": ci[1],
                        "vs": best if name != best else "",
                        "diff CI low": diff[0] if name != best else np.nan,
                        "diff CI high": diff[1] if name != best else np.nan,
                        "test paths": len(e),
                    }
                )
    return pd.DataFrame(rows)


# The main function here just calls all other functions in this .py and runs them with the right input to then store the results in a csv file
def main(cache):
    OUT.mkdir(parents=True, exist_ok=True)
    settings = simulation_settings(load_config("config_simulation.yml"))
    original, wrds = load_inputs("original"), load_inputs("wrds")
    wrds_daily = pd.read_csv(
        DATA_DIR / "raw" / "wrds" / "spx_jivr_daily_wrds.csv", parse_dates=["date"]
    )

    print("hedging intervals")
    t = hedging_intervals()
    t.to_csv(OUT / "diagnostics_hedging_intervals.csv", index=False)
    print(t.round(4).to_string())
    print("simulations")
    t = simulation_checks(settings)
    t.to_csv(OUT / "diagnostics_simulation.csv", index=False)
    print(t.round(4).to_string())
    print("scores")
    t = score_table(original, wrds, wrds_daily)
    t.to_csv(OUT / "diagnostics_log_scores.csv")
    print(t.round(4).to_string())
    print("residuals")
    t = residual_checks(wrds, wrds_daily)
    t.to_csv(OUT / "diagnostics_residuals.csv", index=False)
    print(t.round(4).to_string())
    print("roughness")
    t = roughness(wrds_daily, original)
    t.to_csv(OUT / "diagnostics_roughness.csv")
    print(t.round(5).to_string())
    if cache and Path(cache).exists():
        print("surface fit")
        t = surface_fit(cache, wrds_daily, original)
        t.to_csv(OUT / "diagnostics_surface_fit.csv")
        print(t.round(5).to_string())
    else:
        print("no quote cache found - surface IV-RMSE skipped")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=str(DATA_DIR / "interim" / "spx_cache"))
    main(ap.parse_args().cache)
