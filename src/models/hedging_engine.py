"""
Here we build the self-financing hedging portfolio with transaction costs. We write it in PyTorch so that the
hedging errors can be differentiated with respect to the strategy parameters (this is what lets the deep agent learn).

At each day t = 0, ..., T-1 the strategy chooses positions in the hedging assets
(underlying + hedging options), and the bank account absorbs whatever is left:

    cash_t   = V_t - sum_a pos_a,t * price_a,t - cost_t
    V_{t+1}  = cash_t * e^{r h} + pos_S,t * S_{t+1} * e^{q h} + sum_o pos_o,t * price_o,t+1 + CF_{t+1}

where CF are the cash flows of the short option portfolio (premium at t=0, payoffs / closing
value later). The hedging error at the horizon is then -V_T (after the cost of closing the options).
We note that large positive errors are losses for the hedger.
"""
import numpy as np
import torch
import torch.nn as nn


# First we define the no-trade region, which is shared by the delta-gamma benchmark and the deep agent
class NoTradeRegion(nn.Module):
    """This is the smooth no-trade region of Francois et al. (2025).

    The strategy only rebalances when the proposed change in positions, sum_a |target_a - previous_a|,
    exceeds a learned threshold c. We replace the indicator by a steep sigmoid so that c can be
    learned by gradient descent; at inference time we sharpen the sigmoid again (almost 0/1).
    """

    def __init__(self, initial_threshold, sharpness=1000.0, min_threshold=0.0):
        super().__init__()
        # the threshold is a parameter of the network, so the optimizer updates it like any weight
        self.threshold = nn.Parameter(torch.tensor([float(initial_threshold)]))
        self.sharpness = sharpness
        self.min_threshold = min_threshold

    def forward(self, target, previous, inference=False):
        # we sum the absolute changes over all the hedging assets
        change = (target - previous).abs().sum(dim=1, keepdim=True)
        trade = torch.sigmoid(self.sharpness * (change - self.threshold))  # close to 1 = we trade, close to 0 = we keep
        if inference:
            # we apply the sigmoid a second time so that the decision becomes basically a 0/1 rule
            trade = torch.sigmoid(self.sharpness * (trade - 0.5))
        # and the new position is a mix of the target and the old one, weighted by the trade decision
        return trade * target + (1 - trade) * previous

    # We make sure the threshold never becomes negative after an optimizer step
    @torch.no_grad()
    def clamp(self):
        self.threshold.clamp_(min=self.min_threshold)


# This is the core function of the file: we run the hedge day by day along a batch of paths
def run_hedge(batch, decide, no_trade, settings, inference=False):
    """We simulate the hedging portfolio along a batch of paths.

    batch    : dict of tensors - S (B, T+1), option_prices (B, T+1, n_opt), cash_flows (B, T+1),
               portfolio_value (B, T+1), plus whatever `decide` needs
    decide   : function (t, V_t, previous_positions) -> target positions (B, n_assets)
    no_trade : NoTradeRegion or None (None = we rebalance every day)
    settings : dict with r, q, delta and tc = [tc_underlying, tc_options]; optional
               liquidate_underlying (bool, default False): we also charge the proportional cost of
               closing the stock position at the horizon (accounting convention, see below)

    We note that hedging options which expire before the horizon (batch["option_expiry"], step index per path and
    option) are cash-settled at expiry: the payoff stays in the cash account, the position is set
    to zero from that day on and no transaction cost is charged on the settlement.
    """
    # At first we fetch the prices, the cash flows and the dimensions we need
    S, P, CF = batch["S"], batch["option_prices"], batch["cash_flows"]
    n_paths, n_steps = S.shape
    T = n_steps - 1
    n_assets = 1 + P.shape[2]  # the underlying plus the hedging options
    r, q, h = settings["r"], settings["q"], settings["delta"]
    # one-day growth of the bank account and of a stock position (dividend yield):
    # constant in the simulated markets, day-by-day observed rates in the historical backtest
    growth_cash = batch.get("growth_cash", torch.full((n_paths, T), float(np.exp(r * h)), dtype=S.dtype))
    growth_div = batch.get("growth_div", torch.full((n_paths, T), float(np.exp(q * h)), dtype=S.dtype))
    # the transaction cost of each asset: the first one for the stock, the second one for every option
    tc = torch.tensor([settings["tc"][0]] + [settings["tc"][1]] * (n_assets - 1), dtype=S.dtype)
    # step at which each asset stops trading (the underlying never expires; options without an
    # explicit expiry are assumed to outlive the horizon)
    expiry = torch.full((n_paths, n_assets), T + 1, dtype=torch.long)
    if "option_expiry" in batch:
        expiry[:, 1:] = batch["option_expiry"].long()

    # We start from the premium received for the short straddle and no positions at all
    V = CF[:, 0]
    prev = torch.zeros(n_paths, n_assets, dtype=S.dtype)
    positions, values = [], [V]
    total_cost = torch.zeros(n_paths, dtype=S.dtype)
    breach = torch.zeros(n_paths, dtype=torch.bool)

    # Now the daily loop of the hedge
    for t in range(T):
        # the strategy proposes the target positions and the no-trade region (if any) decides whether we move
        target = decide(t, V, prev)
        pos = no_trade(target, prev, inference) if no_trade is not None else target
        alive = (t < expiry).to(S.dtype)            # expired options: settled, position forced to 0
        pos = pos * alive

        # we pay the transaction costs on what we trade today, and the rest of the portfolio value goes to cash
        prices_t = torch.cat([S[:, t:t + 1], P[:, t]], dim=1)
        cost = ((pos - prev).abs() * prices_t * tc * alive).sum(dim=1)
        cash = V - (pos * prices_t).sum(dim=1) - cost

        # then we move to the next day: the cash grows at the rate, the stock earns the dividend,
        # the options take their new prices and we add the cash flows of the short straddle
        prices_next = torch.cat([S[:, t + 1:t + 2] * growth_div[:, t:t + 1], P[:, t + 1]], dim=1)
        V = cash * growth_cash[:, t] + (pos * prices_next).sum(dim=1) + CF[:, t + 1]

        # we keep track of the discounted costs (detached, they are only reported, not differentiated)
        total_cost = total_cost + cost.detach() * np.exp(-r * t * h)
        if t + 1 < T:   # tracking-error indicator of the original code (monitoring only)
            gap = batch["portfolio_value"][:, t + 1] - V.detach()
            breach |= gap > batch["portfolio_value"][:, 0]
        positions.append(pos)
        values.append(V)
        prev = pos

    # close the hedging options at the horizon (and, if requested, the stock position as well;
    # by default the stock leg is left uncharged, as in the original code)
    alive_T = (T < expiry).to(S.dtype)
    final_cost = (prev[:, 1:].abs() * P[:, T] * tc[1:] * alive_T[:, 1:]).sum(dim=1)
    if settings.get("liquidate_underlying", False):
        final_cost = final_cost + prev[:, 0].abs() * S[:, T] * tc[0]
    V = V - final_cost
    total_cost = total_cost + final_cost.detach() * np.exp(-r * T * h)
    # And finally we return the hedging errors (minus the final value) together with the other useful outputs
    return {"errors": -V, "positions": torch.stack(positions, dim=1), "values": torch.stack(values, dim=1),
            "costs": total_cost, "breach": breach}


# Now onto the risk measures: first the CVaR, written in torch so that it can be used as a loss
def cvar_torch(errors, alpha=0.95):
    """This is the empirical expected shortfall at level alpha with fractional weighting of the boundary
    observation (exact for any sample size; same definition as src.utils.cvar)."""
    n = errors.shape[0]
    m = (1 - alpha) * n                       # tail mass in number of observations
    k = int(np.floor(m + 1e-9))               # how many whole observations are in the tail
    frac = m - k if m - k > 1e-9 else 0.0     # and the fraction of the next one we still need
    top, _ = torch.topk(errors, min(n, k + 1))  # we take the largest losses
    tail = top[:k].sum() + (frac * top[k] if frac > 0 else 0.0)
    return tail / m


# And here we choose the loss of the training from the config
def loss_function(errors, loss_type, alpha=0.95):
    """We compute the empirical risk measure on a batch of hedging errors."""
    if loss_type == "CVaR":
        return cvar_torch(errors, alpha)
    if loss_type == "MSE":
        return (errors ** 2).mean()
    if loss_type == "SMSE":
        # semi-MSE: we only penalize the losses (positive errors), not the gains
        return (torch.relu(errors) ** 2).mean()
    raise ValueError(loss_type)
