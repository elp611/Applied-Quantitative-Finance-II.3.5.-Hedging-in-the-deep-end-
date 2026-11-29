"""
Here we build the deep RL hedging agent (policy gradient through the simulated P&L), the PyTorch version of the
TensorFlow agent of Francois et al. (2025).

Architecture "RNNFNN" (the one used in the paper): two LSTM cells followed by two dense
ReLU layers with dropout and a linear output (one position per hedging asset).
As in the original implementation the LSTM cells are called on one time step at a time with
a fresh (zero) state, so the information about the past reaches the agent through its inputs:
the current portfolio value V_t and its previous positions.

With a zero initial state an LSTM cell reduces to  h = o * tanh(i * g)  (the forget gate
multiplies a zero memory). `ZeroStateLSTMCell` computes exactly this; it gives the same outputs
as torch.nn.LSTMCell(x) but is noticeably faster on CPU.

Dropout: the paper (Section 4.3) states that dropout 0.5 is used, but the original TF1 graph never
switches Keras to training mode, so its dropout layers are inactive. We verified this by running
their graph: the dropout layers returned their input unchanged in all 30 calls, whereas forcing
the training flag altered every call. `apply_dropout: false` in the config reproduces this;
`pipeline/run_seeds.py --dropout` trains policies with dropout active.

Surface ablation ("RL without IV information", footnote 11 of Francois et al. 2025): `feature_idx`
selects a subset of the state features. `no_iv_feature_idx` drops beta_1..beta_5 and their
conditional variances h_1..h_5 and keeps everything else (log S, time, h_R, the hedged
portfolio value / delta / gamma and the hedging-option prices).
"""
import torch
import torch.nn as nn

from src.data.dataset_builder import FEATURE_NAMES_BASE
from src.models.hedging_engine import NoTradeRegion, run_hedge

# The surface features: the five betas and their conditional variances
_IV_FEATURES = {f"beta_{i}" for i in range(1, 6)} | {f"h_beta_{i}" for i in range(1, 6)}


# First we choose which features the ablated agent keeps
def no_iv_feature_idx(n_features):
    """Indices of the state features kept by the surface-ablated agent."""
    # the names of all the features (the option prices come after the base features, one per hedging option)
    names = FEATURE_NAMES_BASE + [f"hedging_option_{j + 1}_price" for j in range(n_features - len(FEATURE_NAMES_BASE))]
    return [i for i, n in enumerate(names) if n not in _IV_FEATURES]


# Then the LSTM cell, written directly for a zero initial state
class ZeroStateLSTMCell(nn.Module):
    """LSTM cell applied to a single time step with zero hidden and cell states."""

    def __init__(self, input_size, hidden_size):
        super().__init__()
        # we do not need the forget gate (it multiplies a zero memory), so only three gates
        self.gates = nn.Linear(input_size, 3 * hidden_size)     # input, candidate and output gates

    def forward(self, x):
        i, g, o = self.gates(x).chunk(3, dim=1)
        # new memory = sigmoid(i) * tanh(g), and the output = sigmoid(o) * tanh(memory)
        return torch.sigmoid(o) * torch.tanh(torch.sigmoid(i) * torch.tanh(g))


# Now onto the agent itself
class DeepHedgingAgent(nn.Module):

    def __init__(self, n_features, n_assets, nbs_units=56, dropout=0.5, network="RNNFNN",
                 initial_threshold=0.001, sharpness=1000.0, apply_dropout=False, feature_idx=None,
                 standardize=False):
        super().__init__()
        self.network = network
        dropout = dropout if apply_dropout else 0.0  # by default no dropout, as in the original code (see docstring)
        # Optional subset of the state features (surface ablation: drop beta_1..5 and h_1..h_5)
        if feature_idx is None:
            feature_idx = list(range(n_features))
        self.register_buffer("feature_idx", torch.as_tensor(feature_idx, dtype=torch.long),
                             persistent=False)   # not stored in the .pt files (saved models stay compatible)
        # Optional input standardization (not in the original code): x -> (x - mean) / sd with the mean and
        # sd of each selected feature over the training paths (set_standardization). Off by default, so the
        # baseline agents and their saved files are unchanged; when on, mean and sd are saved with the model.
        self.standardize = standardize
        if standardize:
            self.register_buffer("x_mean", torch.zeros(len(feature_idx)))
            self.register_buffer("x_sd", torch.ones(len(feature_idx)))
        in_dim = len(feature_idx) + 1 + n_assets    # state features + V_t + previous positions
        # Here we build the layers of the chosen network (RNNFNN is the one of the paper and the one we use)
        if network == "RNNFNN":
            # two LSTM cells, then two dense ReLU layers
            self.cells = nn.ModuleList([ZeroStateLSTMCell(in_dim, nbs_units), ZeroStateLSTMCell(nbs_units, nbs_units)])
            self.dense = nn.Sequential(nn.Linear(nbs_units, nbs_units), nn.ReLU(), nn.Dropout(dropout),
                                       nn.Linear(nbs_units, nbs_units), nn.ReLU(), nn.Dropout(dropout))
        elif network == "LSTM":
            # four LSTM cells and no dense layers
            self.cells = nn.ModuleList([ZeroStateLSTMCell(in_dim if i == 0 else nbs_units, nbs_units) for i in range(4)])
            self.dense = nn.Identity()
        elif network == "FFNN":
            # four dense ReLU layers and no LSTM cells
            self.cells = nn.ModuleList()
            layers, d = [], in_dim
            for _ in range(4):
                layers += [nn.Linear(d, nbs_units), nn.ReLU(), nn.Dropout(dropout)]
                d = nbs_units
            self.dense = nn.Sequential(*layers)
        else:
            raise ValueError(network)
        # the linear output gives one position per hedging asset, and then the no-trade region decides if we trade
        self.output = nn.Linear(nbs_units, n_assets)
        self.no_trade = NoTradeRegion(initial_threshold, sharpness, min_threshold=0.0)

    # This is what the agent does on one day
    def policy(self, x_t, V, prev):
        """Target positions for one day given the state x_t, the portfolio value and previous positions."""
        z = torch.cat([x_t, V.unsqueeze(1), prev], dim=1)
        for cell in self.cells:
            z = cell(z)                         # one step with zero initial state (as in the original)
        return self.output(self.dense(z))

    # We compute the mean and sd for the optional standardization, once, on the training paths
    @torch.no_grad()
    def set_standardization(self, features):
        """Mean and sd of each selected feature over all training paths and dates (features: N x T x F)."""
        X = torch.as_tensor(features, dtype=torch.float32).index_select(2, self.feature_idx.cpu())
        X = X.reshape(-1, X.shape[2]).double()  # all paths and days in one column per feature (double for precision)
        self.x_mean.copy_(X.mean(0).float())
        self.x_sd.copy_(X.std(0).clamp_min(1e-8).float())  # we avoid dividing by zero for a constant feature

    # And finally the full hedge along the paths: we give the policy to the hedging engine
    def forward(self, batch, settings, inference=False):
        X = batch["features"].index_select(2, self.feature_idx)  # we keep only the selected features
        if self.standardize:
            X = (X - self.x_mean) / self.x_sd
        return run_hedge(batch, lambda t, V, prev: self.policy(X[:, t], V, prev),
                         self.no_trade, settings, inference)
