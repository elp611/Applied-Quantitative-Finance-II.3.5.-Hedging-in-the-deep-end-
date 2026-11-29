"""
Small helpers shared by the whole project: paths, config files, strikes, loss functions.
"""

from pathlib import Path

import numpy as np
import yaml

# We set the root of the project
ROOT = Path(__file__).resolve().parents[1]
CFG_DIR = ROOT / "cfgs"
DATA_DIR = ROOT / "data"
MODELS_DIR = ROOT / "models"


# We then define a few utility functions to load configuration files, extract simulation settings,
# compute option strikes based on moneyness, generate problem names, and calculate risk measures
# like CVaR and loss values.
def load_config(name):
    """Reads a YAML file from cfgs/ (or from an explicit path)."""
    path = Path(name)
    if not path.exists():
        path = CFG_DIR / name
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def simulation_settings(config):
    """Unpacks the simulation block and converts the transaction costs from % to decimals."""
    s = dict(config["simulation"])
    s["delta"] = eval(str(s["size_step"]))
    s["tc"] = [s["tc_underlying"] / 100, s["tc_options"] / 100]
    return s


def strike_from_moneyness(S0, moneyness, is_put):
    """Strike of an option written at t=0, following the original code:
    ATM -> K = S0, and ITM / OTM are 10 index points away from S0 (S0 = 100 in the simulation).
    """
    if moneyness == "ATM":
        return S0.copy()
    in_the_money = moneyness == "ITM"
    # Where we specify that a call is ITM when K < S0, a put is ITM when K > S0
    # The original code used a shift of 10 index points; we adopt the same (10% of S0 = 100 in the simulation).
    shift = -10.0 if (in_the_money != is_put) else 10.0
    return S0 + shift


def problem_name(agent_cfg):
    # Function to generate a short identifier for a hedging problem based on the agent configuration.
    # We used a naming convention that is consistent with what is done in the original code, in data_sets_preparation (src/data/full_data_loader.py).
    # The zip method was suggested by AI, I did not know one could use it to iterate over multiple lists at once, but it is very convenient.
    """Short id of a hedging problem, e.g. 'HO_C63ATM1_P63ATM1__HI_C84ATM'."""
    name = "HO"
    for mat, put, mon, pos in zip(
        agent_cfg["hedged_options_maturities"],
        agent_cfg["hedged_option_types"],
        agent_cfg["hedged_moneyness"],
        agent_cfg["hedged_positions"],
    ):
        name += f"_{'P' if put else 'C'}{mat}{mon}{pos}"
    name += "__HI"
    for mat, put, mon in zip(
        agent_cfg["hedging_instruments_maturity"],
        agent_cfg["hedging_option_types"],
        agent_cfg["hedging_option_moneyness"],
    ):
        name += f"_{'P' if put else 'C'}{mat}{mon}"
    if not agent_cfg["hedging_instruments_maturity"]:
        name += "_underlying"
    return name


# Onto the risk measures, we define the Conditional Value at Risk (CVaR) and a
# general loss value function that can compute different types of losses based on
# the specified loss type.
def cvar(errors, alpha=0.95):
    """Empirical expected shortfall: average of the worst (1 - alpha) share of hedging errors
    (large error = loss). When (1 - alpha) * N is not an integer, the boundary observation enters
    with a fractional weight, so the result is the exact empirical ES at level alpha."""
    errors = np.sort(np.asarray(errors, dtype=float))[::-1]
    n = len(errors)
    m = (1 - alpha) * n
    k = int(np.floor(m + 1e-9))
    frac = m - k if m - k > 1e-9 else 0.0
    tail = errors[:k].sum() + (frac * errors[k] if frac > 0 else 0.0)
    return tail / m


def loss_value(errors, loss_type, alpha=0.95):
    errors = np.asarray(errors)
    if loss_type == "CVaR":
        return cvar(errors, alpha)
    if loss_type == "MSE":
        return np.mean(errors**2)
    if loss_type == "SMSE":
        return np.mean(np.maximum(errors, 0) ** 2)
    raise ValueError(f"Unknown loss {loss_type}")
