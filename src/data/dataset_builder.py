"""
Here we turn the simulated JIVR paths into the inputs of the hedging strategies.

State features given to the deep agent at each time t (same list as the original code):
    log S_t, time to horizon, beta_1..beta_5, h_1..h_5, h_R,
    value / delta / gamma of the hedged portfolio, prices of the hedging options
(the agent also receives its current portfolio value V_t and its previous positions).
"""
import numpy as np

from src.features.market_simulator import hedged_portfolio, hedging_options

# The names of the state features, in the order in which we stack them below
FEATURE_NAMES_BASE = (["log_S", "time_to_horizon"] + [f"beta_{i}" for i in range(1, 6)]
                      + [f"h_beta_{i}" for i in range(1, 6)] + ["h_R", "portfolio_value",
                                                                "portfolio_delta", "portfolio_gamma"])


# First we compute the positions of the delta-gamma benchmark, which do not depend on any learned parameter
def delta_gamma_positions(portfolio, opt_deltas, opt_gammas, gamma_floor=0.001):
    """Practitioner hedge: neutralize the portfolio gamma with the first hedging option, then the delta
    with the underlying. Without hedging options this is plain delta hedging.
    Returns positions of shape (N, T, n_assets) for t = 0..T-1."""
    T = portfolio["delta"].shape[1] - 1
    n_opt = opt_deltas.shape[2]
    pos = np.zeros((portfolio["delta"].shape[0], T, 1 + n_opt))
    if n_opt == 0:
        # only the stock: we simply hold the delta of the straddle
        pos[:, :, 0] = portfolio["delta"][:, :T]
    else:
        # with the call: first the number of calls that cancels the gamma (we floor the call gamma so
        # that the ratio does not explode, as in the original code), then the stock for the remaining delta
        pos[:, :, 1] = portfolio["gamma"][:, :T] / np.maximum(opt_gammas[:, :T, 0], gamma_floor)
        pos[:, :, 0] = portfolio["delta"][:, :T] - opt_deltas[:, :T, 0] * pos[:, :, 1]
    return pos


# Now onto the dataset itself: everything the strategies need, for every path and every day
def build_dataset(paths, agent_cfg, settings, gamma_floor=0.001):
    """All arrays needed to train / evaluate a strategy on the simulated paths (time on axis 1)."""
    S, B, H = paths["S"], paths["B"], paths["H"]
    N, n_steps = S.shape
    T = n_steps - 1
    r, q, lb, h = settings["r"], settings["q"], settings["vol_lower_bound"], settings["delta"]

    # At first we price the straddle we hedge and the hedging options along the paths, with their Greeks
    port = hedged_portfolio(S, B, agent_cfg, r, q, lb)
    opt_prices, opt_deltas, opt_gammas = hedging_options(S, B, agent_cfg, r, q, lb)
    n_opt = opt_prices.shape[2]

    # Then we stack the state features in the order of FEATURE_NAMES_BASE
    time_to_horizon = (T - np.arange(n_steps)) * h  # in years, the same for every path
    feats = [np.log(S), np.broadcast_to(time_to_horizon, (N, n_steps))]
    feats += [B[:, :, i] for i in range(5)] + [H[:, :, i] for i in range(6)]
    feats += [port["value"], port["delta"], port["gamma"]]
    for j in range(n_opt):
        p = opt_prices[:, :, j].copy()
        p[:, T] = 0.0                       # as in the original code: no new option bought at the horizon
        feats.append(p)
    features = np.stack(feats, axis=-1).astype(np.float32)

    # And finally we return everything in one dictionary (float32, which is what the networks use)
    names = FEATURE_NAMES_BASE + [f"hedging_option_{j + 1}_price" for j in range(n_opt)]
    return {
        "features": features,                                  # (N, T+1, F)
        "feature_names": names,
        "S": S.astype(np.float32),                             # (N, T+1)
        "option_prices": opt_prices.astype(np.float32),        # (N, T+1, n_opt)
        "cash_flows": port["cash_flows"].astype(np.float32),   # (N, T+1)
        "portfolio_value": port["value"].astype(np.float32),   # (N, T+1)
        "dg_positions": delta_gamma_positions(port, opt_deltas, opt_gammas, gamma_floor).astype(np.float32),
        # step at which each hedging option expires (cash-settled there by the hedging engine)
        "option_expiry": np.broadcast_to(np.asarray(agent_cfg["hedging_instruments_maturity"], dtype=np.int64),
                                         (N, n_opt)).copy(),
        "start_dates": paths.get("start_dates"),
    }


# Here we split the paths into the training, validation and test sets
def split_dataset(data, shares):
    """Split along the path dimension into train / valid / test, in the stored order.
    The simulator stores the paths sorted by historical starting day (jivr_simulation.simulate), so the
    split is chronological in the starting state: the test paths start from the most recent days."""
    N = data["S"].shape[0]
    n_train, n_valid = int(shares[0] * N), int(shares[1] * N)
    cuts = {"train": slice(0, n_train), "valid": slice(n_train, n_train + n_valid),
            "test": slice(n_train + n_valid, N)}
    out = {}
    for name, sl in cuts.items():
        # we only cut the arrays that have one row per path; the rest (e.g. the feature names) we copy as it is
        out[name] = {k: (v[sl] if isinstance(v, np.ndarray) and v.ndim >= 1 and len(v) == N else v)
                     for k, v in data.items()}
    return out
