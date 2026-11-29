"""
Here one hedging experiment = one data version x one hedging problem.
We simulate (or reuse) the JIVR market, build the datasets, fit the strategies, evaluate them on
the test paths and save everything under models/ and data/results/.
"""
import numpy as np
import pandas as pd

from src.data.dataset_builder import build_dataset, split_dataset
from src.features.jivr_simulation import run_simulation
from src.models.deep_agent import DeepHedgingAgent, no_iv_feature_idx
from src.models.delta_gamma import DeltaGammaNoTrade
from src.models.training import hedging_statistics, predict, train_model
from src.utils import DATA_DIR, MODELS_DIR, problem_name

# The names we use for the agent without the surface inputs, both in the tables and for its saved weights
NO_IV_AGENT = "Deep RL agent (no IV)"     # surface-ablated agent (pipeline/run_ablation.py)
NO_IV_FILE = "deep_agent_no_iv.pt"


# We put the whole experiment in one class, so that every pipeline can reuse the same steps
class HedgingExperiment:

    def __init__(self, version, agent_cfg, settings, log=print, tag=""):
        """tag: suffix of the model / result folders for variants of the same problem
        (e.g. "__tcO0.5" for strategies trained with a 0.5% option cost)."""
        self.version = version
        self.cfg = agent_cfg
        self.settings = dict(settings, data_version=version)
        # market constants of another underlying (e.g. the SMI's r and q), see version_overrides in config_simulation.yml
        self.settings.update((settings.get("version_overrides") or {}).get(version, {}))
        self.problem = problem_name(agent_cfg)
        self.log = log
        # each version and problem gets its own folders, so the different runs never overwrite each other
        self.model_dir = MODELS_DIR / version / (self.problem + tag)
        self.result_dir = DATA_DIR / "results" / version / (self.problem + tag)
        self.result_dir.mkdir(parents=True, exist_ok=True)
        self.models, self.results, self.histories = {}, {}, {}

    # ------------------------------------------------------------------ data
    # First we get the simulated paths and turn them into the train / valid / test datasets
    def prepare_data(self):
        paths = run_simulation(self.settings)  # this reuses the saved simulation if it already exists
        data = build_dataset(paths, self.cfg, self.settings, self.cfg.get("gamma_floor", 0.001))
        self.feature_names = data["feature_names"]
        self.splits = split_dataset(data, self.settings["split"])
        n = {k: len(v["S"]) for k, v in self.splits.items()}
        self.log(f"  [{self.version}] {self.problem}: train {n['train']:,} / valid {n['valid']:,} / test {n['test']:,} paths")
        return self.splits

    # The number of hedging assets: the underlying plus one per hedging option
    @property
    def n_assets(self):
        return 1 + len(self.cfg["hedging_instruments_maturity"])

    # ------------------------------------------------------------------ strategies
    # The simplest benchmark: the Greek hedge rebalanced every day
    def benchmarks(self):
        """Delta(-gamma) hedge rebalanced every day - nothing to train."""
        name = "Delta-gamma (daily)" if self.n_assets > 1 else "Delta (daily)"
        self.models[name] = DeltaGammaNoTrade(use_no_trade=False)

    # We fix the seed before building a strategy, so that we can reproduce it exactly
    @staticmethod
    def init_seed(seed=0):
        """Seed torch before a strategy is constructed, so that its initial weights are reproducible.
        Same protocol as pipeline/run_seeds.py: initial weights from 1000 + seed, batch order from seed."""
        import torch
        torch.manual_seed(1000 + seed)

    # Then the second benchmark: the same Greek hedge, but with a no-trade region
    def fit_delta_gamma(self):
        """No-trade benchmark, threshold_selection in the agent config:
          "grid"     : chosen on the validation paths over a refined grid, with the deployed (sharp)
                       execution rule, then frozen (with sharpness 1000 the gradient w.r.t. the threshold
                       vanishes outside a narrow band, so gradient descent is not evidence of optimality);
          "fixed"    : the reference value initial_threshold (2.7 for delta-gamma), frozen; the validation
                       grid is still computed and saved as a diagnostic, but not used. The grid optimum of the
                       delta-gamma hedge (about 3.3) lies just below the size of the initial hedge trade on
                       simulated paths, but above it for 27% of the 2023-2025 straddles, which are then never
                       hedged; the reference value is robust to this;
          "gradient" : the original procedure (Adam on the smooth rule, as in Francois et al. 2025).
        Test paths are never used."""
        name = "Delta-gamma no-trade" if self.n_assets > 1 else "Delta no-trade"
        start = self.cfg.get("initial_threshold", 2.7) if self.n_assets > 1 else 0.001
        self.init_seed(0)
        model = DeltaGammaNoTrade(start, self.cfg.get("sharpness", 1000.0))
        path = self.model_dir / "delta_gamma_no_trade.pt"
        # we split cases according to how the threshold is chosen in the config
        if self.cfg.get("threshold_selection", "grid") == "gradient":
            self.log(f"  [{self.version}] training {name} threshold (gradient)")
            self.histories[name] = train_model(model, self.splits, self.cfg, self.settings, path, log=self.log)
        elif self.cfg.get("threshold_selection", "grid") == "fixed":
            self.log(f"  [{self.version}] {name} threshold fixed at {start} (validation grid as diagnostic)")
            self.histories[name] = self.select_threshold(model, path, fixed=start)
        else:
            self.log(f"  [{self.version}] selecting {name} threshold on a validation grid")
            self.histories[name] = self.select_threshold(model, path)
        self.models[name] = model

    # These are the thresholds we try on the validation paths
    def threshold_candidates(self, n_coarse=41):
        """Coarse grid: 0, quantiles of the proposed daily change of the daily-rebalanced hedge (which sets
        the natural scale of the threshold), the configured start and, with hedging options, the grid of
        the earlier diagnostic (run_ablation.py --grid)."""
        dg = self.splits["valid"]["dg_positions"]
        change = np.abs(np.diff(dg, axis=1)).sum(axis=2).ravel()  # how much the daily hedge trades each day
        grid = {0.0, float(self.cfg.get("initial_threshold", 2.7) if self.n_assets > 1 else 0.001)}
        grid |= set(np.quantile(change, np.linspace(0, 0.995, n_coarse)).astype(float))
        if self.n_assets > 1:
            grid |= {0.25, 0.5, 1.0, 1.5, 2.0, 2.5, 2.7, 3.0, 3.5, 4.0, 5.0, 7.5, 10.0}
        return np.array(sorted(grid))  # we use a set so that the duplicates disappear, then we sort it

    # And here we actually pick (or fix) the threshold: first a coarse grid, then a finer one around the best value
    def select_threshold(self, model, path, n_fine=21, fixed=None):
        import json
        import torch
        from src.utils import loss_value
        loss_type, alpha = self.cfg["loss_type"], self.cfg["riskaversion"]

        # the validation loss of the benchmark for a given threshold c
        def valid_loss(c):
            with torch.no_grad():
                model.no_trade.threshold.fill_(float(c))
            e = predict(model, self.splits["valid"], self.settings, inference=True)["errors"]
            return loss_value(e, loss_type, alpha)

        rows = [{"stage": "coarse", "threshold": c, "valid_loss": valid_loss(c)} for c in self.threshold_candidates()]
        coarse = pd.DataFrame(rows)
        # we zoom in between the two neighbours of the best coarse value
        i = int(coarse.valid_loss.idxmin())
        lo = coarse.threshold.iloc[max(i - 1, 0)]
        hi = coarse.threshold.iloc[min(i + 1, len(coarse) - 1)]
        rows += [{"stage": "fine", "threshold": c, "valid_loss": valid_loss(c)} for c in np.linspace(lo, hi, n_fine)]
        hist = pd.DataFrame(rows)
        best = hist.loc[hist.valid_loss.idxmin()]
        # if the threshold is fixed we keep the reference value, otherwise the grid optimum
        chosen = float(best.threshold) if fixed is None else float(fixed)
        chosen_loss = float(best.valid_loss) if fixed is None else valid_loss(chosen)
        hist["selected"] = np.isclose(hist.threshold, chosen) if fixed is None else False
        if fixed is not None:
            hist = pd.concat([hist, pd.DataFrame([{"stage": "fixed", "threshold": chosen,
                                                   "valid_loss": chosen_loss, "selected": True}])], ignore_index=True)
        with torch.no_grad():
            model.no_trade.threshold.fill_(chosen)
        model.no_trade.threshold.requires_grad_(False)          # frozen before any test evaluation
        self.log(f"    threshold {chosen:.4f}  valid {loss_type} {chosen_loss:.4f}"
                 f"  (grid optimum {best.threshold:.4f}, valid {best.valid_loss:.4f}; {len(hist)} points)")
        # We save the benchmark together with a small json that says how the threshold was chosen
        path.parent.mkdir(parents=True, exist_ok=True)
        torch.save(model.state_dict(), path)
        from src.models.training import checkpoint_config
        meta = checkpoint_config(model, self.cfg, self.settings, 0)
        meta |= {"selection_rule": ("validation grid, inference=True; frozen before test" if fixed is None
                                    else "fixed reference value; validation grid computed as a diagnostic only"),
                 "threshold": chosen, "valid_loss": chosen_loss,
                 "grid_optimum": float(best.threshold), "grid_optimum_valid_loss": float(best.valid_loss)}
        path.with_suffix(".json").write_text(json.dumps(meta, indent=2, default=str), encoding="utf-8")
        return hist

    # We build a new, untrained deep agent with the settings of the config
    def _new_agent(self, n_features, no_iv=False):
        return DeepHedgingAgent(n_features=n_features, n_assets=self.n_assets,
                                nbs_units=self.cfg["nbs_units"], dropout=self.cfg["dropout_par"],
                                network=self.cfg["network"], apply_dropout=self.cfg.get("apply_dropout", False),
                                initial_threshold=self.cfg.get("agent_initial_threshold", 0.001),
                                sharpness=self.cfg.get("sharpness", 1000.0),
                                # without IV the agent only sees the features that are not betas or h
                                feature_idx=no_iv_feature_idx(n_features) if no_iv else None)

    # Now onto the training of the deep agent itself
    def fit_deep_agent(self, no_iv=False):
        """We train the deep agent; no_iv=True trains the surface-ablated agent (no beta_i, h_i inputs)."""
        name = NO_IV_AGENT if no_iv else "Deep RL agent"
        self.log(f"  [{self.version}] training {name} ({self.cfg['network']}, {self.cfg['loss_type']})")
        self.init_seed(0)  # this is what we call "seed 0" in the seed sweeps
        model = self._new_agent(self.splits["train"]["features"].shape[2], no_iv)
        self.histories[name] = train_model(model, self.splits, self.cfg, self.settings,
                                           self.model_dir / (NO_IV_FILE if no_iv else "deep_agent.pt"), log=self.log)
        self.models[name] = model

    # ------------------------------------------------------------------ evaluation
    # We evaluate every strategy on the same test paths and save the results
    def evaluate(self, test=None, label=None):
        """Performance of every fitted strategy on test paths (default: this experiment's test set)."""
        test = self.splits["test"] if test is None else test
        rows, errors = [], {}
        for name, model in self.models.items():
            out = predict(model, test, self.settings, inference=True)
            stats = hedging_statistics(out, self.cfg["riskaversion"])
            rows.append({"data_version": self.version, "problem": self.problem, "strategy": name,
                         "test_paths": label or self.version, **stats})
            errors[name] = out["errors"]
        table = pd.DataFrame(rows)
        # we only save to disk when we evaluate on our own test set (a label means test paths of another simulator)
        if label is None:
            self.results = {"table": table, "errors": errors}
            table.to_csv(self.result_dir / "test_metrics.csv", index=False)
            np.savez_compressed(self.result_dir / "test_hedging_errors.npz", **errors)
            for name, hist in self.histories.items():
                if len(hist):
                    hist.to_csv(self.result_dir / f"history_{name.replace(' ', '_')}.csv", index=False)
        return table

    # A quick check of whether this experiment was already trained
    def models_exist(self):
        return (self.model_dir / "deep_agent.pt").exists() and (self.model_dir / "delta_gamma_no_trade.pt").exists()

    # Here we just load the saved strategies, so we do not need to retrain anything
    def load_trained(self):
        """Re-load the strategies saved by a previous run (no data or training needed)."""
        import torch
        self.benchmarks()
        n_features = 16 + (self.n_assets - 1)  # 16 features, plus the price of each hedging option
        nt = "Delta-gamma no-trade" if self.n_assets > 1 else "Delta no-trade"
        dg = DeltaGammaNoTrade(self.cfg.get("initial_threshold", 2.7), self.cfg.get("sharpness", 1000.0))
        dg.load_state_dict(torch.load(self.model_dir / "delta_gamma_no_trade.pt"))
        agent = self._new_agent(n_features)
        agent.load_state_dict(torch.load(self.model_dir / "deep_agent.pt"))
        self.models[nt], self.models["Deep RL agent"] = dg, agent
        if (self.model_dir / NO_IV_FILE).exists():          # surface-ablated agent, if it was trained
            ablated = self._new_agent(n_features, no_iv=True)
            ablated.load_state_dict(torch.load(self.model_dir / NO_IV_FILE))
            self.models[NO_IV_AGENT] = ablated
        return self.models

    # And finally the whole experiment in one go: data, benchmarks, deep agent and evaluation
    def run(self, train_deep_agent=True):
        self.prepare_data()
        self.benchmarks()
        self.fit_delta_gamma()
        if train_deep_agent:
            self.fit_deep_agent()
        return self.evaluate()
