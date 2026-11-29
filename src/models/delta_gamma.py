"""
Here we build the delta-gamma benchmark with a no-trade region (Francois et al. 2025).

The target positions are the practitioner delta-gamma hedge (delta hedge when only the
underlying is available). The only parameter is the threshold of the no-trade region. It can be
learned with the same loss function and the same simulated paths as the deep agent, but in our
experiments we choose it on a validation grid (delta hedge) or fix it at the reference value 2.7
(delta-gamma hedge); see src/models/experiment.py.
"""
import torch.nn as nn

from src.models.hedging_engine import NoTradeRegion, run_hedge


class DeltaGammaNoTrade(nn.Module):

    def __init__(self, initial_threshold=2.7, sharpness=1000.0, use_no_trade=True):
        super().__init__()
        # without the no-trade region we simply rebalance every day (the daily delta or delta-gamma hedge)
        self.no_trade = NoTradeRegion(initial_threshold, sharpness, min_threshold=1e-5) if use_no_trade else None

    def forward(self, batch, settings, inference=False):
        # the positions are already computed in dataset_builder.delta_gamma_positions, so each day we just read them
        positions = batch["dg_positions"]       # (B, T, n_assets) precomputed delta-gamma hedge
        return run_hedge(batch, lambda t, V, prev: positions[:, t], self.no_trade, settings, inference)
