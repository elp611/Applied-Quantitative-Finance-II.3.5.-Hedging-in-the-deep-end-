"""
This is the SMI counterpart of backtest_builder.load_or_download: we get the candidate contracts and their quote
histories for the historical backtest, but we read them from the SMI option file (data/raw/smi/smi.parquet)
instead of downloading them from WRDS.

The selection itself is backtest_builder.select_contracts (straddle strike closest to the forward, hedge call at the
same strike if listed), which we apply to every listed SMI expiry (monthly and, since 2016, weekly). However, we have
to widen the maturity windows with respect to the SPX: SMI options are listed only for the 3 nearest monthly expiries
and then for quarterly ones, so an expiry 63-90 trading days ahead (the SPX rule) exists on fewer than half of the
days (372 of ~840 inceptions, and only 174 of them also have a hedge call 78-95 days ahead). Therefore we use:
    straddle : the first expiry at least 63 and at most 130 trading days ahead (SPX: 90)
    call     : the expiry closest to 84 trading days among those AFTER the straddle expiry, between 64 and 200
               (SPX: 78-95, which is always after the straddle). Without this condition the closest expiry is the
               straddle's own one (96% of the days) and the hedge call would just be the straddle's call leg.
As a consequence the straddles have on average more time value left when they are closed at the 63-day horizon, and
the hedge call is longer-dated than in the SPX backtest.
Only real two-sided quotes enter: vendor-interpolated rows and the bid = ask = 0.001 placeholders are treated as
missing quotes (which build_backtest then forward-fills or drops, exactly as it does with missing SPX quotes).

We note that SMI options settle on the opening auction of the expiry day, while the payoff of a straddle
expiring at the horizon is computed on the close, as in the SPX backtest.
"""

import pandas as pd

from src.data.backtest_builder import MONEYNESS_GRID, select_contracts
from src.utils import DATA_DIR

SOURCE = DATA_DIR / "raw" / "smi" / "smi.parquet"
CACHE = DATA_DIR / "interim" / "smi_backtest"
CACHE_RANGE = DATA_DIR / "interim" / "smi_backtest_range"  # for the straddles with strikes within +-10%
# The SMI maturity windows in trading days (see above)
STRADDLE_MAX_TD = 130
CALL_TD = (64, 200)


# We load the quotes from the start of the backtest, keeping only the real ones
def real_quotes(start):
    d = pd.read_parquet(SOURCE, columns=["date", "option_expiration", "strike", "call_put", "bid", "ask",
                                          "stock_price_for_iv", "isinterpolated"])
    d["date"] = pd.to_datetime(d.date)
    # Not interpolated by the vendor, a bid above the 0.001 placeholder and an ask above the bid
    d = d[(d.date >= pd.Timestamp(start)) & d.isinterpolated.isna() & (d.bid > 0.01) & (d.ask > d.bid)]
    # We rename the columns to the names the WRDS download produces, so that select_contracts and build_backtest
    # can be used as they are
    d = d.rename(columns={"option_expiration": "exdate", "strike": "k", "call_put": "cp_flag",
                          "stock_price_for_iv": "spot"})
    d["exdate"] = pd.to_datetime(d.exdate)
    return d[["date", "exdate", "cp_flag", "k", "bid", "ask", "spot"]].reset_index(drop=True)


# Here we just load the selected contracts if they are already saved, or we build them from the SMI file
def load_or_build(user, start, daily, strikes="atm"):
    """Same signature and outputs as backtest_builder.load_or_download (user is unused)."""
    cache = CACHE if strikes == "atm" else CACHE_RANGE
    cache.mkdir(parents=True, exist_ok=True)
    f_c, f_h = cache / "contracts.csv", cache / "histories.parquet"
    if f_c.exists() and f_h.exists():
        contracts = pd.read_csv(f_c, parse_dates=["inception", "exdate", "call_exdate"])
        # i0 is a row position in `daily`: recompute it from the inception date, so the cache stays valid if
        # the daily file is rewritten (jivr_estimation.py drops its first row, which has no return)
        cal = pd.DatetimeIndex(daily.date)
        contracts["i0"] = cal.get_indexer(contracts.inception)  # get_indexer gives -1 for a date it does not find
        if (contracts.i0 < 0).any():
            raise ValueError("cached SMI contracts start on days missing from the daily file - delete " + str(cache))
        return contracts, pd.read_parquet(f_h), None
    q = real_quotes(start)
    # The listings are the candidate contracts: strikes within 3% of the index (11% for the +-10% range variant)
    # and 80-320 calendar days to expiry, wide enough to contain every expiry the windows above can pick
    band = 0.03 if strikes == "atm" else 0.11
    days = (q.exdate - q.date).dt.days
    listings = q[days.between(80, 320) & ((q.k - q.spot).abs() <= band * q.spot)]
    # We select the contracts with the same function as for the SPX, but with the SMI windows
    contracts, skipped = select_contracts(listings, daily, start, None if strikes == "atm" else MONEYNESS_GRID,
                                          straddle_max_td=STRADDLE_MAX_TD, call_td=CALL_TD,
                                          call_after_straddle=True)
    # Then we keep the daily quotes of every selected (expiry, strike): the straddles and the hedge calls
    pairs = pd.concat([contracts[["exdate", "k"]],
                       contracts.dropna(subset=["call_exdate"])[["call_exdate", "call_k"]]
                       .rename(columns={"call_exdate": "exdate", "call_k": "k"})]).drop_duplicates()
    hist = q.merge(pairs, on=["exdate", "k"])[["date", "exdate", "cp_flag", "k", "bid", "ask"]]
    contracts.to_csv(f_c, index=False)
    hist.to_parquet(f_h, index=False)
    return contracts, hist, skipped
