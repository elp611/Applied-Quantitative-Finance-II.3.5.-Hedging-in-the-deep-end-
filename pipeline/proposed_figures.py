"""
Drafts of the four figures left as placeholders in the restructured report (Sections 5.3, 6.2, 6.5 and 6.7).
Uses saved policies, quotes and result tables only: nothing is trained and no existing result is overwritten.

    python pipeline/proposed_figures.py [hedge] [threshold] [seeds] [dropout]
Output: data/results/figures_proposed/*.png, *.pdf
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import torch
from matplotlib.dates import DateFormatter, MonthLocator, WeekdayLocator
from matplotlib.lines import Line2D
from scipy.stats import norm

import pipeline.run_backtest as rb
import pipeline.run_seeds as rs
from src.data.backtest_builder import BETAS, HORIZON, _tau, build_backtest, load_or_download, trading_days_between
from src.features.market_simulator import iv_surface
from src.models.training import predict
from src.utils import DATA_DIR, loss_value

RES = DATA_DIR / "results"
OUT = DATA_DIR / "results" / "figures_proposed"
BLUE, ORANGE, AQUA = "#2a78d6", "#eb6834", "#1baf7a"
INK, INK2, GRID, MUTED = "#0b0b0b", "#52514e", "#e4e3df", "#8a8984"
plt.rcParams.update({"font.size": 9, "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "text.color": INK, "axes.titlesize": 9.5, "axes.titleweight": "bold",
                     "axes.titlelocation": "left", "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.7, "axes.axisbelow": True,
                     "lines.linewidth": 1.8, "legend.frameon": False, "legend.fontsize": 8.5})
STYLE = {"Neural": (BLUE, "-"), "Delta-gamma no-trade (2.7)": (ORANGE, "--"), "Delta-gamma daily": (AQUA, "-.")}
NAMES = {"Deep RL agent": "Neural", "Delta-gamma no-trade": "Delta-gamma no-trade (2.7)",
         "Delta-gamma (daily)": "Delta-gamma daily"}


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"{name}.{ext}", dpi=200, bbox_inches="tight")
    plt.close(fig)
    print("saved", name, flush=True)


def check(label, value, expected, tol):
    """Stops if a recomputed number does not match the report."""
    print(f"  check {label}: {value:.4f} (expected {expected:.4f})")
    assert abs(value - expected) <= tol, label


def backtest():
    daily = pd.read_csv(rb.DAILY_FILE, parse_dates=["date"])
    contracts, hist, _ = load_or_download(None, "2023-01-01", daily, "atm")
    exp, cfg, _ = rs.setup_experiment("wrds_2022", "straddle_with_call84")
    data, info, _ = build_backtest("wrds_2022", contracts, hist, daily,
                                   dict(exp.settings, gamma_floor=cfg["gamma_floor"]), True)
    exp.load_trained()
    return daily, exp, data, info


def greeks(info, data, daily, exp):
    """Straddle and hedge-call gamma and vega (per volatility point) at the fitted surface IV, as in build_backtest."""
    cal, D, T = daily.date.values.astype("datetime64[ns]"), daily.set_index("date"), HORIZON
    g = {k: np.zeros((len(info), T)) for k in ("GP", "VP", "GO", "VO")}
    for j, c in enumerate(info.itertuples(index=False)):
        dates = pd.DatetimeIndex(cal[c.i0:c.i0 + T + 1])
        d = D.loc[dates]
        betas = d[BETAS].values
        s, rr, qq = (d.close.values * 100 / c.S0)[:T], d.r_pct.values[:T] / 100, d.q_pct.values[:T] / 100
        ctd = trading_days_between(cal, cal[c.i0], np.datetime64(c.call_exdate))
        for (kg, kv), strike, td, ex, n in ((("GP", "VP"), c.k, c.maturity_td, c.exdate, 2),
                                            (("GO", "VO"), c.call_k, ctd, c.call_exdate, 1)):
            tau, K = _tau("trading", td, ex, dates, T)[:T], strike * 100 / c.S0
            M = np.log(s * np.exp((rr - qq) * tau) / K) / np.sqrt(tau)
            iv = np.array([iv_surface(M[t:t + 1], tau[t], betas[t:t + 1], exp.settings["vol_lower_bound"])[0]
                           for t in range(T)])
            d1 = (np.log(s / K) + (rr - qq + iv**2 / 2) * tau) / (iv * np.sqrt(tau))
            pdf = np.exp(-qq * tau) * norm.pdf(d1)
            g[kg][j], g[kv][j] = n * pdf / (s * iv * np.sqrt(tau)), n * s * pdf * np.sqrt(tau) / 100
    err = np.abs(g["GP"] - data["features"][:, :T, 15]).max()
    print(f"  check straddle gamma against backtest features: max abs difference {err:.2e}")
    assert err < 1e-4
    return g


def fig_hedge():
    daily, exp, data, info = backtest()
    out = {NAMES[k]: predict(m, data, exp.settings) for k, m in exp.models.items() if k in NAMES}
    for n, cv, cost in (("Neural", 1.201, .440), ("Delta-gamma no-trade (2.7)", 1.629, .546),
                        ("Delta-gamma daily", 2.505, .885)):
        check(n + " CVaR", loss_value(out[n]["errors"], "CVaR", .95), cv, .0006)
        check(n + " cost", float(out[n]["costs"].mean()), cost, .0006)
    g, T = greeks(info, data, daily, exp), HORIZON
    cal = daily.date.values
    # Paths chosen by rule, not by outcome. Typical: among the 60 straddles whose realized volatility is closest to the
    # sample median, the one whose absolute index return is closest to its median. Stress: opened 21 trading days before 3 April 2025.
    lr = np.diff(np.log(data["S"]), axis=1)
    rv = lr.std(axis=1) * np.sqrt(252)
    near = np.argsort(np.abs(rv - np.median(rv)))[:60]
    move = np.abs(lr.sum(axis=1))
    calm = near[np.argmin(np.abs(move[near] - np.median(move)))]
    i_stress = int(np.flatnonzero(cal == np.datetime64("2025-04-03"))[0])
    stress = int(np.flatnonzero(info.i0.values == i_stress - 21)[0])
    order = ["Delta-gamma daily", "Delta-gamma no-trade (2.7)", "Neural"]
    fig, ax = plt.subplots(3, 2, figsize=(9.2, 7.4), sharex="col", gridspec_kw={"height_ratios": [.75, 1, 1]})
    for col, (j, title) in enumerate(((calm, "Typical path"), (stress, "April 2025 stress path"))):
        c = info.iloc[j]
        dates = pd.DatetimeIndex(cal[c.i0:c.i0 + T + 1])
        losses = ", ".join(f"{n} {out[n]['errors'][j]:.2f}" for n in order)
        print(f"  {title}: opened {c.inception.date()}, losses {losses}")
        ax[0, col].plot(dates, data["S"][j], color=INK2, lw=1.5)
        ax[0, col].set_title(f"{title}: opened {c.inception:%d %b %Y}")
        for n in order:
            color, ls = STYLE[n]
            for row, a in ((1, 0), (2, 1)):
                ax[row, col].step(dates[:T], out[n]["positions"][j, :, a], where="post", color=color, ls=ls, label=n)
        if col:
            for row in range(3):
                ax[row, col].axvline(pd.Timestamp("2025-04-03"), color=MUTED, lw=.8)
            ax[0, col].annotate("3 Apr 2025", (pd.Timestamp("2025-04-03"), ax[0, col].get_ylim()[0]), xytext=(-4, 4),
                                textcoords="offset points", ha="right", fontsize=8, color=INK2)
        ax[2, col].xaxis.set_major_locator(MonthLocator())
        ax[2, col].xaxis.set_major_formatter(DateFormatter("%b %Y"))
    ax[0, 0].set_ylabel("Index (start = 100)")
    ax[1, 0].set_ylabel("Stock holding")
    ax[2, 0].set_ylabel("Call holding")
    h, l = ax[1, 0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="lower center", ncol=3, bbox_to_anchor=(.5, -.03))
    fig.tight_layout()
    save(fig, "fig_5_3a_holdings")

    fig, ax = plt.subplots(1, 3, figsize=(11.4, 3.5))
    days = np.arange(T)
    for n in order:
        color, ls = STYLE[n]
        v = out[n]["positions"][:, :, 1]
        for k, (a, b, lab) in enumerate((("GO", "GP", "gamma"), ("VO", "VP", "vega"))):
            net = v * g[a] - g[b]
            lo, hi = np.percentile(net, [25, 75], axis=0)
            ax[k].fill_between(days, lo, hi, color=color, alpha=.12, lw=0)
            med = np.median(net, axis=0)
            ax[k].plot(days, med, color=color, ls=ls, label=n)
            print(f"  median net {lab}, {n}: day 1 {med[1]:.4f}, day 31 {med[31]:.4f}, day 62 {med[62]:.4f}")
    for k, (lab, s) in enumerate((("Net gamma of hedged book", "Net gamma"),
                                  ("Net vega of hedged book", "Net vega (per vol. point)"))):
        ax[k].axhline(0, color=INK2, lw=.9)
        ax[k].set(title=lab, ylabel=s, xlabel="Trading day of the hedge")
    # rebalancing costs by calendar date (opening trade and final call liquidation excluded)
    tc = exp.settings["tc"]
    for n in order:
        dp = np.abs(np.diff(out[n]["positions"], axis=1))
        cost = dp[:, :, 0] * data["S"][:, 1:T] * tc[0] + dp[:, :, 1] * data["option_prices"][:, 1:T, 0] * tc[1]
        idx = info.i0.values[:, None] + np.arange(1, T)[None]
        s = pd.Series(cost.ravel()).groupby(cal[idx.ravel()]).mean().loc["2025-03-10":"2025-05-09"]
        color, ls = STYLE[n]
        ax[2].plot(s.index, s.values * 100, color=color, ls=ls)
        print(f"  mean daily rebalancing cost x100, {n}: 10-31 Mar {100 * s.loc[:'2025-03-31'].mean():.2f}, "
              f"3-11 Apr {100 * s.loc['2025-04-03':'2025-04-11'].mean():.2f}, max {100 * s.max():.2f}")
    ax[2].set(title="Rebalancing cost, April 2025", ylabel="Mean daily cost (x 100)")
    ax[2].axvline(pd.Timestamp("2025-04-03"), color=MUTED, lw=.8)
    ax[2].xaxis.set_major_locator(WeekdayLocator(byweekday=0, interval=2))
    ax[2].xaxis.set_major_formatter(DateFormatter("%d %b"))
    h, l = ax[0].get_legend_handles_labels()
    fig.legend(h[::-1], l[::-1], loc="lower center", ncol=3, bbox_to_anchor=(.5, -.07))
    fig.tight_layout()
    save(fig, "fig_5_3b_exposures_costs")


def fig_threshold():
    _, _, data, _ = backtest()
    size = np.abs(data["dg_positions"][:, 0]).sum(axis=1)
    check("share of opening trades below 3.3", float((size < 3.3).mean()), .27, .006)
    grid = pd.read_csv(RES / "ablation" / "delta_gamma_threshold_grid.csv")
    grid = grid[(grid.data_version == "wrds_2022") & (grid.threshold <= 4)]
    v, h = grid["CVaR95 valid"], grid["CVaR95 backtest 2023-25"]
    best = grid.threshold[v.idxmin()]
    print(f"  validation optimum {best}; historical optimum {grid.threshold[h.idxmin()]}")
    fig, ax = plt.subplots(2, 1, figsize=(6.6, 5.4), sharex=True, gridspec_kw={"height_ratios": [1.6, 1]})
    ax[0].plot(grid.threshold, v, color=BLUE, marker="o", ms=5, mec="white", mew=.8,
               label="Validation paths (pre-test simulator)")
    ax[0].plot(grid.threshold, h, color=ORANGE, ls="--", marker="s", ms=5, mec="white", mew=.8,
               label="Historical, 604 straddles")
    ax[0].set_ylabel("95% CVaR")
    ax[0].set_title("Delta-gamma CVaR by no-trade threshold (2% option cost)")
    ax[0].set_ylim(0, 9.3)
    ax[0].legend(loc="upper left")
    c = np.linspace(0, 4, 401)
    ax[1].plot(c, [100 * (size < x).mean() for x in c], color=INK2)
    ax[1].set(xlabel="No-trade threshold", ylabel="% of straddles")
    ax[1].set_title("Historical straddles whose opening hedge is blocked")
    for a in ax:
        a.axvline(2.7, color=MUTED, lw=.9)
        a.axvline(best, color=MUTED, lw=.9, ls=":")
    ax[0].annotate("2.7 (used)", (2.7, 5.0), xytext=(-4, 0), textcoords="offset points", ha="right", fontsize=8, color=INK2)
    ax[0].annotate(f"{best:g} (validation\noptimum)", (best, .35), xytext=(5, 0), textcoords="offset points",
                   ha="left", fontsize=8, color=INK2)
    share = 100 * (size < best).mean()
    ax[1].annotate(f"{share:.0f}% at {best:g}", (best, share), xytext=(-8, 6), textcoords="offset points",
                   ha="right", fontsize=8, color=INK2)
    fig.tight_layout()
    save(fig, "fig_6_2_threshold")


STOCK, CALL = "HO_C63ATM1_P63ATM1__HI_underlying", "HO_C63ATM1_P63ATM1__HI_C84ATM"
TASKS = [(STOCK, None, "simulated", "Stock, simulated"), (STOCK, None, "backtest ATM", "Stock, ATM"),
         (STOCK, None, "backtest +-10%", "Stock, ±10%"), (CALL, 2.0, "simulated", "Call 2%, simulated"),
         (CALL, 2.0, "backtest ATM", "Call 2%, ATM"), (CALL, 0.5, "simulated", "Call 0.5%, simulated"),
         (CALL, 0.5, "backtest +-10%", "Call 0.5%, ±10%")]


def pick(df, version, task):
    p, tc, ev, _ = task
    return df[(df.simulator == version) & (df.problem == p) & (df.evaluation == ev)
              & (df["option cost %"].isna() if tc is None else df["option cost %"] == tc)]


def fig_seeds():
    per = pd.read_csv(RES / "seeds" / "per_seed.csv")
    lim = 100
    fig, axes = plt.subplots(1, 2, figsize=(9.4, 4.3), sharey=True, sharex=True)
    for ax, version, title in zip(axes, ("wrds_2022", "wrds_sp_2022"), ("Baseline surface fit", "Stronger-prior surface fit")):
        ax.axvline(0, color=INK2, lw=.9)
        for y, task in enumerate(TASKS):
            d = pick(per, version, task).sort_values("seed")
            assert len(d) == 5
            if version == "wrds_2022" and task[3] == "Stock, ATM":
                check("seed-mean difference, stock ATM baseline", d["diff"].mean(), .125, .0006)
            x = (100 * d["diff"] / d["full"]).values
            off = np.linspace(-.2, .2, 5)
            inside = x <= lim
            ax.scatter(x[inside], (y + off)[inside], s=38, color=BLUE, edgecolor="white", lw=.9, zorder=3)
            for xx, o in zip(x[~inside], off[~inside]):
                ax.scatter(lim * .97, y + o, marker=">", s=44, color=BLUE, zorder=3, clip_on=False)
                ax.annotate(f"+{xx:.0f}%", (lim * .97, y + o), xytext=(-7, 0), textcoords="offset points", ha="right",
                            va="center", fontsize=8, color=INK2)
            ax.plot([np.median(x)] * 2, [y - .34, y + .34], color=ORANGE, lw=2.4, zorder=2)
            print(f"  {version} {task[3]}: " + " ".join(f"{v:+.0f}%" for v in x))
        ax.axhline(2.5, color=MUTED, lw=.8)
        ax.set(title=title, xlabel="Ablated minus full risk, % of full\n(right of zero: surface features help)", xlim=(-48, lim))
        ax.grid(axis="y", visible=False)
    axes[0].set_yticks(range(7), [t[3] for t in TASKS])
    axes[0].invert_yaxis()
    fig.legend(handles=[Line2D([], [], marker="o", ls="", color=BLUE, mec="white", ms=7, label="One seed (0-4, top to bottom)"),
                        Line2D([], [], color=ORANGE, lw=2.4, label="Median of five seeds")],
               loc="lower center", ncol=2, bbox_to_anchor=(.5, -.06))
    fig.tight_layout()
    save(fig, "fig_6_5_seed_ablation")


def fig_dropout():
    exp, _, _ = rs.setup_experiment("wrds_2022", "straddle_with_call84")
    exp.prepare_data()
    test = exp.splits["test"]
    nf = test["features"].shape[2]
    hold, trade = {}, {}
    ref = pd.read_csv(RES / "seeds_drop" / "holdings.csv")
    for drop in (False, True):
        rs.DROP = drop
        hh, tt = [], []
        for s in range(5):
            f = exp.model_dir / "deep_agent.pt" if (s == 0 and not drop) else rs.seed_file(exp, s, False)
            m = rs.new_agent(exp, nf, False)
            m.load_state_dict(torch.load(f))
            p = predict(m, test, exp.settings)["positions"]
            hh.append(np.abs(p[:, :, 1]).ravel())
            tt.append(np.abs(np.diff(p[:, :, 0], axis=1)).ravel())
        hold[drop], trade[drop] = np.concatenate(hh).astype(float), np.concatenate(tt).astype(float)
        r = ref[(ref.simulator == "wrds_2022") & (ref.dropout == drop)]
        check(f"mean |call holding| dropout={drop}", hold[drop].mean(), r["mean |call holding|"].mean(), 1e-3)
        check(f"mean |stock trade| dropout={drop}", trade[drop].mean(), r["mean |stock trade|"].mean(), 1e-3)
    rs.DROP = False
    fig, ax = plt.subplots(1, 3, figsize=(11.6, 3.7), gridspec_kw={"width_ratios": [1, 1, 1.35]})
    sty = {False: (BLUE, "-", "No dropout"), True: (ORANGE, "--", "Active dropout")}
    for drop, (color, ls, lab) in sty.items():
        for k, (d, hi) in enumerate(((hold[drop], 3.), (trade[drop], .25))):
            w = np.full(len(d), 100 / len(d))
            bins = np.linspace(0, hi, 41)
            ax[k].hist(np.clip(d, 0, hi), bins=bins, weights=w, histtype="stepfilled", color=color, alpha=.12)
            ax[k].hist(np.clip(d, 0, hi), bins=bins, weights=w, histtype="step", color=color, ls=ls, lw=1.8)
            print(f"  {('|call holding|', '|stock trade|')[k]} {lab}: mean {d.mean():.3f}, median {np.median(d):.3f}, "
                  f"above axis {100 * (d > hi).mean():.2f}%, zero {100 * (d < 1e-6).mean():.1f}%")
    ax[0].set(title="Call holdings", xlabel="Absolute call holding", ylabel="% of path-days")
    ax[1].set_xticks([0, .05, .1, .15, .2, .25], ["0", "0.05", "0.10", "0.15", "0.20", "≥0.25"])
    ax[1].set(title="Daily stock trades", xlabel="Absolute daily change in stock holding",
              ylabel="% of path-days (log scale)", yscale="log")
    a, b = pd.read_csv(RES / "seeds" / "per_seed.csv"), pd.read_csv(RES / "seeds_drop" / "per_seed.csv")
    bench = pd.read_csv(RES / "seeds" / "benchmarks.csv")
    rows = [("wrds_2022", TASKS[4], "Baseline\nATM, 2%", 1.13, 2.68),
            ("wrds_sp_2022", TASKS[4], "Stronger prior\nATM, 2%", 1.13, 2.67),
            ("wrds_2022", TASKS[6], "Baseline\n±10%, 0.5%", .84, 1.69),
            ("wrds_sp_2022", TASKS[6], "Stronger prior\n±10%, 0.5%", .89, 1.67)]
    for x, (v, task, lab, e0, e1) in enumerate(rows):
        for df, dx, (color, mk), e in ((a, -.17, (BLUE, "o"), e0), (b, .17, (ORANGE, "s"), e1)):
            y = pick(df, v, task).sort_values("seed").full.values
            assert len(y) == 5
            check(f"CVaR mean {v} {task[3]}", y.mean(), e, .0056)
            ax[2].scatter(x + dx + np.linspace(-.07, .07, 5), y, s=36, color=color, marker=mk, edgecolor="white", lw=.9, zorder=3)
        ax[2].plot([x - .34, x + .34], [pick(bench, v, task).value.item()] * 2, color=INK, lw=1.6, zorder=2)
    ax[2].set_xticks(range(4), [r[2] for r in rows], fontsize=8)
    ax[2].set(title="Historical CVaR by training seed", ylabel="95% CVaR", ylim=(0, None))
    ax[2].grid(axis="x", visible=False)
    fig.legend(handles=[Line2D([], [], color=BLUE, marker="o", ms=5, label="No dropout"),
                        Line2D([], [], color=ORANGE, ls="--", marker="s", ms=5, label="Active dropout"),
                        Line2D([], [], color=INK, lw=1.6, label="Best delta-gamma benchmark")],
               loc="lower center", ncol=3, bbox_to_anchor=(.5, -.08), handlelength=4)
    fig.tight_layout()
    save(fig, "fig_6_7_dropout")


if __name__ == "__main__":
    todo = {"hedge": fig_hedge, "threshold": fig_threshold, "seeds": fig_seeds, "dropout": fig_dropout}
    for name in sys.argv[1:] or todo:
        print(name, flush=True)
        todo[name]()
