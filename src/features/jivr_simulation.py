"""
This is a simulation of the JIVR model: with S&P 500 paths, the IV-surface coefficients (betas) and conditional
variances h following the work done by the original authors.

Like in the original code, every simulated path starts from the state of the market on one
historical day (namely the betas, h and last innovations of that day), so that the simulated starting
points cover the whole history, comprising calm periods, 2008, COVID, etc.
The paths are simulated for all historical starting days at once in a vectorized fashion, instead of
looping over the starting days which was the approach used in the original implementation.
"""

import math

import numpy as np

from src.data.load_inputs import load_inputs
from src.features.nig_simulation import InnovationSampler, nig_cgf
from src.utils import DATA_DIR, load_config, simulation_settings

T_CONV = 0.25
C_1M = np.exp(-np.sqrt((1 / 12) / T_CONV))


# We set up a class to hold the simulation parameters and methods,
# so that we can easily run multiple simulations with different settings.
class JIVRSimulator:

    def __init__(self, inputs, settings):
        self.inputs = inputs
        self.P = inputs.P
        self.T = settings["number_days"]
        self.delta = settings["delta"]
        self.r, self.q = settings["r"], settings["q"]
        self.S0 = settings["stock_price"]
        self.lower_bound = settings["vol_lower_bound"]
        self.n_paths = settings["number_simulations"]
        self.max_price = settings["max_stock_price"]
        self.sigma_convention = settings["sigma_convention"]
        self.rng = np.random.default_rng(settings["seed"])
        self.sampler = InnovationSampler(self.P, inputs.copula)

    # Hence, we define a few methods to compute the conditional mean and variance of the betas and returns,
    # as well as the NGARCH update for the conditional variances. The subsequent parameters are all necessary for the simulation.

    def atm_1m_vol(self, betas):

        return np.maximum(betas[:, 0] + betas[:, 1] * C_1M, self.lower_bound)

    def long_run_variance(self, i):

        sigma = self.P[7, i]
        if self.sigma_convention == "original":
            return (
                sigma**2 / 252
            )  # This follows original simulation code, which we think is wrong
        return (
            sigma**2
        )  # which should be consistent with the estimation since h is annualized

    def ngarch_update(self, h, lr, eps, i):

        kappa, a, gamma = self.P[9, i], self.P[10, i], self.P[11, i]
        return lr + kappa * (h - lr) + a * h * (eps**2 - 1 - 2 * gamma * eps)

    def conditional_mean(self, b_now, b_prev):

        P = self.P
        mean = P[0, :5] + b_now @ P[1:6, :5]
        mean[:, 1] += P[6, 1] * b_prev[:, 1]
        return mean

    def return_drift(self, h_R):

        P = self.P
        z = np.sqrt(h_R * self.delta)
        lam, b_nig, g_nig = P[0, 5], P[12, 5], P[13, 5]
        return nig_cgf(-lam * z, b_nig, g_nig) - nig_cgf((1 - lam) * z, b_nig, g_nig)

    # This just wraps the initial states of the market on every historical day t >= 2: betas, h and innovations of day t.
    def initial_states(self):

        B, H, Y = self.inputs.betas, self.inputs.h, self.inputs.returns
        days = np.arange(2, len(B))
        b_now, b_prev, b_prev2 = B[days], B[days - 1], B[days - 2]
        h_now = H[days]

        eps = np.empty((len(days), 6))
        eps[:, :5] = (b_now - self.conditional_mean(b_prev, b_prev2)) / np.sqrt(
            h_now[:, :5] * self.delta
        )
        z = np.sqrt(h_now[:, 5] * self.delta)
        eps[:, 5] = (Y[days] - self.return_drift(h_now[:, 5])) / z
        return days, b_now, b_prev, h_now, eps

    # We have the inputs for the simulation, and we can now simulate the paths of the S&P 500, the betas and the conditional variances.
    def simulate(self):
        days, b_now, b_prev, h_now, eps_now = self.initial_states()
        per_day = math.ceil(
            1.15 * self.n_paths / len(days)
        )  # we oversample to account for cleaning, then sample down to n_paths
        idx = np.repeat(
            np.arange(len(days)), per_day
        )  # We repeat each day per_day times and save it as an index.
        M, T = len(idx), self.T
        print(
            f"  {M:,} paths ({per_day} per historical day, {len(days):,} days), {T} steps"
        )

        B = np.empty((M, T + 1, 5))
        H = np.empty((M, T + 1, 6))
        R = np.empty((M, T))
        B[:, 0], H[:, 0] = b_now[idx], h_now[idx]
        prev, eps = b_prev[idx], eps_now[idx]

        with np.errstate(
            invalid="ignore", over="ignore"
        ):  # We hide warnings for invalid values and overflows, since we will clean the paths later.
            for t in range(T):
                b = B[:, t]
                iv_1m = self.atm_1m_vol(b)

                # We get the conditional variances for day t+1 by ngarch updating
                h_next = np.empty((M, 6))
                h_next[:, 5] = self.ngarch_update(
                    H[:, t, 5], (self.P[8, 5] * iv_1m) ** 2, eps[:, 5], 5
                )
                h_next[:, 0] = self.ngarch_update(
                    H[:, t, 0], (self.P[8, 0] * iv_1m) ** 2, eps[:, 0], 0
                )
                for i in range(1, 5):
                    h_next[:, i] = self.ngarch_update(
                        H[:, t, i], self.long_run_variance(i), eps[:, i], i
                    )

                # Hence we get new innovations, return and betas for day t+1
                eps = self.sampler.draw(
                    M, self.rng
                )  # We draw shocks and then we innovate the betas and returns.
                R[:, t] = (
                    (self.r - self.q) * self.delta
                    + self.return_drift(h_next[:, 5])
                    + np.sqrt(h_next[:, 5] * self.delta) * eps[:, 5]
                )
                B[:, t + 1] = (
                    self.conditional_mean(b, prev)
                    + np.sqrt(h_next[:, :5] * self.delta) * eps[:, :5]
                )
                H[:, t + 1] = h_next
                prev = b

        S = self.S0 * np.exp(
            np.concatenate([np.zeros((M, 1)), np.cumsum(R, axis=1)], axis=1)
        )  # We get the stock price paths by exponentiating the cumulative returns, starting from S0.

        # This is the cleaning part: drop exploding / NaN paths (same rule as the original code but tidied up by AI), then sample
        ok = (
            np.isfinite(S).all(1)
            & np.isfinite(B).all(
                (1, 2)
            )  # here both the paths and the betas at any time step must be finite, otherwise we drop the path, that is why we have all(1,2)
            & np.isfinite(H).all((1, 2))
            & (S <= self.max_price).all(1)
        )
        keep = np.flatnonzero(
            ok
        )  # This command gives out indices of the paths that are valid and do not explode or contain NaN values. A new command discovery for me!
        print(
            f"  {len(keep):,} paths after cleaning ({100 * (1 - len(keep) / M):.2f}% dropped)"
        )
        if len(keep) < self.n_paths:
            raise RuntimeError(
                "Not enough valid paths - increase the oversampling factor"
            )
        keep = np.sort(
            self.rng.choice(keep, self.n_paths, replace=False)
        )  # We pick n_paths random paths from keep and we sort them
        start_dates = self.inputs.dates[days[idx[keep]]]
        return {
            "S": S[keep],
            "B": B[keep],
            "H": H[keep],
            "R": R[keep],
            "start_dates": np.asarray(start_dates, dtype="datetime64[D]"),
        }


# Everything in the settings that changes the simulated paths
SIMULATION_KEYS = ["number_days", "number_simulations", "seed", "sigma_convention", "delta", "r", "q",
                   "stock_price", "vol_lower_bound", "max_stock_price"]


def simulation_fingerprint(settings):
    """Short hash of the simulation settings and of the contents of the estimated input files of the
    data version, so that a cached simulation is never reused after any of its inputs changed."""
    import hashlib
    import json
    from src.data.load_inputs import FILES

    version = settings["data_version"]
    files = FILES.get(version, FILES["wrds"])
    folder = DATA_DIR / "raw" / version
    h = hashlib.sha256()
    h.update(json.dumps({k: settings[k] for k in SIMULATION_KEYS}, sort_keys=True, default=str).encode())
    for key in sorted(files):
        h.update(key.encode())
        h.update((folder / files[key]).read_bytes())
    return h.hexdigest()[:10]


def paths_file(settings):
    # File name of a cached simulation: readable summary + fingerprint of all inputs (settings and data files)
    suffix = "" if settings["sigma_convention"] == "corrected" else "_sigma_original"
    name = (
        f"jivr_paths_{settings['number_days']}d_{settings['number_simulations']}paths"
        f"_seed{settings['seed']}{suffix}_{simulation_fingerprint(settings)}.npz"
    )
    return DATA_DIR / "processed" / settings["data_version"] / name


# We create a function to run the simulation and save the data (unless we use the existing data)
def run_simulation(settings, force=False):

    version = settings["data_version"]
    path = paths_file(settings)
    if path.exists() and not force:
        print(f"  using existing simulation {path.name} ({version})")
        return dict(np.load(path))
    print(f"Simulating JIVR market - data version '{version}'")
    sim = JIVRSimulator(load_inputs(version), settings).simulate()
    path.parent.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(path, **sim)
    import json
    meta = {k: settings[k] for k in SIMULATION_KEYS} | {"data_version": version}
    path.with_suffix(".json").write_text(json.dumps(meta, indent=2, default=str), encoding="utf-8")
    print(f"  saved {path}")
    return sim


if __name__ == "__main__":
    run_simulation(
        simulation_settings(load_config("config_simulation.yml")), force=True
    )
