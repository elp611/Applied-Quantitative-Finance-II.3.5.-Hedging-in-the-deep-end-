"""
We need to rebuild the JIVR input data (S&P 500 excess returns + daily IV-surface factor betas)
from WRDS / OptionMetrics IvyDB US and extend it to the latest date available.

What we need is the data and IV surface (look at Francois et al. 2023, "Joint dynamics...", Sections 2-3):
  * Thus we are looking at SPX options (secid 108105): bid, ask, strike, maturity, OptionMetrics forward price;
    standard monthly expiries only (no weekly / end-of-month / SPXW series): this reproduces the
    3,814,217 quotes of the paper's Table 1 over 1996-2020 to about 0.1% (as we obtain 3,818,361)
  * The filters applied are: OTM only (vs forward), >= 6 trading days to maturity, mid >= 3/8, bid > 0,
    bid-ask spread <= 175% of mid, tau <= T_max = 5y; in addition we drop the whole day 2006-10-09
  * The IVs are obtained by inverting Black's formula on the mid-quote, with the forward price and
    the OptionMetrics zero-coupon curve (interpolated at each maturity) for discounting
  * We specify the moneyness M = log(F/K)/sqrt(tau), where tau = calendar days / 365

The daily fit comes from (Francois et al. 2022, "Venturing into uncharted territory", Appendix B):
  * We use a 5-factor model (T_conv = 0.25, T_max = 5), generalized least squares with the subsequent priors
        beta_1 ~ ATM_1y,t
        beta_2 ~ (ATM_1m,t - ATM_1y,t) / exp(-sqrt(4/12))
             (we noticed that the paper prints ATM_1y - ATM_1m; that sign contradicts the model, where the
              1-month ATM IV equals beta_1 + beta_2 * exp(-sqrt(4/12)), and we verified
              empirically that it is a typo: the published beta_2 series has correlation +0.98 with
              ATM_1m - ATM_1y, whereas the printed sign would imply a negative relation)
        beta_3 ~ beta_3,t-1,  beta_5 ~ beta_5,t-1,  no prior on beta_4
    prior variances are Lambda = diag(0.38, 5.60, 0.73, 1.00) x 1e-4,
    Sigma = sigma^2 I with sigma^2 the OLS residual variance of the day.
  * ATM_1m / ATM_1y: OptionMetrics volatility surface (vsurfd), 30 / 365 days, |delta| = 50

We calculate the excess log-return R_{t+1} = log(S_{t+1}/S_t) - r_t/252 + q_t/252, where
r = shortest point of the OptionMetrics zero curve, q = OptionMetrics index dividend yield.

The outputs are: data/raw/wrds/spx_jivr_daily_wrds.csv
         data/interim/spx_cache/  (per-year option quotes with IVs, ATM priors, underlying)

"""

import argparse
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import psycopg2
from scipy.special import ndtr

warnings.filterwarnings("ignore", message=".*pandas only supports SQLAlchemy.*")
# We use the OptionMetrics IvyDB US database on WRDS (https://wrds-www.wharton.upenn.edu/pages/get-data/ivydb-us/)
# Access requires a WRDS account through a subscribing institution; the download part will not work without one
# (--fit-only re fits the surface from the cached quotes without connecting).
# The authors do not publish code for this step: we implement it from the descriptions in Francois et al. 2023
# (data and filters, Sections 2-3) and Francois et al. 2022 (daily surface fit, Appendix B).
# AI helped with parts of the code, but the logic and the formulas are from the papers.

# We apply the .parents[2] which was suggested by Claude and makes things more concise.
ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "data" / "raw" / "wrds"
CACHE = ROOT / "data" / "interim" / "spx_cache"
SECID = 108105
T_CONV, T_MAX = 0.25, 5.0
BAD_DAYS = {
    pd.Timestamp("2006-10-09")
}  # This is just the day to drop as specified in the introduction, crazy erratic day hahaahahah
PRIOR_VAR = (
    np.array([0.38, 5.60, 0.73, 1.00]) * 1e-4
)  # for each beta_1, beta_2, beta_3, beta_5 we found this in Francois et al. 2022, Appendix B; no prior on beta_4
R_MAT = np.zeros((4, 5))
R_MAT[0, 0] = R_MAT[1, 1] = R_MAT[2, 2] = R_MAT[3, 4] = 1.0
C_1M = np.exp(
    -np.sqrt((1 / 12) / T_CONV)
)  # This ends up amounting to just exp(-sqrt(4/12)) as said in the beginning
BETAS = ["beta_1", "beta_2", "beta_3", "beta_4", "beta_5"]


# This serves as wrds connection function, which is used in the download() function to connect to the WRDS database and retrieve data.
# One could just get the data by hand but we used the help of AI to write the code to connect to the WRDS database and retrieve the data. The function takes a user parameter, which is the username for the WRDS account, and returns a connection object that can be used to execute SQL queries on the WRDS database.
def connect(user):
    return psycopg2.connect(
        host="wrds-pgdata.wharton.upenn.edu",
        port=9737,
        dbname="wrds",
        user=user,
        sslmode="require",
        connect_timeout=180,
    )


# We get the moneyness factors for the IV surface fit. The function takes two parameters: M, which is the moneyness of the option, and tau, which is the time to maturity of the option in years. The function returns a 2D array of shape (len(tau), 5) containing the factors for each option.
def factors(M, tau):
    Mn = np.minimum(M, 0.0)
    return np.column_stack(
        [  # ones_like(tau) is used to create an array of ones with the same shape as tau. The amount of Python one can Learn with AI is insane.
            np.ones_like(tau),
            np.exp(-np.sqrt(tau / T_CONV)),
            np.where(M >= 0, M, np.tanh(Mn)),  # (e^{2M}-1)/(e^{2M}+1) = tanh(M)
            (1 - np.exp(-(M**2))) * np.log(tau / T_MAX),
            np.where(M < 0, (1 - np.exp((3 * Mn) ** 3)) * np.log(tau / T_MAX), 0.0),
        ]
    )


# We get Black and Scholes prices from which we can get the implied volatility by virtue of invertion.
def black_price(F, K, T, D, sig, is_call):
    s = sig * np.sqrt(T)
    d1 = (np.log(F / K) + 0.5 * s * s) / s
    d2 = d1 - s
    call = D * (F * ndtr(d1) - K * ndtr(d2))
    put = D * (K * ndtr(-d2) - F * ndtr(-d1))
    # We use the np.where function to select the appropriate price based on whether the option is a call or a put. If is_call is True, the call price is returned; otherwise, the put price is returned.
    # Again a good suggestion by AI, I was doing IF statements even in the previous function...
    return np.where(is_call, call, put)


def implied_vol(price, F, K, T, D, is_call, lo=1e-3, hi=5.0, n_iter=60):
    """This is just a vectorised bisection on Black's formula which gives NaN when the price is outside the attainable range."""
    # We use np.full_like to create arrays of the same shape as price, filled with the values of lo and hi. Very convenient, I wanted to use np.repeat...
    lo = np.full_like(price, lo)
    hi = np.full_like(price, hi)
    p_lo = black_price(F, K, T, D, lo, is_call)
    p_hi = black_price(F, K, T, D, hi, is_call)
    ok = (price > p_lo) & (price < p_hi)
    for _ in range(n_iter):
        mid = 0.5 * (lo + hi)
        above = black_price(F, K, T, D, mid, is_call) > price
        hi = np.where(above, mid, hi)
        lo = np.where(above, lo, mid)
    return np.where(ok, 0.5 * (lo + hi), np.nan)


# We now use sql on pandas to get the all the necessary data from the WRDS database.
# I did a MYSQL course in my Bachelor's I really liked it. For the names AI helped a lot!
# On the site it is a bit confusing.
def options_year(conn, y):
    sql = f"""
        select o.date, o.exdate, o.cp_flag, o.strike_price/1000.0 as k,
               o.best_bid as bid, o.best_offer as ask, o.impl_volatility as iv_om,
               o.expiry_indicator, o.symbol,
               f.forwardprice as fwd
        from optionm.opprcd{y} o
        join optionm.fwdprd{y} f
          on f.secid = o.secid and f.date = o.date and f.expiration = o.exdate
         and f.amsettlement = o.am_settlement
        where o.secid = %s
          and o.best_bid > 0
          and (o.best_bid + o.best_offer) / 2 >= 0.375
          and (o.best_offer - o.best_bid) <= 0.875 * (o.best_bid + o.best_offer)
          and o.exdate - o.date between 6 and 1830
          and ((o.cp_flag = 'C' and o.strike_price/1000.0 >= f.forwardprice)
            or (o.cp_flag = 'P' and o.strike_price/1000.0 <  f.forwardprice))
    """
    return pd.read_sql_query(sql, conn, params=(SECID,))


def zero_curve_year(conn, y):
    return pd.read_sql_query(
        "select date, days, rate from optionm.zerocd "
        "where date between %s and %s order by date, days",
        conn,  # We just span all the days of the year
        params=(f"{y - 1}-12-01", f"{y}-12-31"),
    )


def atm_priors_year(conn, y):
    v = pd.read_sql_query(
        f"""select date, days, avg(impl_volatility) as iv from optionm.vsurfd{y}
                              where secid=%s and days in (30, 365) and abs(delta) = 50
                              group by date, days""",
        conn,  # I like sequel because it is very similar to normal human logical language
        params=(SECID,),
    )  # I had forgotten about .pivot(), it reshapes dataframes, very handy.
    v = v.pivot(index="date", columns="days", values="iv").rename(
        columns={30: "atm_1m", 365: "atm_1y"}
    )
    return v.reset_index()


def process_quotes(opt, zc, holidays):
    """Trading-day filter, discounting, Black IVs and moneyness."""
    # We apply the trading-day filter, which is a bit more complicated than just using the calendar days. We use np.busday_count to count the
    # number of business days between the option date and the expiration date, excluding holidays. We also calculate the calendar days and the time to maturity in years. For that we need a lot of conversions
    opt["date"] = pd.to_datetime(opt.date)
    opt["exdate"] = pd.to_datetime(opt.exdate)
    d0 = opt.date.values.astype("datetime64[D]")
    d1 = opt.exdate.values.astype("datetime64[D]")
    td = np.busday_count(d0, d1, holidays=holidays)
    cal = (d1 - d0).astype(float)
    opt = opt.assign(td=td, days=cal, tau=cal / 365.0)
    opt = opt[(opt.td >= 6) & (opt.tau <= T_MAX)].copy()

    # This is the continuously compounded zero rate at each option's maturity
    # We note that days without a published curve use the most recent previous curve

    # The following code is a bit tricky, we first convert the date column of the zero curve dataframe to datetime,
    # then we group the zero curve dataframe by date and create a dictionary of curves.
    # After that, we create an array of curve dates and initialize an array of NaNs for the rates.
    # We then loop over each date in the option dataframe and find the most recent curve date that is less than or equal to the option date.
    # We then interpolate the zero rate for each option's maturity using the corresponding curve and assign it to the rates array.
    # Finally, we fill any remaining NaNs in the rates array with the mean rate for that date and drop any options with NaN rates.
    # It goes without saying that this was a bit tricky to figure out, but AI helped me a lot with the logic and the code.
    zc = zc.assign(date=pd.to_datetime(zc.date))
    curves = {d: g for d, g in zc.groupby("date")}

    curve_dates = np.array(sorted(curves), dtype="datetime64[ns]")
    r = np.full(len(opt), np.nan)

    for date, idx in opt.groupby("date").indices.items():
        pos = np.searchsorted(curve_dates, np.datetime64(date), side="right") - 1
        if pos < 0:
            pos = 0
        z = curves[pd.Timestamp(curve_dates[pos])]
        r[idx] = np.interp(opt.days.values[idx], z.days.values, z.rate.values) / 100
    opt["r"] = r
    opt["r"] = opt.groupby("date").r.transform(lambda s: s.fillna(s.mean()))
    opt = opt[opt.r.notna()]

    # Here we calculate the implied volatility using the mid price of the option, the forward price, the strike price, the time to maturity, and the discount factor. We also calculate the moneyness of the option using the formula M = log(F/K)/sqrt(tau).

    mid = 0.5 * (opt.bid.values + opt.ask.values)
    opt["iv"] = implied_vol(
        mid,
        opt.fwd.values,
        opt.k.values,
        opt.tau.values,
        np.exp(-opt.r.values * opt.tau.values),
        (opt.cp_flag == "C").values,
    )
    opt["M"] = np.log(opt.fwd / opt.k) / np.sqrt(opt.tau)
    opt = opt[opt.iv.notna()]
    # As a result we get all the necessary columns for the IV surface fit and the daily excess return calculation. We return a dataframe with the relevant columns.
    return opt[
        [
            "date",
            "exdate",
            "tau",
            "M",
            "iv",
            "iv_om",
            "cp_flag",
            "bid",
            "ask",
            "k",
            "fwd",
            "r",
            "expiry_indicator",
            "symbol",
        ]
    ]


# To fetch the underlying data, we need to get the closing price of the SPX index, the dividend yield, and the risk-free rate.
# We use SQL queries to get this data from the WRDS database. We then merge the dataframes on the date column and calculate the log return and excess return.
# We also forward fill any missing values for the dividend yield and risk free rate. Finally, we return a dataframe with the relevant columns.


def underlying(conn, years):
    px = pd.concat(
        [
            pd.read_sql_query(
                f"select date, close from optionm.secprd{y} where secid=%s",
                conn,
                params=(SECID,),
            )
            for y in years
        ]
    )
    dv = pd.read_sql_query(
        "select date, rate as q_pct from optionm.idxdvd where secid=%s",
        conn,
        params=(SECID,),
    )
    rf = pd.read_sql_query(
        """select distinct on (date) date, rate as r_pct, days as r_days
                              from optionm.zerocd order by date, days""",
        conn,
    )
    # We merge everything, it is like a left join in SQL, and we sort by date and drop duplicates.
    d = px.merge(dv, on="date", how="left").merge(rf, on="date", how="left")
    d["date"] = pd.to_datetime(d.date)
    d = d.sort_values("date").drop_duplicates("date").reset_index(drop=True)
    d[["q_pct", "r_pct"]] = d[["q_pct", "r_pct"]].ffill()
    d["log_return"] = np.log(d.close / d.close.shift())
    # .shift is used to get the previous day's value of the risk-free rate and dividend yield.
    # The divisions are for percentages and annualization.
    d["Ret_m_Rf_dvdy"] = (
        d.log_return - d.r_pct.shift() / 100 / 252 + d.q_pct.shift() / 100 / 252
    )
    return d


# This function was done with a lot of help by AI
def download(user, years):
    CACHE.mkdir(parents=True, exist_ok=True)
    conn = connect(user)
    und_path = CACHE / "underlying.csv"
    print("underlying, rates, dividend yield", flush=True)
    und = underlying(conn, years)
    und.to_csv(und_path, index=False)
    weekdays = pd.bdate_range(
        und.date.min(), und.date.max() + pd.Timedelta(days=5 * 366)
    )
    in_sample = weekdays[weekdays <= und.date.max()]
    holidays = np.array(in_sample.difference(und.date), dtype="datetime64[D]")

    for y in years:
        f = CACHE / f"quotes_{y}.parquet"
        if f.exists():
            print(f"  {y}: cached", flush=True)
            continue
        opt = options_year(conn, y)
        n_raw = len(opt)
        q = process_quotes(opt, zero_curve_year(conn, y), holidays)
        atm = atm_priors_year(conn, y)
        atm.to_csv(CACHE / f"atm_{y}.csv", index=False)
        q.to_parquet(f, index=False)
        print(
            f"  {y}: {n_raw:>10,} quotes downloaded -> {len(q):>10,} with IV over "
            f"{q.date.nunique()} days",
            flush=True,
        )
    conn.close()


# ----------------------------------------------------------------------------- daily fit
def fit_all(years, standard_only=True):
    """Sequential GLS fit with the Appendix-B priors (beta_3/beta_5 priors = previous day).
    standard_only: keep standard monthly SPX options (no weekly / end-of-month / SPXW series),
    which reproduces the 3,814,217 quotes of the paper (Table 1) over 1996-2020 to about 0.1%.
    """
    # Here we just go through the steps of generalized least squares with the priors specified in the paper.
    # We first calculate the inverse of the prior variance matrix, which is used to regularize the fit.
    # We then loop over each year and read in the option quotes and ATM priors.
    # For each date, we group the quotes by date and fit the 5-factor model using generalized least squares with the priors.
    # We store the fitted coefficients, number of options, RMSE, OLS coefficients, and ATM priors in a list of rows.
    # Finally, we return a dataframe with the relevant columns.

    lam_inv = R_MAT.T @ np.diag(1 / PRIOR_VAR) @ R_MAT
    rows, prev = [], None
    for y in years:
        q = pd.read_parquet(CACHE / f"quotes_{y}.parquet")
        if standard_only:
            q = q[q.expiry_indicator.isna() & ~q.symbol.str.startswith("SPXW")]
        atm = pd.read_csv(CACHE / f"atm_{y}.csv", parse_dates=["date"]).set_index(
            "date"
        )
        for date, g in q.groupby("date"):
            if date in BAD_DAYS or len(g) < 10:
                continue
            X = factors(g.M.values, g.tau.values)
            Y = g.iv.values
            b_ols, *_ = np.linalg.lstsq(X, Y, rcond=None)
            s2 = np.sum((X @ b_ols - Y) ** 2) / (len(Y) - 5)
            if date in atm.index and atm.loc[date, ["atm_1m", "atm_1y"]].notna().all():
                a1m, a1y = atm.loc[date, "atm_1m"], atm.loc[date, "atm_1y"]
            else:  # here we fall back on the OLS surface
                a1y = b_ols[0]
                a1m = b_ols[0] + b_ols[1] * C_1M
            p3, p5 = (b_ols[2], b_ols[4]) if prev is None else (prev[2], prev[4])
            mu = np.array([a1y, (a1m - a1y) / C_1M, p3, p5])
            A = X.T @ X / s2 + lam_inv
            b = np.linalg.solve(A, X.T @ Y / s2 + R_MAT.T @ (mu / PRIOR_VAR))
            prev = b
            rmse = np.sqrt(np.mean((X @ b - Y) ** 2))
            rows.append([date, *b, len(g), rmse, *b_ols, a1m, a1y])
        print(f"  fitted {y}", flush=True)
    cols = (
        ["date"]
        + BETAS
        + ["n_options", "fit_rmse"]
        + [f"{c}_ols" for c in BETAS]
        + ["atm_1m_prior", "atm_1y_prior"]
    )
    return pd.DataFrame(rows, columns=cols)


# This is the wrapper function that is called when the script is run. It takes the user, start year, end year, fit_only flag, and all_expiries flag as parameters. It creates the output directory if it does not exist, downloads the data from WRDS if fit_only is False, reads the underlying data from the cache, fits the IV surface using the fit_all function, merges the underlying data with the fitted betas, and saves the resulting dataframe to a CSV file.
def main(user, start, end, fit_only, all_expiries):
    years = range(start, end + 1)
    OUT.mkdir(parents=True, exist_ok=True)
    if not fit_only:
        download(user, years)
    und = pd.read_csv(CACHE / "underlying.csv", parse_dates=["date"])
    betas = fit_all(years, standard_only=not all_expiries)
    out = und.merge(betas, on="date", how="inner")
    out = out[
        ["date", "close", "r_pct", "r_days", "q_pct", "log_return", "Ret_m_Rf_dvdy"]
        + BETAS
        + ["n_options", "fit_rmse"]
        + [f"{c}_ols" for c in BETAS]
        + ["atm_1m_prior", "atm_1y_prior"]
    ]
    path = OUT / "spx_jivr_daily_wrds.csv"
    out.to_csv(path, index=False, date_format="%Y-%m-%d")
    print(
        f"\n{len(out):,} days {out.date.min().date()} -> {out.date.max().date()}, "
        f"{int(out.n_options.sum()):,} quotes\nSaved {path}"
    )


# This is the main function that is called when the script is run. It parses the command line arguments, sets the cache directory, and calls the main function with the appropriate parameters. The main function downloads the data from WRDS, fits the IV surface, and saves the resulting dataframe to a CSV file.
if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default=None, help="WRDS username (default: PGUSER or the pgpass file)")
    ap.add_argument("--start", type=int, default=1996)
    ap.add_argument("--end", type=int, default=2025)
    ap.add_argument("--fit-only", action="store_true")
    ap.add_argument(
        "--cache",
        type=Path,
        default=CACHE,
        help="folder with the per-year quote cache (can point to an existing cache)",
    )
    ap.add_argument(
        "--all-expiries",
        action="store_true",
        help="also use weekly / end-of-month / SPXW options (not done in the paper)",
    )
    a = ap.parse_args()
    CACHE = a.cache
    main(a.user, a.start, a.end, a.fit_only, a.all_expiries)
