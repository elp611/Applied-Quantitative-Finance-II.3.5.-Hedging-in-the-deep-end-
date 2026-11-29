"""
We replicate the estimation of the JIVR model as carried out in Francois, Galarneau-Vincent, Gauthier & Godin, 2023, Section 5.
We already have the daily series for the betas and the S&P 500 excess log-returns, since we created it in wrds_download.py.
In order to do this we go through the following steps (the equations are the small numbers between parentheses):
Step 1: each marginal distribution is estimated separately by virtue of maximum likelihood with standardized NIG
         innovations:
           The S&P 500 excess log-returns (3)-(4) using an NGARCH-NIG anchored on omega_R * IV_1m
           The beta_1 (long-term ATM level) (5) using an AR-NGARCH-NIG anchored on omega_1 * IV_1m
           The beta_2..beta_5 (6) using an AR-NGARCH-NIG
         The AR matrix denominated Theta is regularized by backward selection with the BIC while keeping its own lag.
Step 2: The Gaussian Copula: from the residuals -> to the NIG cdf -> to the Gaussian quantile -> finally to the correlation matrix.

These are the outputs (in --out, default data/raw/wrds):
    Parameters_wrds.csv           which share the same layout as data/raw/original/Parameters_2.csv
    Parameters_wrds_stderr.csv    which are the standard errors (inverse numerical Hessian)
    Copula_wrds.csv               which is the Gaussian copula correlation matrix (R, beta_1..beta_5)
    Estimation_summary_wrds.csv   which showcases the log-likelihoods, BIC, and selected Theta entries
    Time_series_of_h_wrds.csv, Time_series_of_betas_wrds.csv, SP500_wrds.csv
and adds the filtered h columns (which is the conditional variance) to spx_jivr_daily_wrds.csv.
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from numba import njit
from scipy.optimize import minimize
from scipy.special import k1e
from scipy.stats import norm, norminvgauss

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / "data" / "raw"
DELTA = 1 / 252
C_1M = np.exp(
    -np.sqrt((1 / 12) / 0.25)
)  # where IV(M=0, tau=1/12) = beta_1 + beta_2 * C_1M
BETAS = ["beta_1", "beta_2", "beta_3", "beta_4", "beta_5"]
ROWS = [
    r"$\alpha$",
    r"$\theta_1$",
    r"$\theta_2$",
    r"$\theta_3$",
    r"$\theta_4$",
    r"$\theta_5$",
    r"$\nu$",
    r"$\sigma\sqrt{252}$",
    r"$\omega$",
    r"$\kappa$",
    r"$a$",
    r"$\gamma$",
    r"$\beta_{NIG}$",
    r"$\gamma_{NIG}$",
]
COLS = [r"\betas_1", r"\betas_2", r"\betas_3", r"\betas_4", r"\betas_5", "SP500"]


# We start with the NIG for the innovations, which is parameterized by (zeta, phi) in the paper.
# The standardized NIG (mean 0, variance 1) is then converted to the classical parameterization (alpha, beta, mu, delta) for the logpdf and cdf functions.


def nig_params(zeta, phi):
    alpha = np.sqrt(phi**2 + zeta**2)
    delta = phi**3 / alpha**2
    mu = -zeta * phi**2 / alpha**2
    return alpha, zeta, mu, delta


def nig_logpdf(x, zeta, phi):
    alpha, beta, mu, delta = nig_params(zeta, phi)
    q = np.sqrt(delta**2 + (x - mu) ** 2)
    y = alpha * q
    return (
        np.log(alpha * delta / np.pi)
        + np.log(
            k1e(y)
        )  # This k1e is the exponentially scaled modified Bessel function of the second kind that pops up in the NIG density.
        - y
        - np.log(q)
        + delta * phi
        + beta * (x - mu)
    )


def nig_cdf(x, zeta, phi):
    alpha, beta, mu, delta = nig_params(zeta, phi)
    return norminvgauss.cdf(x, alpha * delta, beta * delta, loc=mu, scale=delta)


# Now this is very interesting, while doing the code we saw that it took very long to run and thus we asked AI to find a way to speed up things.
# It suggested the @njit(cache=True) decorator (from the numba package).
# The variance filters are GARCH recursions: h_{t+1} depends on h_t, so the
# loop over the circa 7,500 days cannot be vectorised with NumPy and has to run day by day in Python.
# njit compiles the function to machine code the first time it is called (cache=True saves the
# compiled version on disk, so later runs skip the compilation). One pass over the sample takes
# about 0.1-0.2 ms instead of 30-40 ms (150-370 times faster); since the likelihood is evaluated
# tens of thousands of times, this brings the estimation from hours down to minutes.
# Compiled functions only accept NumPy arrays and numbers, which is why pandas and scipy
# (e.g. k1e in nig_logpdf) are used outside these functions.
@njit(cache=True)
def _psi(z, zeta, phi):
    return (phi**2 / (phi**2 + zeta**2)) * (
        -zeta * z + phi**2 - phi * np.sqrt(phi**2 + zeta**2 - (zeta + z) ** 2)
    )


# We start with the recursions!
# All the following filter functions roles are to compute the standardized innovations eps and the conditional variance h for each day t stopping early if it is negative.


@njit(cache=True)
def _filter_beta(B, i, alpha, theta, nu, omega, sig2, kappa, a, gamma, h0):
    # Returns (eps, h). The mean eq. uses B[t-1] and B[t-2,1] if nu != 0. The variance is anchored on
    # (omega * IV_1m,t)^2 if omega > 0 (beta_1) else on sig2 (beta_2..5).
    T = B.shape[0]
    eps = np.full(T, np.nan)
    h = np.empty(T + 1)
    h[0] = h0
    for t in range(T):
        if h[t] <= 0:
            return eps, h
        e = 0.0
        if t >= 2:
            mu = alpha + nu * B[t - 2, 1]
            for j in range(5):
                mu += theta[j] * B[t - 1, j]
            e = (B[t, i] - mu) / np.sqrt(h[t] * (1 / 252))
            eps[t] = e
        lr = (
            (omega * (B[t, 0] + B[t, 1] * np.exp(-np.sqrt(4 / 12)))) ** 2
            if omega > 0
            else sig2
        )
        h[t + 1] = lr + kappa * (h[t] - lr) + a * h[t] * (e * e - 1 - 2 * e * gamma)
    return eps, h


@njit(cache=True)
def _filter_ret(Y, B, lam, omega, kappa, a, gamma, zeta, phi, h0):
    T = Y.shape[0]
    eps = np.full(T, np.nan)
    h = np.empty(T + 1)
    h[0] = h0
    for t in range(T):
        if h[t] <= 0:
            return eps, h
        z = np.sqrt(h[t] * (1 / 252))
        e = 0.0
        if t >= 2:
            e = (Y[t] - _psi(-lam * z, zeta, phi) + _psi((1 - lam) * z, zeta, phi)) / z
            eps[t] = e
        lr = (omega * (B[t, 0] + B[t, 1] * np.exp(-np.sqrt(4 / 12)))) ** 2
        h[t + 1] = lr + kappa * (h[t] - lr) + a * h[t] * (e * e - 1 - 2 * e * gamma)
    return eps, h


# We develop the marginal class which is the main player of the estimation.
# It contains the parameter layout, the likelihood, the filter, and the optimization routine.
class Marginal:
    # Parameter vector layout where only free entries are optimized:
    # beta eqs : [alpha, theta_j (free j), (nu), sigma | omega, kappa, a, gamma, zeta, phi]
    # returns  : [lambda, omega, kappa, a, gamma, zeta, phi]

    def __init__(self, name, B, Y=None, i=None, free_theta=None):
        self.name, self.B, self.Y, self.i = name, B, Y, i
        self.is_ret = name == "SP500"
        self.free_theta = list(range(5)) if free_theta is None else sorted(free_theta)

    # We need to know the names of the parameters in order to unpack the vector into a dictionary for the likelihood and filter functions.
    def names(self):
        if self.is_ret:
            return ["lambda", "omega", "kappa", "a", "gamma", "zeta", "phi"]
        n = ["alpha"] + [f"theta_{j + 1}" for j in self.free_theta]
        if self.i == 1:
            n.append("nu")
        n.append("omega" if self.i == 0 else "sigma")
        return n + ["kappa", "a", "gamma", "zeta", "phi"]

    # Here we unpack the parameter vector into a dictionary for easier access in the likelihood and filter functions. This structure was suggested by AI.

    def unpack(self, x):
        return dict(zip(self.names(), x))

    # We compute the initial variance for the filter.
    def h0(self, p):
        if self.is_ret or self.i == 0:
            return (p["omega"] * (self.B[0, 0] + self.B[0, 1] * C_1M)) ** 2
        return p["sigma"] ** 2

    # Here we just use the functions defined above to compute the standardized innovations and the conditional variance for each day t.
    # First we unpack , then we check if it is a beta or return equation, and finally we call the appropriate filter function.
    def filt(self, x):
        p = self.unpack(x)
        if self.is_ret:
            return _filter_ret(
                self.Y,
                self.B,
                p["lambda"],
                p["omega"],
                p["kappa"],
                p["a"],
                p["gamma"],
                p["zeta"],
                p["phi"],
                self.h0(p),
            )
        theta = np.zeros(5)
        for j in self.free_theta:
            theta[j] = p[f"theta_{j + 1}"]

        # I did not know there was a get method for dictionaries, but it is very useful to provide a default value if the key is not present.

        omega = p.get("omega", 0.0)
        sig2 = p["sigma"] ** 2 if "sigma" in p else 0.0
        return _filter_beta(
            self.B,
            self.i,
            p["alpha"],
            theta,
            p.get("nu", 0.0),
            omega,
            sig2,
            p["kappa"],
            p["a"],
            p["gamma"],
            self.h0(p),
        )

    # The negative log-likelihood is computed by first checking if the parameters are in the valid range,
    # then filtering the data to get the standardized innovations and conditional variance,
    # and finally computing the log-likelihood using the NIG density and the conditional variance.

    def nll(self, x):
        p = self.unpack(x)
        if not (
            0 < p["kappa"] < 1
            and p["a"] > 0
            and p["phi"] > 0
            and p["kappa"] - p["a"] * (1 + p["gamma"] ** 2) >= 0
        ):
            return 1e10
        eps, h = self.filt(x)
        e = eps[2:]
        if np.any(~np.isfinite(e)) or np.any(h[2 : len(eps)] <= 0):
            return 1e10
        # where the density of the observation = NIG density of eps / sqrt(h * Delta)
        ll = (
            nig_logpdf(e, p["zeta"], p["phi"]).sum()
            - 0.5
            * np.log(
                h[2 : len(eps)] * DELTA
            ).sum()  # The subtraction of the log of the conditional variance and Delta is due to the change of variable from the standardized innovations to the actual observations.
        )
        return -ll if np.isfinite(ll) else 1e10

    # We define the box limits for the parameters to be used in the optimization routine.

    def bounds(self):
        b = {
            "alpha": (-1, 1),
            "nu": (-2, 2),
            "sigma": (1e-5, 5),
            "omega": (1e-3, 5),
            "lambda": (-50, 50),
            "kappa": (1e-4, 0.9999),
            "a": (1e-5, 0.9),
            "gamma": (-20, 20),
            "zeta": (-5, 5),
            "phi": (0.05, 20),
        }
        return [
            b.get(n, (-2, 2)) for n in self.names()
        ]  # The bounds are set to (-2, 2) for any parameter not explicitly listed in the dictionary.

    # The fit method is the main optimization routine that finds the best parameters by minimizing the negative log-likelihood in different optimization algorithms.

    def fit(self, x0):
        x0 = np.asarray(x0, float)
        scale = np.maximum(np.abs(x0), 1e-3)
        f = lambda u: self.nll(u * scale)
        bnds = [(lo / s, hi / s) for (lo, hi), s in zip(self.bounds(), scale)]
        best, converged = None, False
        for method in ("L-BFGS-B", "Nelder-Mead", "L-BFGS-B"):
            start = best.x if best is not None else x0 / scale
            opts = (
                {"maxiter": 20000, "maxfun": 40000}
                if method == "L-BFGS-B"
                else {
                    "maxiter": 40000,
                    "maxfev": 40000,
                    "xatol": 1e-7,
                    "fatol": 1e-7,
                    "adaptive": True,
                }
            )
            # Bounds are enforced in every stage (scipy >= 1.7 supports bounds for Nelder-Mead too).
            r = minimize(f, start, method=method, bounds=bnds, options=opts)
            converged = converged or bool(r.success)
            if best is None or r.fun <= best.fun:
                best = r
        # Explicit final validation: the selected point must lie inside the declared box and
        # be admissible (finite likelihood, not the 1e10 penalty value).
        x_final = best.x * scale
        for n, v, (lo, hi) in zip(self.names(), x_final, self.bounds()):
            if not (lo - 1e-12 <= v <= hi + 1e-12):
                raise RuntimeError(f"{self.name}: {n} = {v:.6g} outside bounds [{lo}, {hi}]")
        if not np.isfinite(best.fun) or best.fun >= 1e10:
            raise RuntimeError(f"{self.name}: no admissible parameter vector found")
        if not converged:   # (an L-BFGS-B polish often stops with "ABNORMAL" at an optimum already reached)
            print(f"  warning: {self.name}: no optimization stage reported convergence ({best.message})")
        self.x = x_final
        self.ll = -best.fun
        self.k = len(self.x)
        return self

    # The standard errors are computed from the inverse of the Hessian of the negative log-likelihood using central differences.
    # If the Hessian is not invertible or a diagonal entry is negative, NaN values are returned. This is the textbook way of computing standard errors in maximum likelihood estimation.
    # But we do not know if the authors of the original paper compute them the same way.

    def stderr(self):
        x = self.x
        k = len(x)
        hstep = 1e-4 * np.maximum(np.abs(x), 1e-3)
        H = np.zeros((k, k))
        f0 = self.nll(x)
        for a in range(k):
            for b in range(a, k):
                ea = np.zeros(k)
                eb = np.zeros(k)
                ea[a] = hstep[a]
                eb[b] = hstep[b]
                if a == b:
                    H[a, a] = (self.nll(x + ea) - 2 * f0 + self.nll(x - ea)) / hstep[
                        a
                    ] ** 2
                else:
                    H[a, b] = H[b, a] = (
                        self.nll(x + ea + eb)
                        - self.nll(x + ea - eb)
                        - self.nll(x - ea + eb)
                        + self.nll(x - ea - eb)
                    ) / (4 * hstep[a] * hstep[b])
        try:
            cov = np.linalg.inv(H)
            return np.sqrt(np.where(np.diag(cov) > 0, np.diag(cov), np.nan))
        except np.linalg.LinAlgError:
            return np.full(k, np.nan)


# We now set the starting values, the iloc look scary, but they are just the values from the Parameters_2.csv file (which is the DataFrame P) for the corresponding parameter and beta equation.
def start_values(m, P):
    # Starting values from an existing parameter table P (which is the DataFrame with ROWS x COLS).
    if m.is_ret:
        c = P["SP500"]
        return [
            c.iloc[0],
            c.iloc[8],
            c.iloc[9],
            c.iloc[10],
            c.iloc[11],
            c.iloc[12],
            c.iloc[13],
        ]
    c = P.iloc[
        :, m.i
    ]  # which selects the column corresponding to the beta equation (m.i) from the parameter table P
    x = [c.iloc[0]] + [c.iloc[1 + j] for j in m.free_theta]
    if m.i == 1:
        x.append(c.iloc[6])
    x.append(c.iloc[8] if m.i == 0 else c.iloc[7])
    return x + [c.iloc[9], c.iloc[10], c.iloc[11], c.iloc[12], c.iloc[13]]


# The warm_start function is used to initialize the optimization routine with the parameter values from a previously fitted model called (m_old) for the new model (m_new).
# It ensures that the starting values for the optimization are reasonable and can help speed up convergence. If a parameter is not present in the old model, it is initialized to 0.0 in the new model.
def warm_start(m_new, m_old):

    p = m_old.unpack(m_old.x)
    return [p[n] if n in p else 0.0 for n in m_new.names()]


# This is just the Bayesian Information Criterion (BIC) formula, which is used for model selection in the backward elimination of off-diagonal Theta entries.
def bic(m, T):
    return m.k * np.log(T) - 2 * m.ll


# The backward_selection function performs backward elimination of off-diagonal Theta entries using the previously defined BIC.
def backward_selection(name, B, i, P, log=print):

    T = len(B) - 2
    # cur is the current model, which is the result of fitting the Marginal model with the given name, B, and i, using the starting values from the parameter table P.
    cur = Marginal(name, B, i=i, free_theta=range(5)).fit(
        start_values(Marginal(name, B, i=i), P)
    )
    full_ll = cur.ll
    # The logs are printed to show the full model log-likelihood and BIC for the current model. (A good suggestion by AI to keep track of things)
    log(f"  {name}: full model logL {cur.ll:,.1f}  BIC {bic(cur, T):,.1f}")
    # We eliminate off-diagonal thetas entries one by one, we start with the one that lowers the BIC the most, and we continue until no further improvement is possible.
    while True:
        cands = [j for j in cur.free_theta if j != i]
        if not cands:
            break
        trials = []
        for j in cands:
            m = Marginal(name, B, i=i, free_theta=[k for k in cur.free_theta if k != j])
            trials.append((bic(m.fit(warm_start(m, cur)), T), j, m))
        best_bic, j, m = min(trials, key=lambda t: t[0])
        if best_bic >= bic(cur, T):
            break
        log(f"    drop theta_{j + 1}: BIC {best_bic:,.1f}")
        cur = m
    return cur, full_ll


# We define the driver function that estimates the JIVR model on the given data (dates, B, Y) using the starting values from the parameter table P_start.
# This was a lot of work, also because we had no reference code, we had to ask for the help of AI.
def estimate(dates, B, Y, P_start, select=True, fixed_pattern=None, log=print):
    T = len(B) - 2
    models, full_lls = {}, {}
    for i, name in enumerate(BETAS):
        if select:
            models[name], full_lls[name] = backward_selection(name, B, i, P_start, log)
        else:
            free = [j for j in range(5) if j == i or fixed_pattern.iloc[1 + j, i] != 0]
            m = Marginal(name, B, i=i, free_theta=free)
            models[name] = m.fit(start_values(m, P_start))
            full_lls[name] = np.nan
        log(
            f"  {name}: logL {models[name].ll:,.1f}  theta kept {[j + 1 for j in models[name].free_theta]}"
        )
    m = Marginal("SP500", B, Y=Y)
    models["SP500"] = m.fit(start_values(m, P_start))
    full_lls["SP500"] = np.nan
    log(f"  SP500: logL {models['SP500'].ll:,.1f}")

    # parameter table (same layout as Parameters_2.csv) coadiuvated with standard errors
    P = pd.DataFrame(0.0, index=ROWS, columns=COLS)
    SE = pd.DataFrame(np.nan, index=ROWS, columns=COLS)
    rowmap = {
        "alpha": 0,
        "lambda": 0,
        "nu": 6,
        "sigma": 7,
        "omega": 8,
        "kappa": 9,
        "a": 10,
        "gamma": 11,
        "zeta": 12,
        "phi": 13,
        **{f"theta_{j}": j for j in range(1, 6)},
    }
    # We fill the parameter table P and the standard error table SE with the estimated parameters and their standard errors for each model.

    for c, key in zip(COLS, BETAS + ["SP500"]):
        mm = models[key]
        se = mm.stderr()
        for (n, v), s in zip(mm.unpack(mm.x).items(), se):
            P.loc[ROWS[rowmap[n]], c] = v
            SE.loc[ROWS[rowmap[n]], c] = s

    # Now the Gaussian copula on the residuals ordered R, beta_1..beta_5
    eps = {key: models[key].filt(models[key].x)[0][2:] for key in ["SP500"] + BETAS}
    # The eps dictionary contains the standardized innovations for each model, which are then transformed to the Gaussian quantiles using the NIG cdf and the inverse normal cdf (norm.ppf).
    # For each series we take its estimated NIG parameters, turn the residuals into uniforms with the NIG cdf,
    # and then into standard normal scores with norm.ppf. The clip keeps the uniforms strictly between 0 and 1,
    # otherwise an extreme residual would give norm.ppf = -inf or +inf.
    Z = []
    for k in ["SP500"] + BETAS:
        p = models[k].unpack(models[k].x)
        u = np.clip(nig_cdf(eps[k], p["zeta"], p["phi"]), 1e-10, 1 - 1e-10)
        Z.append(norm.ppf(u))
    Z = np.column_stack(Z)
    labels = ["SP500"] + BETAS
    copula = pd.DataFrame(np.corrcoef(Z.T), index=labels, columns=labels)

    # This is just the filtered h (columns beta_1..beta_5, SP500) aligned with the dates
    H = np.column_stack(
        [models[k].filt(models[k].x)[1][: len(B)] for k in BETAS + ["SP500"]]
    )
    # And this is just a summary table with the log-likelihoods, BIC, and selected Theta entries for each model.
    summary = pd.DataFrame(
        {
            "logL": [models[k].ll for k in BETAS + ["SP500"]],
            "logL_full_theta": [full_lls[k] for k in BETAS + ["SP500"]],
            "n_params": [models[k].k for k in BETAS + ["SP500"]],
            "BIC": [bic(models[k], T) for k in BETAS + ["SP500"]],
            "theta_kept": [
                (
                    ",".join(str(j + 1) for j in models[k].free_theta)
                    if k != "SP500"
                    else ""
                )
                for k in BETAS + ["SP500"]
            ],
        },
        index=BETAS + ["SP500"],
    )
    summary.loc["sample", "logL"] = np.nan
    summary.loc["sample", "theta_kept"] = (
        f"{pd.Timestamp(dates[0]).date()} -> {pd.Timestamp(dates[-1]).date()}, T={len(B)}"  # This is useful to record which sample was used for the estimation.
    )
    return P, SE, copula, H, summary


# We load the original data
def load_original():
    b = pd.read_csv(RAW / "original" / "Time_series_of_betas_random.csv")
    y = pd.read_csv(RAW / "original" / "SP500_random.csv")
    dates = pd.to_datetime(b.iloc[:, 0], format="mixed", dayfirst=True).values
    return dates, b[BETAS].values, y.iloc[:, 1].values


# The main function is the entry point of the script, which handles command-line arguments, loads data, and calls the estimation function.
def main(validate_original, out, no_select, end_date=None, daily=None):
    # daily: the file of daily betas + excess returns to estimate on (default: the SPX file of wrds_download.py;
    # the SMI file of src/data/smi_build.py is data/raw/smi_jivr/smi_jivr_daily.csv)
    daily = Path(daily) if daily is not None else RAW / "wrds" / "spx_jivr_daily_wrds.csv"
    P2 = pd.read_csv(
        RAW / "original" / "Parameters_2.csv", index_col=0
    )  # This is the parameter table from the original paper, which is used as starting values for the estimation. and, with --no-select, as the fixed Theta pattern.
    P2.index = ROWS
    out.mkdir(parents=True, exist_ok=True)
    if validate_original:
        dates, B, Y = load_original()
        print(
            f"Re-estimating on original inputs ({len(B)} days), Theta pattern of Parameters_2 fixed"
        )
        P, SE, cop, H, summ = estimate(dates, B, Y, P2, select=False, fixed_pattern=P2)
        print("\nRe-estimated parameters:\n", P.round(4).to_string())
        print("\nParameters_2.csv:\n", P2.round(4).to_string())
        print("\nCopula:\n", cop.round(2).to_string())
        print("\n", summ.to_string())
        return

    # here the daily surface factors + returns are the ones produced by src/data/wrds_download.py (always the full WRDS file);
    # we note that with --end-date the estimation only uses the days up to that date (chronological cutoff)
    # What this part does is to read the daily data from the WRDS CSV file, filter it by the end date if provided, and prepare the data for estimation.
    d = pd.read_csv(daily, parse_dates=["date"])
    if end_date is not None:
        d = d[d.date <= pd.Timestamp(end_date)]
    path = out / daily.name
    d = d.drop(columns=[c for c in d.columns if c.startswith("h_")])
    d = d.dropna(subset=BETAS + ["Ret_m_Rf_dvdy"]).reset_index(drop=True)
    B, Y = d[BETAS].values, d.Ret_m_Rf_dvdy.values
    print(
        f"Estimating JIVR on {len(d):,} days {d.date.min().date()} -> {d.date.max().date()}"
    )
    P, SE, cop, H, summ = estimate(
        d.date.values, B, Y, P2, select=not no_select, fixed_pattern=P2
    )

    P.to_csv(out / "Parameters_wrds.csv", index_label="Row")
    SE.to_csv(out / "Parameters_wrds_stderr.csv", index_label="Row")
    cop.to_csv(out / "Copula_wrds.csv")
    summ.to_csv(out / "Estimation_summary_wrds.csv")

    hcols = [f"h_{c}" for c in BETAS] + ["h_SP500"]
    d[hcols] = H
    d.to_csv(path, index=False, date_format="%Y-%m-%d")
    dates = d.date.dt.strftime("%d-%b-%Y")
    # We just save the daily S&P 500 excess log-returns and the betas in separate CSV files which will be inputs of the simulator.
    pd.DataFrame({"Date": dates, "Ret_m_Rf_dvdy": d.Ret_m_Rf_dvdy}).to_csv(
        out / "SP500_wrds.csv", index=False
    )
    pd.concat([dates.rename("Dates"), d[BETAS]], axis=1).to_csv(
        out / "Time_series_of_betas_wrds.csv", index=False
    )
    h = pd.DataFrame(H, columns=BETAS + ["SP500"])
    h.insert(0, "Date", dates)
    h.to_csv(out / "Time_series_of_h_wrds.csv", index=False)
    print("\nParameters:\n", P.round(4).to_string())
    print("\nCopula:\n", cop.round(2).to_string())
    print("\n", summ.to_string())
    print(f"\nSaved to {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--validate-original", action="store_true")
    ap.add_argument(
        "--no-select",
        action="store_true",
        help="keep the Theta pattern of Parameters_2.csv",
    )
    ap.add_argument("--out", type=Path, default=RAW / "wrds")
    ap.add_argument(
        "--end-date",
        default=None,
        help="last day used in the estimation, e.g. 2022-12-31 (output e.g. --out data/raw/wrds_2022)",
    )
    ap.add_argument(
        "--daily",
        type=Path,
        default=None,
        help="daily betas + returns file (default data/raw/wrds/spx_jivr_daily_wrds.csv)",
    )
    a = ap.parse_args()
    main(a.validate_original, a.out, a.no_select, a.end_date, a.daily)
