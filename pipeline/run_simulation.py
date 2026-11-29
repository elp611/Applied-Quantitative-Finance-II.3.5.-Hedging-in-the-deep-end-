# The first step: running the simulation of the JIVR market (S&P 500 paths, IV-surface betas, conditional variances).

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.features.jivr_simulation import run_simulation
from src.utils import load_config, simulation_settings

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--version",
        help="original, wrds or wrds_<tag> (overrides data_version of the config)",
    )
    ap.add_argument(
        "--force", action="store_true", help="simulate again even if the file exists"
    )
    args = ap.parse_args()

    settings = simulation_settings(load_config("config_simulation.yml"))
    if args.version:
        settings["data_version"] = args.version
    run_simulation(settings, force=args.force)
