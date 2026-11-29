"""
Same periods as the reference study, with our own code and estimates:
  * JIVR estimated on our WRDS OptionMetrics series, 1996-01-05 to 2020-12-31 (data version 'wrds_2020', BIC selection)
      python -m src.features.jivr_estimation --end-date 2020-12-31 --out data/raw/wrds_2020
  * strategies trained on paths simulated from that model
  * backtest on observed SPX options (WRDS OptionMetrics): opened from January 2021, closed by 31 October 2023 (last day of the authors' data)
The published model ('original') is evaluated on the same contracts. Earlier backtests are not touched.

    python pipeline/run_2020.py download | train | backtest [--strikes range] [--tc-options 0.5]
Results: data/results/backtest_2021_2023*/ ; quotes: data/interim/backtest_2021_2023*/
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pandas as pd

import pipeline.run_backtest as rb
from src.data.backtest_builder import HORIZON, MONEYNESS_GRID, _connect, download_histories, download_listings, select_contracts
from src.models.experiment import NO_IV_AGENT, HedgingExperiment
from src.utils import DATA_DIR, load_config, simulation_settings

VERSION, START, END = "wrds_2020", "2021-01-01", "2023-10-31"


def cut(contracts, daily):
    """Keep the straddles whose 63-day hedge ends by END."""
    return contracts[daily.date.values[contracts.i0 + HORIZON] <= pd.Timestamp(END)].reset_index(drop=True)


def loader(user, start, daily, strikes="atm"):
    cache = DATA_DIR / "interim" / ("backtest_2021_2023" + ("" if strikes == "atm" else "_range"))
    cache.mkdir(parents=True, exist_ok=True)
    f_c, f_h, f_l = cache / "contracts.csv", cache / "histories.parquet", cache / "listings.parquet"
    if f_c.exists() and f_h.exists():
        # The first download ran to December 2023. Contracts are selected on their inception day, so cutting the cached
        # sample at END gives the same contracts as a new download.
        contracts = pd.read_csv(f_c, parse_dates=["inception", "exdate", "call_exdate"])
        return cut(contracts, daily), pd.read_parquet(f_h).query("date <= @END"), None
    years = range(pd.Timestamp(START).year, pd.Timestamp(END).year + 1)
    conn = _connect(user)
    if f_l.exists():
        listings = pd.read_parquet(f_l)
    else:
        listings = download_listings(conn, years, START, band=0.03 if strikes == "atm" else 0.11)
        listings.to_parquet(f_l, index=False)
    # The full calendar is kept (trading days to expiry need dates in 2024); only the hedging window is cut at END
    usable = listings[listings.date <= END]
    contracts, _ = select_contracts(usable, daily, START, None if strikes == "atm" else MONEYNESS_GRID)
    contracts = cut(contracts, daily)
    calls = contracts.dropna(subset=["call_exdate"])[["call_exdate", "call_k"]]
    calls = calls.rename(columns={"call_exdate": "exdate", "call_k": "k"})
    hist = download_histories(conn, years, START, pd.concat([contracts[["exdate", "k"]], calls]))
    conn.close()
    contracts.to_csv(f_c, index=False)
    hist.to_parquet(f_h, index=False)
    return contracts, hist, None


def train(tc_options):
    settings = simulation_settings(load_config("config_simulation.yml"))
    default = settings["tc_options"]
    tc = default if tc_options is None else tc_options
    settings["tc"] = [settings["tc"][0], tc / 100]
    for cfg_file in load_config("config_comparison.yml")["comparison"]["setups"].values():
        cfg = load_config(cfg_file)["agent"]
        tag = f"__tcO{tc:g}" if (cfg["hedging_instruments_maturity"] and tc != default) else ""
        exp = HedgingExperiment(VERSION, cfg, settings, tag=tag)
        if not exp.models_exist():
            exp.run(train_deep_agent=True)
        if not (exp.model_dir / "deep_agent_no_iv.pt").exists():
            exp.prepare_data()
            exp.fit_deep_agent(no_iv=True)
            exp.histories[NO_IV_AGENT].to_csv(exp.result_dir / "history_Deep_RL_agent_no_IV.csv", index=False)
        exp.prepare_data()
        exp.load_trained()
        exp.evaluate()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["download", "train", "backtest"])
    ap.add_argument("--user", default=None, help="WRDS username (default: PGUSER or the pgpass file)")
    ap.add_argument("--strikes", choices=["atm", "range"], default="atm")
    ap.add_argument("--tc-options", type=float, default=None)
    a = ap.parse_args()
    if a.stage == "train":
        train(a.tc_options)
    elif a.stage == "download":
        c, h, _ = loader(a.user, START, pd.read_csv(rb.DAILY_FILE, parse_dates=["date"]), a.strikes)
        print(len(c), c.inception.min(), c.inception.max(), len(h), h.date.max(), c.call_exdate.isna().sum())
    else:
        rb.OUT = DATA_DIR / "results" / "backtest_2021_2023"
        rb.START, rb.LOADER = START, loader
        rb.TITLE = "Historical backtest, SPX straddles 2021-2023"
        rb.VERSIONS = {VERSION: "our JIVR, WRDS 1996-2020", "original": "published JIVR, 1996-2020"}
        rb.main(a.user, False, a.strikes, a.tc_options)
