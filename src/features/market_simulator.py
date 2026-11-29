"""
We here define the option prices and Greeks on the simulated market.

The way we carry this out is the following: on each simulated day the implied volatility of an option is read from the 5-factor IV surface
(Francois et al. 2022) using the simulated betas, and the option is priced with the Black-Scholes formula
(we follow the classic practitioner approach, as in the original code with issmile='BS').
"""

import numpy as np
from scipy.stats import norm

from src.utils import strike_from_moneyness

T_CONV, T_MAX = 0.25, 5.0


# We first define the iv_surface resulting from our approach
def iv_surface(M, tau, betas, lower_bound=0.01):
    """Here we are specifying the 5-factor IV surface sigma(M, tau) for a vector of moneyness values and a matrix of betas (N x 5).
    Specifically the two other parameters aside from the betas are:
    M, which is the forward moneyness log(F/K)/sqrt(tau)  ( we note that OTM calls have M < 0)
    tau, which is the time to maturity in years
    """
    M_neg = np.minimum(M, 0.0)
    iv = (  # reminder for eah beta
        betas[:, 0]  # long-term ATM level
        + betas[:, 1] * np.exp(-np.sqrt(tau / T_CONV))  # time-to-maturity slope
        + betas[:, 2] * np.where(M >= 0, M, np.tanh(M_neg))  # moneyness slope
        + betas[:, 3] * (1 - np.exp(-(M**2))) * np.log(tau / T_MAX)  # smile attenuation
        + betas[:, 4] * (1 - np.exp((3 * M_neg) ** 3)) * np.log(tau / T_MAX) * (M < 0)
    )  # smirk
    return (
        np.maximum(iv, lower_bound) if lower_bound is not None else iv
    )  # We bound it by below as in the paper


# Onto the next step, which is just using the B_S formula to get the parameters of interest
def black_scholes(S, K, tau, sigma, r, q, is_put):
    """Black-Scholes price, delta and gamma with continuous dividend yield q."""
    sq = sigma * np.sqrt(tau)
    d1 = (np.log(S / K) + (r - q + 0.5 * sigma**2) * tau) / sq
    d2 = d1 - sq
    disc_q, disc_r = np.exp(-q * tau), np.exp(-r * tau)
    if (
        is_put
    ):  # We do cases, I dont want to change the code again, but during the project I learned np.where, here I could have used that
        price = K * disc_r * norm.cdf(-d2) - S * disc_q * norm.cdf(-d1)
        delta = disc_q * (norm.cdf(d1) - 1)
    else:
        price = S * disc_q * norm.cdf(d1) - K * disc_r * norm.cdf(d2)
        delta = disc_q * norm.cdf(d1)
    gamma = disc_q * norm.pdf(d1) / (S * sq)
    return price, delta, gamma


# We now simulate options on this market
def simulate_option(S, B, K, maturity, is_put, r, q, lower_bound, days_per_year=252):
    """Price path of one European option written at t = 0 along each simulated path.

    We highlight the dimensions S : (N, T+1) underlying, B : (N, T+1, 5) betas, K : (N,) strikes, maturity : days.
    The function returns price, delta, gamma, iv as (N, T+1) arrays. Naturally, at maturity the price equals the payoff
    and the Greeks are 0. We also set after maturity everything to 0.
    """
    N, n_steps = S.shape
    price, delta, gamma, iv = (
        np.zeros((N, n_steps)) for _ in range(4)
    )  # We set everything to 0 matrices to start
    for t in range(n_steps):
        days_left = maturity - t
        if (
            days_left > 0
        ):  # If it still is not maturity, we use the previous functions to calculate the parameters
            tau = days_left / days_per_year
            F = S[:, t] * np.exp((r - q) * tau)
            M = np.log(F / K) / np.sqrt(tau)
            iv[:, t] = iv_surface(M, tau, B[:, t], lower_bound)
            price[:, t], delta[:, t], gamma[:, t] = black_scholes(
                S[:, t], K, tau, iv[:, t], r, q, is_put
            )
        elif days_left == 0:
            price[:, t] = (
                np.maximum(K - S[:, t], 0) if is_put else np.maximum(S[:, t] - K, 0)
            )  # As said before, at maturity we match the option payoff and all else is 0
    return price, delta, gamma, iv


# Now onto the function describing the hedged_portfolio
def hedged_portfolio(S, B, agent_cfg, r, q, lower_bound):
    """This is the short portfolio of options to hedge.

    The function returns a dict of (N, T+1) arrays:
      value, delta, gamma : market value and Greeks of the options held by the client (we are short)
      cash_flows          : +premium at t=0, -payoffs at expiry, -value of what is left at the horizon
    """
    N, n_steps = S.shape
    T = n_steps - 1
    if max(agent_cfg["hedged_options_maturities"]) < T:
        raise ValueError(
            "At least one hedged option must mature at or after the hedging horizon"
        )  # We want to hedge till the end hence we impose this
    out = {
        k: np.zeros((N, n_steps)) for k in ["value", "delta", "gamma", "cash_flows"]
    }  # we initialize all at 0_
    for mat, put, mon, pos in zip(  # we loop on the possible characteristics with zip
        agent_cfg["hedged_options_maturities"],
        agent_cfg["hedged_option_types"],
        agent_cfg["hedged_moneyness"],
        agent_cfg["hedged_positions"],
    ):
        K = strike_from_moneyness(S[:, 0], mon, put)
        price, delta, gamma, _ = simulate_option(S, B, K, mat, put, r, q, lower_bound)
        out["value"] += pos * price
        out["delta"] += pos * delta
        out["gamma"] += pos * gamma  # we upgrade the parameters
        if (
            mat < T
        ):  # we note that if an option expires before the horizon you pay the payoff
            out["cash_flows"][:, mat] -= pos * price[:, mat]
    out["cash_flows"][:, 0] += out["value"][
        :, 0
    ]  # we obtain the premium when selling the portfolio
    out["cash_flows"][:, T] -= out["value"][
        :, T
    ]  # we close the remaining short position at the horizon
    return out


# Similarly but for the hedging options we deploy
def hedging_options(S, B, agent_cfg, r, q, lower_bound):
    """Prices and Greeks of the hedging options (bought at t=0 and kept until the horizon, this represents the static case).
    The function returns arrays of shape (N, T+1, n_options) (empty last dimension if there are none).
    """
    N, n_steps = S.shape
    n_opt = len(agent_cfg["hedging_instruments_maturity"])
    prices, deltas, gammas = (np.zeros((N, n_steps, n_opt)) for _ in range(3))
    for j, (
        mat,
        put,
        mon,
    ) in enumerate(  # we use the enumerate method to index our triplets of names for the variables
        zip(
            agent_cfg["hedging_instruments_maturity"],
            agent_cfg["hedging_option_types"],
            agent_cfg["hedging_option_moneyness"],
        )
    ):
        K = strike_from_moneyness(S[:, 0], mon, put)
        prices[:, :, j], deltas[:, :, j], gammas[:, :, j], _ = simulate_option(
            S, B, K, mat, put, r, q, lower_bound
        )  # Hence we can apply the simulate_option
    return prices, deltas, gammas
