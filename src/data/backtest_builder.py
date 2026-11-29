"""
We build on the historical backtest data, comprising short ATM SPX straddles traded from 2023 onward, hedged with the
index (and eventually an 84-day ATM call), using observed index closes and option mid-quotes.

The contract selection is decided with the information available on the inception day d:
  * For the straddle: PM-settled SPXW expiry, the first one at least 63 trading days after d (and at most
    90), where the strike equals the listed strike closest to the forward with call and put quotes (bid > 0).
    By setting strikes="range" (as in Francois et al. 2025, strikes within +-10% of the index), we get one
    straddle per target m * index (m in MONEYNESS_GRID), among the strikes within 10% of the index.
    We note that the m = 1 straddle is exactly the ATM straddle of the default selection (which we said to be closest to the forward)
  * For the hedge call: we look for SPXW expiry closest to 84 trading days (between 78 and 95), same strike if listed,
    otherwise the closest listed strike.
  * For the hedging horizon: we set 63 trading days. Naturally, at the horizon the straddle is settled at its payoff if it
    expires that day, otherwise closed at its mid quote. In training the straddle always expires at
    the horizon, so we notice that most backtest straddles differ from the training liability: they still have
    time value (and Greeks) when they are closed.

Moreover, all amounts are rescaled so that the index equals 100 at inception (following the same standard as the simulator).
Incidentally, the state features given to the subsequent strategies are built exactly as in dataset_builder.py:
observed daily surface betas, conditional variances h filtered causally with the parameters of the
model the strategy was trained on, the value of the straddle (observed mid-quotes) and its delta /
gamma (Black-Scholes at the fitted surface IV, observed rates and dividend yield).

"""

import warnings

import numpy as np
import pandas as pd

from src.data.dataset_builder import delta_gamma_positions
from src.data.load_inputs import BETAS, load_inputs
from src.features.jivr_estimation import COLS, ROWS, Marginal, start_values
from src.features.market_simulator import black_scholes, iv_surface
from src.utils import DATA_DIR

warnings.filterwarnings("ignore", message=".*pandas only supports SQLAlchemy.*")

CACHE = DATA_DIR / "interim" / "backtest"
CACHE_RANGE = (
    DATA_DIR / "interim" / "backtest_range"
)  # we look for straddles at strikes within +-10%
SECID = 108105
HORIZON = 63
MONEYNESS_GRID = [0.90, 0.95, 1.00, 1.05, 1.10]


# First and foremost we connect to wrds to start the downloads of the newer data
def _connect(user):
    import psycopg2

    return psycopg2.connect(
        host="wrds-pgdata.wharton.upenn.edu",
        port=9737,
        dbname="wrds",
        user=user,
        sslmode="require",
        connect_timeout=180,
    )


# We then jump onto doenloading the listings of quotes which follow the characteristics briefly described below
# Again using my beloved sql and fetching data with select,where,and queries
def download_listings(conn, years, start, band=0.03):
    """We look for SPXW quotes with 80-140 calendar days to expiry and strikes within `band` of the index
    (candidate contracts)."""
    out = []
    for y in years:
        sql = f"""
            select o.date, o.exdate, o.cp_flag, o.strike_price/1000.0 as k, o.best_bid as bid,
                   o.best_offer as ask, s.close as spot
            from optionm.opprcd{y} o join optionm.secprd{y} s on s.secid = o.secid and s.date = o.date
            where o.secid = %s and o.symbol like 'SPXW %%' and o.am_settlement = 0
              and o.date >= %s and o.exdate - o.date between 80 and 140
              and abs(o.strike_price/1000.0 - s.close) <= {band} * s.close
        """
        out.append(pd.read_sql_query(sql, conn, params=(SECID, start)))
        print(f"    listings {y}: {len(out[-1]):,} quotes", flush=True)
    d = pd.concat(out, ignore_index=True)
    for c in ("date", "exdate"):
        d[c] = pd.to_datetime(d[c])
    return d


# This download was done with the aid of AI and selects the quotes histories
def download_histories(conn, years, start, contracts):
    """Daily quotes of the selected (expiry, strike) pairs, calls and puts."""
    pairs = contracts[["exdate", "k"]].drop_duplicates()
    values = ",".join(
        f"(date '{e.date()}', {int(round(k * 1000))})"
        for e, k in pairs.itertuples(
            index=False
        )  # we iterate on the rows thanks to itertuple  so that we can extract the colums
    )
    out = []
    for y in years:  # Again now we select the specific things indexed on the values
        sql = f"""
            select o.date, o.exdate, o.cp_flag, o.strike_price/1000.0 as k, o.best_bid as bid, o.best_offer as ask
            from optionm.opprcd{y} o
            join (values {values}) v(exdate, strike) on v.exdate = o.exdate and v.strike = o.strike_price
            where o.secid = %s and o.symbol like 'SPXW %%' and o.am_settlement = 0 and o.date >= %s
        """
        out.append(pd.read_sql_query(sql, conn, params=(SECID, start)))
        print(f"    histories {y}: {len(out[-1]):,} quotes", flush=True)
    d = pd.concat(out, ignore_index=True)
    for c in ("date", "exdate"):
        d[c] = pd.to_datetime(d[c])
    return d


# We now go onto the specifics for the selection criterion
# First we build the next function, which  counts the trading days in a time interval
def trading_days_between(calendar, d0, d1):
    # namely, calendar = sorted observed trading dates. We underline that business days
    # are used beyond the end of the calendar.
    i0 = np.searchsorted(calendar, d0)
    if (
        d1 <= calendar[-1]
    ):  # if we have a reasonable distance which is not the end, we apply standard subtraction
        return int(np.searchsorted(calendar, d1) - i0)
    return int(
        len(calendar)
        - 1
        - i0
        + np.busday_count(calendar[-1].astype("datetime64[D]"), np.datetime64(d1, "D"))
    )  # else we use the full length of the calendar and .busday_count


# Afterwards we scrutinize the contracts and decide which to select
def select_contracts(
    listings,
    daily,
    start,
    grid=None,
    straddle_max_td=90,
    call_td=(78, 95),
    call_target_td=84,
    call_after_straddle=False,
):
    # The maturity windows (in trading days) default to the SPX rules; the SMI backtest (src/data/smi_backtest.py)
    # widens them because SMI options only list the 3 nearest monthly expiries and then quarterly ones.
    cal = daily.date.values.astype("datetime64[ns]")
    rates = daily.set_index("date")
    lst = listings.assign(
        mid=0.5 * (listings.bid + listings.ask)
    )  # we fetch the rates, cal and mid quotes for the listing
    # then we define which to skip in a dictionary and inizitalize an empty list
    rows, skipped = [], {
        "no 63-90 day expiry": 0,
        "no straddle strike": 0,
        "no 78-95 day call": 0,
    }
    last_inception = (
        len(cal) - 1 - HORIZON
    )  # Here we apply the selection criterions one by one
    for i0 in np.flatnonzero(cal >= np.datetime64(start)):
        if i0 > last_inception:
            break
        d = pd.Timestamp(cal[i0])
        g = lst[lst.date == d]
        if g.empty:
            skipped["no 63-90 day expiry"] += 1
            continue
        exps = pd.Series(sorted(g.exdate.unique()))
        td = exps.map(lambda e: trading_days_between(cal, cal[i0], np.datetime64(e)))
        ok = exps[(td >= HORIZON) & (td <= straddle_max_td)]
        if ok.empty:
            skipped[
                "no 63-90 day expiry"
            ] += 1  # We see that if they dont pass the expiry check we skip them
            continue
        e1 = ok.iloc[0]
        S0 = rates.loc[d, "close"]
        r, q = rates.loc[d, "r_pct"] / 100, rates.loc[d, "q_pct"] / 100
        tau = (
            e1 - d
        ).days / 365  # We get the closing price, the r and dividend to get the forward
        F = S0 * np.exp((r - q) * tau)
        g1 = g[(g.exdate == e1) & (g.bid > 0)]
        both = g1.groupby(
            "k"
        ).cp_flag.nunique()  # This command was done with AI, I honestly did not know it existed
        strikes = both[both == 2].index.values
        if len(strikes) == 0:
            skipped["no straddle strike"] += 1
            continue
        td2 = td[(td >= call_td[0]) & (td <= call_td[1])]
        if (
            call_after_straddle
        ):  # the hedge call must not be the straddle's own call leg
            td2 = td2[exps[td2.index] > e1]
        e2 = (
            pd.NaT
            if td2.empty
            else exps[td2.index[np.argmin(np.abs(td2.values - call_target_td))]]
        )
        if td2.empty:
            skipped[
                "no 78-95 day call"
            ] += 1  # Same as above but for the hedging call instead of the straddle
        calls = (
            g[(g.exdate == e2) & (g.cp_flag == "C") & (g.bid > 0)].k.values
            if not td2.empty
            else np.array([])
        )
        chosen = set()
        in_range = strikes[np.abs(strikes / S0 - 1) <= 0.10]
        for m in grid or [1.0]:
            if m == 1.0:  # where the ATM is closest to the forward (default selection)
                K = strikes[np.argmin(np.abs(strikes - F))]
            else:  # in the range which is : closest to m x index among strikes within +-10%
                K = in_range[
                    np.argmin(np.abs(in_range - m * S0))
                ]  # if there is a strike in the range we add it and save it
            if K in chosen or abs(K / S0 - 1) > 0.10:
                continue
            chosen.add(K)
            K2 = (
                K
                if K in calls
                else (calls[np.argmin(np.abs(calls - K))] if len(calls) else np.nan)
            )
            rows.append(
                {
                    "inception": d,
                    "i0": i0,
                    "S0": S0,
                    "exdate": e1,
                    "k": K,
                    "target_moneyness": m,
                    "maturity_td": int(td[exps == e1].iloc[0]),
                    "call_exdate": e2,
                    "call_k": K2,
                }
            )  # We save everything into a dataframe and we report the skipped
    return pd.DataFrame(rows), skipped


# Now we go onto the model states
def filtered_states(version, daily):
    """What we want are conditional variances h_t of a JIVR parameter set to be filtered causally over the observed series.
    This returns a DataFrame indexed by date with columns h_beta_1..h_beta_5, h_R."""
    inp = load_inputs(version)
    P = pd.DataFrame(inp.P, index=ROWS, columns=COLS)
    d = daily.dropna(subset=BETAS + ["Ret_m_Rf_dvdy"]).reset_index(drop=True)
    B, Y = d[BETAS].values, d.Ret_m_Rf_dvdy.values
    H = []  # We fetch the betas and the underlying returns and initiate a list to empty
    for i, name in enumerate(BETAS + ["SP500"]):
        if name == "SP500":
            m = Marginal(
                "SP500", B, Y=Y
            )  # We use enumerate to associate a number and a name so that we can order
        else:  # We split cases and fetch betas variances and return variances using the Marginal class
            m = Marginal(
                name,
                B,
                i=i,
                free_theta=[j for j in range(5) if j == i or P.iloc[1 + j, i] != 0],
            )
        x = np.asarray(start_values(m, P), float)
        H.append(m.filt(x)[1][: len(B)])  # we append the result to the empty list
    return pd.DataFrame(
        np.column_stack(H),
        index=d.date,
        columns=[f"h_beta_{i}" for i in range(1, 6)] + ["h_R"],
    )  # we generate a dataframe


# Now onto some useful arrays
def _mid_path(hist, exdate, k, cp, dates):
    """This is the mid-quote of one contract on the given dates (forward-filled). We also denote the number of filled days."""
    h = hist[
        (hist.exdate == exdate) & (hist.k == k) & (hist.cp_flag == cp)
    ].drop_duplicates(
        "date"
    )  # we select specific elements of the hist input
    mid = 0.5 * (h.bid + h.ask)  # calculate the midquote by averaging
    s = pd.Series(mid.values, index=h.date).reindex(dates)
    filled = int(
        s.isna().sum()
    )  # We order them in a series and define the filled ones, which is the number of na elements in the series
    return s.ffill().values, filled


# Onto the time to maturity
def _tau(clock, maturity_td, exdate, dates, T):
    """Time to maturity (years) on each day of the hedge.
    trading : trading days / 252 (the simulator's clock; default, as in the earlier results)
    calendar: calendar days / 365 (the clock the surface betas were fitted with, wrds_download.py)
    """
    if clock == "trading":
        return np.maximum(maturity_td - np.arange(T + 1), 0) / 252
    return np.maximum((pd.Timestamp(exdate) - dates).days.values, 0) / 365


# This is the main function of this .py where we actually build the backtest
def build_backtest(
    version,
    contracts,
    hist,
    daily,
    settings,
    with_call,
    tau_clock="trading",
    selection="ex_post",
):
    """We fetch arrays in the format of dataset_builder.build_dataset for the selected straddles.

    We specify the tau_clock : "trading" or "calendar" maturity clock for the Greeks (see _tau)
    We highlight the selection : "ex_post" (default, earlier results) drops contracts whose quotes are missing on more
                than 10% of the days of their subsequent life, which conditions on future information.
                "ex_ante" keeps every contract selected on its inception day and forward-fills its
                quotes, so inclusion depends only on information available at inception.
    The returned info table reports the number of forward-filled quote days of each contract.
    """
    cal = daily.date.values
    D = daily.set_index("date")
    states = filtered_states(version, daily)
    lb = settings["vol_lower_bound"]
    T = HORIZON  # At first we just set the metrics needed
    keep, out = [], {
        k: []
        for k in [
            "S",
            "value",
            "delta",
            "gamma",
            "opt_price",
            "opt_delta",
            "opt_gamma",
            "features",
            "growth_cash",
            "growth_div",
        ]
    }  # We initiate a what we want to keep list and a out dictionary that specifies what we want to output
    dropped = {"missing straddle quotes": 0, "missing call quotes": 0}
    for c in contracts.itertuples(index=False):
        if with_call and pd.isna(c.call_exdate):
            dropped["missing call quotes"] += 1
            continue  # If we find missing quotes we count them and add them to the dropped list
        dates = pd.DatetimeIndex(cal[c.i0 : c.i0 + T + 1])
        scale = 100.0 / c.S0
        S = D.loc[dates, "close"].values * scale
        r = D.loc[dates, "r_pct"].values / 100
        q = D.loc[dates, "q_pct"].values / 100
        K = c.k * scale
        call, f1 = _mid_path(hist, c.exdate, c.k, "C", dates)
        put, f2 = _mid_path(hist, c.exdate, c.k, "P", dates)
        value = (
            call + put
        ) * scale  # We calculate the straddle by addition, before  we fetch the values to get the call and put and also the filled
        if (
            c.maturity_td == T
        ):  # naturally if it expires at the horizon, it is equal to the payoff
            value[T] = abs(S[T] - K)
        if selection == "ex_post":
            bad = (
                np.isnan(value[:T]).any()
                or np.isnan(value[T])
                or f1 + f2 > 0.1 * 2 * (T + 1)
            )  # We do cases for the selction method on what to drop
        else:  # here only the inception-day quote matters (this is because forward fill covers later gaps)
            bad = np.isnan(value).any()
        if bad:
            dropped["missing straddle quotes"] += 1
            continue
        betas = D.loc[dates, BETAS].values
        # So now we can go onto calculating the greeks of the straddle at the fitted surface IV (trading-day clock, as in the simulator)
        tau = _tau(tau_clock, c.maturity_td, c.exdate, dates, T)
        delta, gamma = np.zeros(T + 1), np.zeros(T + 1)
        for t in range(
            T
        ):  # So we fill them from being empty with their appropriate result from the black_scholes function
            F = S[t] * np.exp((r[t] - q[t]) * tau[t])
            M = np.log(F / K) / np.sqrt(tau[t])
            iv = iv_surface(
                np.array([M]), tau[t], betas[t : t + 1], lb
            )  # use the specific formula to get the iv
            for put_flag in (False, True):
                _, d_, g_ = black_scholes(S[t], K, tau[t], iv, r[t], q[t], put_flag)
                delta[t] += d_[0]
                gamma[t] += g_[0]
        opt = np.zeros(T + 1)
        od = np.zeros(T + 1)
        og = np.zeros(T + 1)
        if with_call:  # we separate cases if we also hedge with call
            cm, f3 = _mid_path(hist, c.call_exdate, c.call_k, "C", dates)
            if np.isnan(cm).any() or (selection == "ex_post" and f3 > 0.1 * (T + 1)):
                dropped["missing call quotes"] += 1
                continue
            opt = cm * scale
            K2 = (
                c.call_k * scale
            )  # Again we select and get the trading days remaining to expiry
            call_td = trading_days_between(
                cal.astype("datetime64[ns]"), cal[c.i0], np.datetime64(c.call_exdate)
            )
            tau2 = _tau(tau_clock, call_td, c.call_exdate, dates, T)
            for t in range(T):
                F = S[t] * np.exp((r[t] - q[t]) * tau2[t])
                M = np.log(F / K2) / np.sqrt(tau2[t])
                iv = iv_surface(np.array([M]), tau2[t], betas[t : t + 1], lb)
                _, d_, g_ = black_scholes(S[t], K2, tau2[t], iv, r[t], q[t], False)
                od[t], og[t] = (
                    d_[0],
                    g_[0],
                )  # So we can fill the lists for the call used and their delta and gamma
        h = states.reindex(dates).values
        feats = (
            [np.log(S), (T - np.arange(T + 1)) / 252]
            + [betas[:, i] for i in range(5)]
            + [h[:, i] for i in range(6)]
            + [value, delta, gamma]
        )  # we store the features
        if with_call:
            p = opt.copy()
            p[T] = 0.0
            feats.append(p)
        out["S"].append(S)
        out["value"].append(value)
        out["delta"].append(delta)
        out["gamma"].append(gamma)
        out["opt_price"].append(opt)
        out["opt_delta"].append(od)
        out["opt_gamma"].append(og)
        out["features"].append(np.column_stack(feats))
        out["growth_cash"].append(np.exp(r[:T] / 252))
        out["growth_div"].append(np.exp(q[:T] / 252))
        keep.append(
            dict(
                c._asdict(),
                stale_days_straddle=f1 + f2,
                stale_days_call=f3 if with_call else 0,
            )
        )  # We append to out and keep the respective results

    A = {
        k: np.array(v) for k, v in out.items()
    }  # We need to go from lists to arrays to feed this information to other uselful functions later
    port = {
        "value": A["value"],
        "delta": A["delta"],
        "gamma": A["gamma"],
    }  # the defining features of the portfolio daily
    cf = np.zeros_like(A["value"])
    cf[:, 0] = A["value"][
        :, 0
    ]  # the cash flow we get from selling the straddle at day 0
    cf[:, T] = -A["value"][:, T]  # what we pay at maturity
    n_opt = 1 if with_call else 0  # this is just the number of hedging options used
    opt_prices = A["opt_price"][:, :, None][:, :, :n_opt]
    dg = delta_gamma_positions(  # so we get the holdings of the benchmark strategy
        port,
        A["opt_delta"][:, :, None][
            :, :, :n_opt
        ],  # This is funny, I did not know how to do it but AI suggested
        A["opt_gamma"][:, :, None][
            :, :, :n_opt
        ],  # one could add simply another axis to match the dimensions needed in this way with None
        settings.get("gamma_floor", 0.001),
    )  # We now stack everything into a dictionary
    data = {
        "features": A["features"].astype(np.float32),
        "S": A["S"].astype(np.float32),
        "option_prices": opt_prices.astype(np.float32),
        "cash_flows": cf.astype(np.float32),
        "portfolio_value": A["value"].astype(np.float32),
        "dg_positions": dg.astype(np.float32),
        "growth_cash": A["growth_cash"].astype(np.float32),
        "growth_div": A["growth_div"].astype(np.float32),
    }
    info = pd.DataFrame(keep)
    return data, info, dropped  # And finally return all the useful metrics


# Here we just load, if they are already saved or download the selected contracts and their quote histories
def load_or_download(user, start, daily, strikes="atm"):
    """Selected contracts and their quote histories (cached in data/interim/backtest/, or
    data/interim/backtest_range/ for the +-10% strike range)."""
    cache = CACHE if strikes == "atm" else CACHE_RANGE  # the ATM and the +-10% contracts have separate caches
    cache.mkdir(parents=True, exist_ok=True)
    f_c, f_h, f_l = (
        cache / "contracts.csv",
        cache / "histories.parquet",
        cache / "listings.parquet",
    )
    years = range(pd.Timestamp(start).year, daily.date.max().year + 1)
    # if the contracts and their quotes are already saved we do not need wrds at all
    if f_c.exists() and f_h.exists():
        contracts = pd.read_csv(f_c, parse_dates=["inception", "exdate", "call_exdate"])
        return contracts, pd.read_parquet(f_h), None
    conn = _connect(user)
    # otherwise we download the candidate listings (or reuse them), select the contracts and then fetch their histories
    if f_l.exists():
        listings = pd.read_parquet(f_l)
    else:
        listings = download_listings(
            conn, years, start, band=0.03 if strikes == "atm" else 0.11
        )
        listings.to_parquet(f_l, index=False)
    contracts, skipped = select_contracts(
        listings, daily, start, None if strikes == "atm" else MONEYNESS_GRID
    )
    # we need the quotes of the straddles and of the hedge calls, so we stack both (expiry, strike) lists
    calls = contracts.dropna(subset=["call_exdate"])[["call_exdate", "call_k"]].rename(
        columns={"call_exdate": "exdate", "call_k": "k"}
    )
    hist = download_histories(
        conn, years, start, pd.concat([contracts[["exdate", "k"]], calls])
    )
    conn.close()
    contracts.to_csv(f_c, index=False)
    hist.to_parquet(f_h, index=False)
    return contracts, hist, skipped
