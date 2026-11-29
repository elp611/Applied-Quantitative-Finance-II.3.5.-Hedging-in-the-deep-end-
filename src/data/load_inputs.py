"""
Here we load the inputs of the JIVR simulator for one data version.

Each version lives in data/raw/<version>/ and contains:
  * the parameter table (same layout as Parameters_2.csv of the original repository)
  * the historical series of S&P 500 excess returns, IV-surface betas and conditional variances h
  * the Gaussian copula correlation matrix of the innovations (order: SP500, beta_1, ..., beta_5)
"""
import numpy as np
import pandas as pd

from src.utils import DATA_DIR

BETAS = ["beta_1", "beta_2", "beta_3", "beta_4", "beta_5"]

# The file names of each data version: the original files of Francois et al. and our WRDS re-estimation
FILES = {
    "original": {"parameters": "Parameters_2.csv", "returns": "SP500_random.csv",
                 "betas": "Time_series_of_betas_random.csv", "h": "Time_series_of_h_random.csv",
                 "copula": "Copula_original.csv"},
    "wrds": {"parameters": "Parameters_wrds.csv", "returns": "SP500_wrds.csv",
             "betas": "Time_series_of_betas_wrds.csv", "h": "Time_series_of_h_wrds.csv",
             "copula": "Copula_wrds.csv"},
}


# First we define a small container, so that the simulator gets everything of one version in one object
class ModelInputs:
    """Container for everything the simulator needs from one data version."""

    def __init__(self, version, parameters, dates, betas, h, returns, copula):
        self.version = version
        self.parameters = parameters      # DataFrame 14 x 6 (rows: alpha, theta_1..5, nu, sigma, omega, ...)
        self.dates = dates                # DatetimeIndex of the historical sample
        self.betas = betas                # (T, 5)
        self.h = h                        # (T, 6) columns beta_1..beta_5, SP500
        self.returns = returns            # (T,)  excess log-returns
        self.copula = copula              # (6, 6) order SP500, beta_1..beta_5

    # we keep the parameter table also as a plain array, so that we can index it as P[i, j] like the original code
    @property
    def P(self):
        """Parameter table as a numpy array (14 x 6) - same indexing as the original code."""
        return self.parameters.values.astype(float)

    # and a short description when we print the object (version, number of days and first/last date)
    def __repr__(self):
        return (f"ModelInputs('{self.version}', {len(self.dates)} days "
                f"{self.dates[0].date()} -> {self.dates[-1].date()})")


# A small helper for the dates
def _dates(column):
    # the original files mix "05-Jan-1996" and "05/01/96" -> parse day-first
    return pd.DatetimeIndex(pd.to_datetime(column, format="mixed", dayfirst=True))


# Now onto the main function of the file: we read the files of one version and check that they agree
def load_inputs(version):
    """version: 'original', 'wrds' (1996-2025) or any 'wrds_<tag>' estimation written by
    jivr_estimation.py --out data/raw/wrds_<tag> (e.g. 'wrds_2022': estimated on 1996-2022 only)."""
    folder = DATA_DIR / "raw" / version
    # At first we find the file names of the version
    if version in FILES:
        f = FILES[version]
    elif version.startswith(("wrds_", "smi_")) and folder.exists():
        # re-estimations written by jivr_estimation.py share the 'wrds' file names (SMI: run_smi.py)
        f = FILES["wrds"]
    else:
        raise ValueError(f"unknown data_version '{version}' (no folder {folder})")

    # then we read the five files
    parameters = pd.read_csv(folder / f["parameters"], index_col=0)
    betas = pd.read_csv(folder / f["betas"])
    h = pd.read_csv(folder / f["h"])
    returns = pd.read_csv(folder / f["returns"])
    copula = pd.read_csv(folder / f["copula"], index_col=0)

    # The three series must cover exactly the same days: align them by parsed date (not by row
    # number) and fail loudly on duplicates, unsorted dates or any day missing from one series.
    series = {"betas": betas, "h": h, "returns": returns}
    for name, df in series.items():
        df.index = _dates(df.iloc[:, 0])  # the first column of every file is the date
        if not df.index.is_unique:
            raise ValueError(f"{version}/{name}: duplicate dates {df.index[df.index.duplicated()][:5].tolist()}")
        if not df.index.is_monotonic_increasing:
            raise ValueError(f"{version}/{name}: dates are not sorted")
    # we take the dates of the betas as the reference and compare the other two series with them
    dates = betas.index
    for name in ("h", "returns"):
        other = series[name].index
        if not other.equals(dates):
            # we show a few of the missing and extra days, so that it is easy to see what went wrong
            missing = dates.difference(other)[:5].tolist()
            extra = other.difference(dates)[:5].tolist()
            raise ValueError(f"{version}: '{name}' dates differ from 'betas' "
                             f"(missing e.g. {missing}, extra e.g. {extra})")
    # And finally we return everything as arrays (we drop the date column of each file)
    return ModelInputs(version=version,
                       parameters=parameters,
                       dates=dates,
                       betas=betas.iloc[:, 1:6].values.astype(float),
                       h=h.iloc[:, 1:7].values.astype(float),
                       returns=returns.iloc[:, 1].values.astype(float),
                       copula=copula.values.astype(float))
