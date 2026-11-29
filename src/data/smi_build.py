"""
We now build the SMI counterpart of wrds_download.py: namely the daily SMI excess log-returns and the IV-surface betas,
this time starting from the SMI option file data/raw/smi/smi.parquet (daily end-of-day quotes of SMI index options,
which are European style).

We make sure that the output has exactly the same layout as data/raw/wrds/spx_jivr_daily_wrds.csv, so that the JIVR
estimation, the simulator and the backtest can run on it without being changed:
    data/raw/smi_jivr/smi_jivr_daily.csv
    data/interim/smi_cache/   (per-year quotes with IVs, ATM priors, underlying and a few data checks)

For the SPX, OptionMetrics gave us everything; for the SMI some fields are missing, so we replace them as follows:
  * option quotes, strike, expiry       -> we take them from the SMI file, but we drop the vendor-interpolated rows
                                           (marked '*') and the bid = ask = 0.001 placeholders, keeping only real
                                           two-sided quotes
  * forward price per expiry            -> we use the vendor forward of the file; we checked that it agrees with the
                                           forward implied by put-call parity to a few bp (yearly medians between
                                           -0.2 and -4.3 bp), and we fill the few missing forwards (0.2% of the
                                           expiry-days from 2010-09) with the parity forward
  * zero-coupon curve (discounting)     -> we use the daily 3-month CHF rate implied by the front 3M Euroswiss / SARON
                                           future (data/raw/smi_rates/) as a flat curve.
                                           The short rates implied by put-call parity on the SMI options follow the
                                           same path year by year, but they are too noisy day by day.
  * index dividend yield q              -> we get it from the forward: q = r - log(F/S)/tau with the forward
                                           interpolated at 1 year, so that r - q is exactly the carry priced in the
                                           SMI forwards
  * ATM 1m / 1y implied vols (priors)   -> we interpolate them from the day's own quotes: first the ATM IV of each
                                           expiry (in M), then linearly in total variance to 30 and 365 days
  * standard expiries only              -> we keep the third-Friday monthly expiries (Thursday when the Friday is a
                                           holiday); the weekly series listed since 2016 are flagged and left out
                                           of the fit, as we did with the SPXW series for the SPX

The quote filters, the Black inversion, the moneyness and the sequential GLS fit with the Appendix-B priors are
exactly those of wrds_download.py (we import them from it). We note that the sample starts in 2010: before that most
rows of the file are vendor-interpolated (54-74% in 2004-2010, against 2-6% from 2012), and from January to August
2010 about 100 trading days have no real quote at all, so the default start is 2010-09-01.

Usage (from deep_hedging_replication/):
    python -m src.data.smi_build [--start 2010-09-01]
"""

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

from src.data import wrds_download as wd

# We set the paths: the SMI option file, the folder with the CHF rates of the original repository, the output
# folder of the new data version and the cache for the intermediate files
ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data" / "raw" / "smi" / "smi.parquet"
SMI_AUX = ROOT / "data" / "raw" / "smi_rates"  # CHF rate futures (3M Euroswiss / SARON)
OUT = ROOT / "data" / "raw" / "smi_jivr"
CACHE = ROOT / "data" / "interim" / "smi_cache"
# We only read the columns we need, which makes reading the 300 MB file much faster
COLUMNS = ["date", "option_expiration", "strike", "call_put", "bid", "ask", "iv",
           "stock_price_for_iv", "forward_price", "isinterpolated"]


# ----------------------------------------------------------------------------- raw inputs
# We start by loading the quotes and keeping only the real ones
def load_quotes(start):
    """Real two-sided quotes from `start` on (interpolated rows and 0.001 placeholders removed)."""
    d = pd.read_parquet(SOURCE, columns=COLUMNS)
    d["date"] = pd.to_datetime(d.date)
    d = d[d.date >= pd.Timestamp(start)]
    n_all = len(d)
    # A real quote is not interpolated by the vendor (isinterpolated is empty), has a bid above the 0.001
    # placeholder and an ask above the bid
    d = d[d.isinterpolated.isna() & (d.bid > 0.01) & (d.ask > d.bid)].copy()
    # We rename the columns to the OptionMetrics names used in wrds_download.py, so the same functions work on them
    d = d.rename(columns={"option_expiration": "exdate", "strike": "k", "call_put": "cp_flag",
                          "iv": "iv_om", "stock_price_for_iv": "spot", "forward_price": "fwd_vendor"})
    d["exdate"] = pd.to_datetime(d.exdate)
    print(f"  {n_all:,} rows from {start} -> {len(d):,} real two-sided quotes", flush=True)
    return d.drop(columns="isinterpolated")


# The risk-free rate is not in the SMI file, so we take it from the 3-month CHF interest rate futures
def short_rate(calendar):
    """Daily 3-month CHF rate (decimal) from the front 3M Euroswiss / SARON future, on the SMI calendar."""
    f = pd.read_csv(SMI_AUX / "chf_rate_futures_daily.csv", parse_dates=["date", "lasttrddate"])
    # On each day we keep the front contract: the one that has not expired yet with the closest last trading day
    f = f[f.lasttrddate > f.date].sort_values(["date", "lasttrddate"]).groupby("date").first()
    # implied_rate_pct is 100 - futures price, in %. We bring it onto the SMI trading days, carrying the last
    # available value forward on days without a futures quote
    return (f.implied_rate_pct / 100).reindex(calendar.union(f.index)).ffill().reindex(calendar)


# We need to recognize the standard monthly expiries, as we did for the SPX
def is_standard_expiry(exdate):
    """Third Friday of the month, or the Thursday before it when the Friday is a holiday."""
    e = pd.DatetimeIndex(exdate)
    # We shift the Thursdays by one day, so a Thursday expiry before a holiday Friday is checked as that Friday
    friday = e + pd.to_timedelta((e.dayofweek == 3).astype(int), unit="D")
    # The third Friday of a month always falls between the 15th and the 21st
    return (friday.dayofweek == 4) & (friday.day >= 15) & (friday.day <= 21)


# Put-call parity says that C - P = D (F - K) for European options with the same strike and expiry,
# so regressing C - P on K gives the discount factor D (minus the slope) and the forward F (intercept / D)
def parity_forwards(q):
    """Forward and discount factor of each (date, expiry) from put-call parity, C - P = D (F - K),
    weighted least squares on the call/put pairs within 15% of the spot (at least 4 pairs)."""
    q = q.assign(mid=0.5 * (q.bid + q.ask), spr=q.ask - q.bid)
    c, p = q[q.cp_flag == "C"], q[q.cp_flag == "P"]
    # We pair every call with the put of the same day, expiry and strike
    m = c.merge(p, on=["date", "exdate", "k"], suffixes=("_c", "_p"))
    # We only use strikes within 15% of the spot, where both options are liquid
    m = m[(m.k / m.spot_c).between(0.85, 1.15)]
    y = (m.mid_c - m.mid_p).values
    K = m.k.values
    # We weight each pair by 1 / (bid-ask spreads), so that the tighter (more reliable) quotes count more
    w = 1 / np.maximum(m.spr_c.values + m.spr_p.values, 0.1)
    # Instead of a slow groupby, we give each (date, expiry) a number with factorize, sort the rows by that number
    # and find where each group starts and ends with bincount and cumsum; then we can loop over the groups quickly
    codes, uniq = pd.factorize(pd.MultiIndex.from_arrays([m.date, m.exdate]))
    order = np.argsort(codes, kind="stable")
    bounds = np.r_[0, np.cumsum(np.bincount(codes))]
    rows = []
    for i in range(len(uniq)):
        ix = order[bounds[i]: bounds[i + 1]]
        if len(ix) < 4:  # we need at least 4 pairs for a meaningful regression
            continue
        # Weighted least squares: multiplying both sides by the weights and then using ordinary least squares
        X = np.column_stack([np.ones(len(ix)), K[ix]]) * w[ix, None]
        b = np.linalg.lstsq(X, y[ix] * w[ix], rcond=None)[0]
        D = -b[1]
        if D > 0.5:  # we discard the fits that give an absurd discount factor
            rows.append((uniq[i][0], uniq[i][1], D, b[0] / D, len(ix)))
    return pd.DataFrame(rows, columns=["date", "exdate", "D_parity", "fwd_parity", "n_pairs"])


# ----------------------------------------------------------------------------- underlying
# The carry r - q is priced in the forwards: F = S exp((r - q) tau), so log(F/S)/tau = r - q.
# We take it at 1 year because SMI dividends are paid mostly in spring, so short maturities give a seasonal value
def carry_1y(fw):
    """log(F/S)/tau interpolated at tau = 1 year from the standard expiries of each day."""
    fw = fw[fw.tau.between(0.25, 2.0)].sort_values(["date", "tau"])
    out = {}
    for date, g in fw.groupby("date"):
        if g.tau.min() <= 1.0 <= g.tau.max():  # only if the day's expiries are on both sides of 1 year
            out[date] = np.interp(1.0, g.tau.values, g.carry.values)
    return pd.Series(out)


# We put together the daily series of the index, exactly as wrds_download.underlying does for the SPX
def underlying(q, fw, r):
    """close, r, q and excess log-return with the conventions of wrds_download.underlying."""
    d = q.groupby("date").spot.first().rename("close").to_frame()  # one index level per day
    d["r_pct"] = r.reindex(d.index).values * 100
    d["r_days"] = 91  # the futures rate is a 3-month rate
    # Days without a 1-year carry take the closest previous (or, at the very start, next) value
    carry = carry_1y(fw).reindex(d.index).ffill().bfill()
    d["q_pct"] = d.r_pct - carry * 100  # q = r - carry
    d = d.reset_index()
    d["log_return"] = np.log(d.close / d.close.shift())
    # Same formula as for the SPX: we use the previous day's rate and dividend yield, divided by 100 and by 252
    d["Ret_m_Rf_dvdy"] = d.log_return - d.r_pct.shift() / 100 / 252 + d.q_pct.shift() / 100 / 252
    return d


# ----------------------------------------------------------------------------- quotes and IVs
# We apply the same filters as for the SPX and compute the implied volatilities
def process(q, fw, r, holidays):
    """SPX filters of wrds_download (OTM vs forward, mid >= 3/8, spread <= 175% of mid, >= 6 trading days,
    tau <= 5y), Black IVs on the mid-quote and moneyness M = log(F/K)/sqrt(tau)."""
    q = q.merge(fw[["date", "exdate", "fwd"]], on=["date", "exdate"], how="inner")  # we attach the forward
    mid = 0.5 * (q.bid + q.ask)
    # Out-of-the-money options only: calls with strikes above the forward, puts with strikes below it
    otm = ((q.cp_flag == "C") & (q.k >= q.fwd)) | ((q.cp_flag == "P") & (q.k < q.fwd))
    # Then the price filters of the paper: mid at least 3/8 and spread at most 175% of the mid
    q = q[otm & (mid >= 0.375) & (q.ask - q.bid <= 1.75 * mid)].copy()
    # We count the trading days to expiry with the Swiss holidays, and the calendar days for tau
    d0 = q.date.values.astype("datetime64[D]")
    d1 = q.exdate.values.astype("datetime64[D]")
    q["td"] = np.busday_count(d0, d1, holidays=holidays)
    q["days"] = (d1 - d0).astype(float)
    q["tau"] = q.days / 365.0
    q = q[(q.td >= 6) & (q.tau <= wd.T_MAX)].copy()
    q["r"] = r.reindex(q.date).values
    # We invert Black's formula on the mid-quote with the forward and the discount factor exp(-r tau),
    # using the bisection of wrds_download.py
    q["iv"] = wd.implied_vol(0.5 * (q.bid.values + q.ask.values), q.fwd.values, q.k.values,
                             q.tau.values, np.exp(-q.r.values * q.tau.values), (q.cp_flag == "C").values)
    q["M"] = np.log(q.fwd / q.k) / np.sqrt(q.tau)
    q = q[q.iv.notna()]  # we drop the quotes whose price cannot be matched by any volatility
    # wrds_download.fit_all keeps the rows where expiry_indicator is empty, so we leave it empty for the standard
    # monthly expiries and mark the weeklies with "w"; the symbol column is needed there as well
    q["expiry_indicator"] = np.where(is_standard_expiry(q.exdate), None, "w")
    q["symbol"] = "SMI"
    q["iv_om"] = q.iv_om.where(q.iv_om > 0)  # the vendor writes -1 when its IV failed, we turn it into NaN
    return q[["date", "exdate", "tau", "M", "iv", "iv_om", "cp_flag", "bid", "ask", "k", "fwd", "r",
              "expiry_indicator", "symbol"]]


# For the SPX the ATM 1m and 1y vols came from the OptionMetrics volatility surface; here we compute them ourselves
def atm_priors(q):
    """ATM 1m / 1y IVs of each day: ATM IV of each expiry (linear in M around M = 0), then linear in
    total variance iv^2 * tau to 30 and 365 days (NaN when the day's expiries do not bracket the target)."""
    rows = []
    for date, g in q.groupby("date"):
        tau_atm, w_atm = [], []
        for _, e in g.groupby("exdate"):
            e = e.sort_values("M")
            if e.M.min() < 0 < e.M.max():  # we need strikes on both sides of the money
                iv0 = np.interp(0.0, e.M.values, e.iv.values)
                tau_atm.append(e.tau.iloc[0])
                w_atm.append(iv0 ** 2 * e.tau.iloc[0])  # total variance of that expiry
        out = {"date": date, "atm_1m": np.nan, "atm_1y": np.nan}
        if len(tau_atm) >= 2:
            o = np.argsort(tau_atm)
            t, w = np.array(tau_atm)[o], np.array(w_atm)[o]
            # We interpolate the total variance (not the vol) between expiries, which is the usual convention,
            # and then convert back to a volatility
            for name, target in (("atm_1m", 30 / 365), ("atm_1y", 1.0)):
                if t[0] <= target <= t[-1]:
                    out[name] = np.sqrt(np.interp(target, t, w) / target)
        rows.append(out)
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------- main
# This is the wrapper that goes through all the steps and saves the daily file
def main(start):
    OUT.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    print("1) SMI quotes", flush=True)
    q = load_quotes(start)
    calendar = pd.DatetimeIndex(sorted(q.date.unique()))  # the SMI trading days are the days with quotes
    r = short_rate(calendar)

    # We build one table of forwards, with one row per (date, expiry)
    print("2) forwards: vendor, filled with put-call parity", flush=True)
    par = parity_forwards(q)
    fw = q.groupby(["date", "exdate"]).agg(spot=("spot", "first"), fwd_vendor=("fwd_vendor", "first")).reset_index()
    fw = fw.merge(par, on=["date", "exdate"], how="left")
    fw["fwd"] = fw.fwd_vendor.fillna(fw.fwd_parity)  # the vendor forward, or the parity forward when it is missing
    fw = fw[fw.fwd.notna() & (fw.fwd / fw.spot).between(0.7, 1.3)]  # we drop the absurd forwards
    fw["tau"] = (fw.exdate - fw.date).dt.days / 365
    fw["carry"] = np.log(fw.fwd / fw.spot) / fw.tau
    fw_std = fw[is_standard_expiry(fw.exdate)]

    print("3) underlying, rate, dividend yield, excess returns", flush=True)
    und = underlying(q, fw_std, r)
    und.to_csv(CACHE / "underlying.csv", index=False)

    # The holidays are the weekdays without SMI quotes; np.busday_count needs them to count the trading days
    print("4) IVs and ATM priors per year", flush=True)
    weekdays = pd.bdate_range(calendar.min(), calendar.max())
    holidays = np.array(weekdays.difference(calendar), dtype="datetime64[D]")
    years = range(calendar.min().year, calendar.max().year + 1)
    checks = []
    # We save one file of quotes and one of ATM priors per year, with the same names as the SPX cache,
    # because wrds_download.fit_all reads them year by year
    for y in years:
        qy = process(q[q.date.dt.year == y], fw[fw.date.dt.year == y], r, holidays)
        qy.to_parquet(CACHE / f"quotes_{y}.parquet", index=False)
        atm_priors(qy[qy.expiry_indicator.isna()]).to_csv(CACHE / f"atm_{y}.csv", index=False)
        # We also collect a few checks per year: our IVs against the vendor IVs, the futures rate against the
        # parity rate (expiries of 20-120 days), the dividend yield and the vendor against the parity forward
        py = par[par.date.dt.year == y]
        tau = (py.exdate - py.date).dt.days / 365
        short = py[(tau * 365).between(20, 120)]
        checks.append({
            "year": y, "quotes_used": int(qy.expiry_indicator.isna().sum()), "days": qy.date.nunique(),
            "median |IV - vendor IV| (vol pts)": float(np.nanmedian(np.abs(qy.iv - qy.iv_om)) * 100),
            "median r futures %": float(r[r.index.year == y].median() * 100),
            "median r parity %": float(np.median(-np.log(short.D_parity) / ((short.exdate - short.date).dt.days / 365)) * 100),
            "median q %": float(und[und.date.dt.year == y].q_pct.median()),
            "median vendor vs parity forward (bp)": float(np.nanmedian(
                (fw[fw.date.dt.year == y].fwd_vendor / fw[fw.date.dt.year == y].fwd_parity - 1) * 1e4)),
        })
        print(f"  {y}: {checks[-1]['quotes_used']:>8,} standard-expiry quotes with IV over {checks[-1]['days']} days", flush=True)
    pd.DataFrame(checks).to_csv(CACHE / "build_checks.csv", index=False)

    # Finally we use the daily surface fit of wrds_download.py: we only point its cache folder to the SMI one
    print("5) daily IV-surface fit (wrds_download.fit_all, Appendix-B priors)", flush=True)
    wd.CACHE = CACHE
    betas = wd.fit_all(years, standard_only=True)
    # We merge the index series with the betas and keep the columns in the same order as the SPX file
    out = und.merge(betas, on="date", how="inner")
    out = out[["date", "close", "r_pct", "r_days", "q_pct", "log_return", "Ret_m_Rf_dvdy"] + wd.BETAS
              + ["n_options", "fit_rmse"] + [f"{c}_ols" for c in wd.BETAS] + ["atm_1m_prior", "atm_1y_prior"]]
    path = OUT / "smi_jivr_daily.csv"
    out.to_csv(path, index=False, date_format="%Y-%m-%d")
    print(pd.DataFrame(checks).round(3).to_string(index=False))
    print(f"\n{len(out):,} days {out.date.min().date()} -> {out.date.max().date()}, "
          f"{int(out.n_options.sum()):,} quotes, mean fit RMSE {out.fit_rmse.mean() * 100:.2f} vol pts\nSaved {path}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", default="2010-09-01")
    main(ap.parse_args().start)
