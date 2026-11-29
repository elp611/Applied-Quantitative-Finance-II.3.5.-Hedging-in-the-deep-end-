"""
Here we build the stronger-prior variant of the daily IV-surface fit. This is a sensitivity analysis: the baseline fit in
src/data/wrds_download.py is left unchanged and remains our main specification.

Baseline (wrds_download.fit_all): GLS with the Appendix-B priors of Francois et al. (2022),
    A = X'X / s2 + R' Lambda^-1 R,   b = A^-1 (X'Y / s2 + R' Lambda^-1 mu),
with Lambda = diag(0.38, 5.60, 0.73, 1.00) x 1e-4 on (beta_1, beta_2, beta_3, beta_5), the beta_3 and
beta_5 priors centred on the previous day's fit, and s2 the OLS residual variance of the day.
We notice that, because X'X grows with the number of quotes, the prior has little weight on liquid days and the
skew/smile coefficients beta_3..beta_5 pick up day-to-day fitting noise.

Variant: we multiply the prior precision by `scale` (Lambda / scale), optionally with an
additional prior on beta_4 centred on its previous value (the published method has none):
    Lambda_k = diag(0.38, 5.60, 0.73, 1.00) x 1e-4 / scale,   beta_4 ~ N(beta_4,t-1, var_4 / scale).
We calibrate `scale` so that the roughness (sd of daily changes) of beta_3..beta_5 matches the
published 1996-2020 series. We underline that this is a calibration choice, not the published method.

Implementation: one pass over the quote cache stores the daily sufficient statistics
(X'X, X'Y, Y'Y, n, OLS fit, ATM priors), so the sequential fit for any prior is fast and gives
exactly the baseline when scale = 1 and no beta_4 prior.

Usage: see pipeline/run_strong_prior.py.
"""
from pathlib import Path

import numpy as np
import pandas as pd

from src.data.wrds_download import BAD_DAYS, BETAS, C_1M, PRIOR_VAR, R_MAT, factors

# Where we find the cached quotes and where we save the daily statistics
ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CACHE = ROOT / "data" / "interim" / "spx_cache"  # the quote cache written by wrds_download.py
STATS_FILE = ROOT / "data" / "interim" / "surface_daily_stats.npz"


# First we go once through all the quotes and keep, for every day, what the regression needs
def daily_statistics(years, cache=DEFAULT_CACHE, standard_only=True, path=STATS_FILE, rebuild=False):
    """Per-day sufficient statistics of the surface regression (same quote selection as fit_all)."""
    # if we already computed them we just load the file and keep the years we want
    if path.exists() and not rebuild:
        z = np.load(path, allow_pickle=False)
        keep = np.isin(pd.DatetimeIndex(z["date"]).year, list(years))
        return {k: z[k][keep] for k in z.files}
    out = {k: [] for k in ["date", "XtX", "XtY", "YtY", "n", "b_ols", "s2", "a1m", "a1y"]}
    for y in years:
        q = pd.read_parquet(cache / f"quotes_{y}.parquet")
        if standard_only:
            # only the standard monthly SPX options, as in the baseline fit (no weeklies, no SPXW)
            q = q[q.expiry_indicator.isna() & ~q.symbol.str.startswith("SPXW")]
        atm = pd.read_csv(cache / f"atm_{y}.csv", parse_dates=["date"]).set_index("date")
        for date, g in q.groupby("date"):
            if date in BAD_DAYS or len(g) < 10:
                continue  # we skip the bad days and the days with too few quotes to fit 5 coefficients
            X = factors(g.M.values, g.tau.values); Y = g.iv.values
            # the OLS fit of the day and its residual variance s2 (5 coefficients, so n - 5 degrees of freedom)
            b_ols, *_ = np.linalg.lstsq(X, Y, rcond=None)
            s2 = np.sum((X @ b_ols - Y) ** 2) / (len(Y) - 5)
            # the ATM priors: the observed 1-month and 1-year ATM vols, or the OLS fit if they are missing
            if date in atm.index and atm.loc[date, ["atm_1m", "atm_1y"]].notna().all():
                a1m, a1y = atm.loc[date, "atm_1m"], atm.loc[date, "atm_1y"]
            else:
                a1y = b_ols[0]; a1m = b_ols[0] + b_ols[1] * C_1M
            for k, v in zip(out, [np.datetime64(date, "D"), X.T @ X, X.T @ Y, Y @ Y, len(Y), b_ols, s2, a1m, a1y]):
                out[k].append(v)
        print(f"  statistics {y}", flush=True)
    # We go from lists to arrays and save them, so the next run does not have to read the quotes again
    out = {k: np.array(v) for k, v in out.items()}
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **out)
    return out


# Now onto the actual fit, day by day, with the prior we choose
def fit_sequential(st, scale=1.0, beta4_prior_var=None):
    """Sequential GLS fit on the daily statistics.
    scale: multiplier of the prior precisions (1 = baseline Appendix-B priors).
    beta4_prior_var: if given, prior beta_4 ~ N(beta_4,t-1, beta4_prior_var / scale) (not in the paper)."""
    pv = PRIOR_VAR / scale  # dividing the prior variances by scale makes the prior stronger
    R = R_MAT
    if beta4_prior_var is not None:
        # we add one row to R and one variance, for the extra prior on beta_4
        pv = np.r_[pv, beta4_prior_var / scale]
        R = np.vstack([R_MAT, np.eye(5)[3]])
    lam_inv = R.T @ np.diag(1 / pv) @ R  # the prior precision, the same on every day
    T = len(st["date"])
    B = np.empty((T, 5)); rmse = np.empty(T); prev = None
    for t in range(T):
        b_ols = st["b_ols"][t]; s2 = st["s2"][t]
        # the beta_3 and beta_5 priors are centred on yesterday's fit (on the first day on the OLS fit)
        p3, p5 = (b_ols[2], b_ols[4]) if prev is None else (prev[2], prev[4])
        mu = [st["a1y"][t], (st["a1m"][t] - st["a1y"][t]) / C_1M, p3, p5]
        if beta4_prior_var is not None:
            mu.append(b_ols[3] if prev is None else prev[3])
        # then the GLS formula of the docstring: b = A^-1 (X'Y / s2 + R' Lambda^-1 mu)
        A = st["XtX"][t] / s2 + lam_inv
        b = np.linalg.solve(A, st["XtY"][t] / s2 + R.T @ (np.array(mu) / pv))
        prev = b; B[t] = b
        # and the RMSE of the fit, which we get from the statistics without going back to the quotes
        sse = st["YtY"][t] - 2 * b @ st["XtY"][t] + b @ st["XtX"][t] @ b
        rmse[t] = np.sqrt(max(sse, 0.0) / st["n"][t])
    return pd.DataFrame(B, columns=BETAS, index=pd.DatetimeIndex(st["date"], name="date")).assign(
        n_options=st["n"], fit_rmse=rmse)


# Finally we check how rough the fitted series are, and how close they are to the published ones
def series_diagnostics(B, ref=None):
    """Roughness (sd of daily changes), lag-1 autocorrelation of changes and, if a reference series
    is given, the correlation of levels and of changes with it on common days."""
    d = B[BETAS].diff()
    rows = {"roughness": d.std(), "ac1_changes": d.apply(lambda s: s.autocorr()), "sd_level": B[BETAS].std()}
    if ref is not None:
        # we only keep the days that are in both series
        m = B[BETAS].join(ref[BETAS], rsuffix="_ref", how="inner")
        rows["corr_level_ref"] = pd.Series({b: m[b].corr(m[b + "_ref"]) for b in BETAS})
        rows["corr_changes_ref"] = pd.Series({b: m[b].diff().corr(m[b + "_ref"].diff()) for b in BETAS})
    return pd.DataFrame(rows).T
