"""
Here we write the training and evaluation loops shared by the deep agent and the delta-gamma no-trade optimizer.

Training follows the original code: Adam, mini-batches of simulated paths, the training loss
accumulated over the epoch's mini-batches (while the weights change), the validation loss evaluated
on the whole validation set after every epoch, and the parameters of the epoch with the best
validation loss are kept.
"""
import time

import numpy as np
import pandas as pd
import torch

from src.models.hedging_engine import loss_function
from src.utils import loss_value

# Small networks evaluated 63 times per path: a few threads are faster than many on CPU.
torch.set_num_threads(4)
torch.set_flush_denormal(True)  # we treat the tiny numbers as zero, which avoids slow computations on CPU

# The arrays of the dataset that we turn into tensors (always present)
TENSOR_KEYS = ["features", "S", "option_prices", "cash_flows", "portfolio_value", "dg_positions"]


# and the ones that only some datasets have
OPTIONAL_KEYS = ["growth_cash", "growth_div",     # day-by-day rates (historical backtest only)
                 "option_expiry"]                  # expiry step of each hedging option


# First two small helpers: from numpy to torch, and taking a subset of the paths
def to_tensors(data):
    keys = TENSOR_KEYS + [k for k in OPTIONAL_KEYS if k in data]
    return {k: torch.from_numpy(np.ascontiguousarray(data[k])) for k in keys}


def take(batch, idx):
    return {k: v[idx] for k, v in batch.items()}


# Then we write down, next to every saved model, the settings we need to rebuild it later
def checkpoint_config(model, agent_cfg, settings, seed):
    """Everything needed to rebuild and interpret a saved state_dict (which stores only weights)."""
    keep = (int, float, str, bool, list, tuple, type(None))  # only the simple values, which we can write to json
    net = {"class": type(model).__name__}
    for attr in ("network", "standardize"):
        if hasattr(model, attr):
            net[attr] = getattr(model, attr)
    if hasattr(model, "feature_idx"):
        net["feature_idx"] = model.feature_idx.tolist()
    # we record the dropout rate that was really active (0 if dropout was off)
    drops = [m.p for m in model.modules() if isinstance(m, torch.nn.Dropout)]
    net["dropout_active_p"] = max(drops) if drops else 0.0
    if getattr(model, "no_trade", None) is not None:
        net["no_trade_sharpness"] = model.no_trade.sharpness
    return {"model": net, "agent_cfg": agent_cfg,
            "settings": {k: v for k, v in settings.items() if isinstance(v, keep)},
            "seed": seed, "torch": torch.__version__}


# and we save it as a .json file with the same name as the .pt file, together with the selected epoch
def save_checkpoint_config(save_path, model, agent_cfg, settings, seed, epoch, row):
    import json
    meta = checkpoint_config(model, agent_cfg, settings, seed)
    meta["selected_epoch"] = epoch
    meta["selection_rule"] = "valid_loss with inference=True (deployed execution rule)"
    meta["metrics_at_selection"] = {k: float(v) for k, v in row.items()}
    save_path.with_suffix(".json").write_text(json.dumps(meta, indent=2, default=str), encoding="utf-8")


# The daily delta-gamma hedge has nothing to learn, so we check this before training
def has_parameters(model):
    return any(p.requires_grad for p in model.parameters())


# Now onto the training loop
def train_model(model, splits, agent_cfg, settings, save_path, seed=0, log=print):
    """Fit the model on splits['train'], select the best epoch on splits['valid'].
    Returns the training history (DataFrame) and leaves the best parameters loaded in the model."""
    # At first we fix the seed (initial weights and order of the batches) and fetch the settings
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    train, valid = to_tensors(splits["train"]), to_tensors(splits["valid"])
    loss_type, alpha = agent_cfg["loss_type"], agent_cfg["riskaversion"]
    batch_size, epochs = agent_cfg["batch_size"], agent_cfg["epochs"]
    n_train = train["S"].shape[0]

    if not has_parameters(model):
        return pd.DataFrame()  # nothing to train, so an empty history
    optimizer = torch.optim.Adam(model.parameters(), lr=agent_cfg["lr"])
    no_trade = getattr(model, "no_trade", None)

    history, best = [], np.inf
    start = time.time()
    for epoch in range(epochs):
        # every epoch we go through the training paths in a new random order, one mini-batch at a time
        model.train()
        order = rng.permutation(n_train)
        train_errors = []
        for i in range(n_train // batch_size):
            idx = torch.from_numpy(order[i * batch_size:(i + 1) * batch_size])
            # we run the hedge on the batch, compute the risk measure and take one Adam step
            out = model(take(train, idx), settings)
            loss = loss_function(out["errors"], loss_type, alpha)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            if no_trade is not None:
                no_trade.clamp()  # the threshold must stay non-negative
            train_errors.append(out["errors"].detach().numpy())

        # Checkpoint selection uses the execution rule that is deployed at test time (inference=True,
        # sharpened no-trade indicator). The smooth training rule is logged separately for reference.
        valid_errors = predict(model, valid, settings, batch_size, inference=True)["errors"]
        valid_smooth = predict(model, valid, settings, batch_size, inference=False)["errors"]
        row = {"epoch": epoch + 1,
               "train_loss": loss_value(np.concatenate(train_errors), loss_type, alpha),
               "valid_loss": loss_value(valid_errors, loss_type, alpha),
               "valid_loss_smooth": loss_value(valid_smooth, loss_type, alpha),
               "threshold": no_trade.threshold.item() if no_trade is not None else np.nan,
               "seconds": time.time() - start}
        # if this epoch has the best validation loss so far, we save its parameters (and overwrite the older ones)
        saved = row["valid_loss"] < best
        if saved:
            best = row["valid_loss"]
            save_path.parent.mkdir(parents=True, exist_ok=True)
            torch.save(model.state_dict(), save_path)
            save_checkpoint_config(save_path, model, agent_cfg, settings, seed, epoch + 1, row)
        history.append(row)
        log(f"    epoch {epoch + 1:>3}  train {loss_type} {row['train_loss']:.4f}  valid {row['valid_loss']:.4f}"
            f" (smooth {row['valid_loss_smooth']:.4f})"
            f"  threshold {row['threshold']:.4f}  ({row['seconds']:.0f}s){'  *saved*' if saved else ''}")

    # And finally we load back the parameters of the best epoch, not the ones of the last epoch
    model.load_state_dict(torch.load(save_path))
    return pd.DataFrame(history)


# Here we run a strategy without training it (validation, test and backtest)
@torch.no_grad()
def predict(model, data, settings, batch_size=5000, inference=True):
    """Run a strategy on a dataset (dict of tensors or numpy arrays) without training."""
    if not isinstance(data["S"], torch.Tensor):
        data = to_tensors(data)
    model.eval()
    # we go through the paths in batches, so that we do not run out of memory, and then put the results together
    outs = [model(take(data, slice(i, i + batch_size)), settings, inference)
            for i in range(0, data["S"].shape[0], batch_size)]
    return {k: torch.cat([o[k] for o in outs]).numpy() for k in outs[0]}


# And the statistics we report in the tables
def hedging_statistics(result, alpha=0.95):
    """Performance table of a hedging strategy (same metrics as the original strategy_evaluation)."""
    err = result["errors"]
    pos = result["positions"]                                # (N, T, n_assets)
    changed = np.abs(np.diff(pos, axis=1)) > 1e-8            # rebalancing decisions after t = 0
    stats = {
        "Avg P&L": -err.mean(),  # the errors are losses, so the P&L is minus the errors
        "Std P&L": err.std(),
        f"CVaR{int(alpha * 100)}": loss_value(err, "CVaR", alpha),
        "MSE": loss_value(err, "MSE"),
        "SMSE": loss_value(err, "SMSE"),
        "Avg cost": result["costs"].mean(),
        "Rebalancing underlying %": 100 * changed[:, :, 0].mean(),
    }
    if pos.shape[2] > 1:
        stats["Rebalancing option %"] = 100 * changed[:, :, 1].mean()
    # the share of paths on which the shortfall exceeded the initial premium at some intermediate date
    stats["Tracking-error breach %"] = 100 * result["breach"].mean()
    return stats
