"""
Here we produce the tables and figures we use to compare the original data (Francois et al., 1996-2020) with our
WRDS re-estimation (1996-2025).
"""
import matplotlib

matplotlib.use("Agg")  # we only save the figures to files, we never open a window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from src.features.jivr_simulation import C_1M

# The common look of all the figures, one colour and one label per data version
plt.rcParams.update({"figure.dpi": 120, "axes.grid": True, "grid.alpha": 0.3, "font.size": 9})
COLORS = {"original": "#1f77b4", "wrds": "#d62728"}
LABELS = {"original": "Original (1996-2020)", "wrds": "WRDS (1996-2025)"}
# The rows of the parameter matrix P and the series in its columns
PARAM_NAMES = ["alpha / lambda", "theta_1", "theta_2", "theta_3", "theta_4", "theta_5", "nu", "sigma*sqrt(252)",
               "omega", "kappa", "a", "gamma", "beta_NIG", "gamma_NIG"]
SERIES = ["beta_1", "beta_2", "beta_3", "beta_4", "beta_5", "SP500"]


# ----------------------------------------------------------------------------- historical data
# First we compare the estimated JIVR parameters of the two versions
def parameter_comparison(inputs):
    """We build a side-by-side table of the JIVR parameters of each data version (non-zero entries only)."""
    rows = []
    for j, series in enumerate(SERIES):
        for i, pname in enumerate(PARAM_NAMES):
            vals = {v: inp.P[i, j] for v, inp in inputs.items()}
            if all(abs(x) < 1e-12 for x in vals.values()):
                continue  # we skip the parameters that are zero in every version (not estimated)
            rows.append({"series": series, "parameter": pname, **vals})
    table = pd.DataFrame(rows)
    if {"original", "wrds"} <= set(table.columns):
        table["difference"] = table["wrds"] - table["original"]
    return table


# Then the correlations of the copula, one row per pair of series
def copula_comparison(inputs):
    labels = ["SP500"] + SERIES[:5]
    rows = []
    for a in range(6):
        for b in range(a + 1, 6):  # only the upper triangle, the matrix is symmetric
            rows.append({"pair": f"{labels[a]} / {labels[b]}", **{v: inp.copula[a, b] for v, inp in inputs.items()}})
    return pd.DataFrame(rows)


# Here we plot the historical betas of both versions over time
def plot_historical_series(inputs, path):
    """Betas and 1-month ATM IV of both data versions over time."""
    fig, axes = plt.subplots(3, 2, figsize=(11, 8), sharex=True)
    for v, inp in inputs.items():
        d = inp.dates
        for k in range(5):
            axes.flat[k].plot(d, inp.betas[:, k], lw=0.6, color=COLORS[v], label=LABELS[v], alpha=0.8)
            axes.flat[k].set_title(f"beta_{k + 1}")
        # the last panel: the 1-month ATM implied volatility, which we get from beta_1 and beta_2
        iv1m = inp.betas[:, 0] + inp.betas[:, 1] * C_1M
        axes.flat[5].plot(d, iv1m, lw=0.6, color=COLORS[v], alpha=0.8)
        axes.flat[5].set_title("1-month ATM implied volatility")
    axes.flat[0].legend(loc="upper left")
    fig.suptitle("IV-surface coefficients: original series vs WRDS re-estimation")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


# ----------------------------------------------------------------------------- simulated markets
# Now onto the simulated markets: we summarize the returns and the implied volatility of the paths
def simulated_market_statistics(sims, T):
    rows = []
    for v, sim in sims.items():
        ret = np.log(sim["S"][:, -1] / sim["S"][:, 0])  # the log-return over the whole horizon
        daily = np.diff(np.log(sim["S"]), axis=1)        # and the daily log-returns
        iv0 = sim["B"][:, 0, 0] + sim["B"][:, 0, 1] * C_1M
        ivT = sim["B"][:, -1, 0] + sim["B"][:, -1, 1] * C_1M
        rows.append({
            "data_version": v, "paths": len(ret),
            f"{T}d log-return mean": ret.mean(), f"{T}d log-return std": ret.std(),
            f"{T}d return 1% quantile": np.quantile(ret, 0.01), f"{T}d return 99% quantile": np.quantile(ret, 0.99),
            "realized vol (ann.)": daily.std() * np.sqrt(252),
            "daily return skewness": pd.Series(daily.ravel()).skew(),
            "daily return excess kurtosis": pd.Series(daily.ravel()).kurt(),
            # kurtosis is dominated by a few explosive-variance paths, so also report how many there are
            "paths with a daily move > 15% (%)": 100 * (np.abs(daily).max(axis=1) > 0.15).mean(),
            "excess kurtosis excl. those paths": pd.Series(daily[np.abs(daily).max(axis=1) <= 0.15].ravel()).kurt(),
            "ATM 1m IV at t=0 (mean)": iv0.mean(), f"ATM 1m IV at t={T} (mean)": ivT.mean(),
            f"ATM 1m IV at t={T} (95% quantile)": np.quantile(ivT, 0.95),
        })
    return pd.DataFrame(rows).set_index("data_version").T  # we transpose so that each version is a column


# And the same information as histograms
def plot_simulated_markets(sims, path):
    fig, axes = plt.subplots(1, 3, figsize=(12, 3.5))
    for v, sim in sims.items():
        ret = np.log(sim["S"][:, -1] / sim["S"][:, 0])
        ivT = sim["B"][:, -1, 0] + sim["B"][:, -1, 1] * C_1M
        daily = np.diff(np.log(sim["S"]), axis=1).ravel()
        kw = dict(bins=120, density=True, histtype="step", color=COLORS[v], label=LABELS[v])
        axes[0].hist(ret, range=(-0.5, 0.35), **kw)
        axes[1].hist(ivT, range=(0, 0.8), **kw)
        axes[2].hist(daily, range=(-0.08, 0.08), log=True, **kw)  # log scale so that we can see the tails
    axes[0].set_title("Horizon log-return")
    axes[1].set_title("1-month ATM IV at the horizon")
    axes[2].set_title("Daily log-returns (log scale)")
    axes[0].legend()
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


# ----------------------------------------------------------------------------- hedging
# Here we compare the distribution of the hedging errors, one panel per strategy
def plot_hedging_errors(errors_by_version, problem, path):
    """errors_by_version: {version: {strategy: errors}}"""
    strategies = list(next(iter(errors_by_version.values())).keys())
    fig, axes = plt.subplots(1, len(strategies), figsize=(4 * len(strategies), 3.3), sharey=True)
    axes = np.atleast_1d(axes)  # so that it also works with a single strategy
    for ax, s in zip(axes, strategies):
        # we cut the extreme 0.1% on each side, otherwise a few paths stretch the x-axis
        all_err = np.concatenate([e[s] for e in errors_by_version.values()])
        lo, hi = np.quantile(all_err, [0.001, 0.999])
        for v, errs in errors_by_version.items():
            ax.hist(errs[s], bins=100, range=(lo, hi), density=True, histtype="step", color=COLORS[v], label=LABELS[v])
        ax.set_title(s)
        ax.set_xlabel("hedging error (loss > 0)")
    axes[0].legend()
    fig.suptitle(problem)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


# And finally the learning curves, to check that the training converged
def plot_learning_curves(histories, path):
    """histories: {(version, problem, strategy): DataFrame}"""
    items = [(k, h) for k, h in histories.items() if len(h) and "epoch" in h]   # grid-selected thresholds have no epochs
    if not items:
        return
    fig, axes = plt.subplots(1, len(items), figsize=(3.6 * len(items), 3), squeeze=False)
    for ax, ((v, prob, s), h) in zip(axes[0], items):
        # the training loss as a full line and the validation loss dashed
        ax.plot(h.epoch, h.train_loss, label="train", color=COLORS[v])
        ax.plot(h.epoch, h.valid_loss, label="valid", color=COLORS[v], ls="--")
        ax.set_title(f"{s}\n{v} | {prob[:22]}", fontsize=7)
        ax.set_xlabel("epoch")
    axes[0, 0].legend()
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)
