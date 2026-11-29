# We then run step 2b, which is the delta-gamma benchmark. We want to optimize the no-trade threshold of the practitioner
# delta-gamma hedge (cfgs/config_delta_gamma.yml) and evaluate it on the test paths.


import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.models.experiment import HedgingExperiment
from src.utils import load_config, simulation_settings

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", help="original, wrds or wrds_<tag>")
    ap.add_argument("--agent-config", default="config_delta_gamma.yml")
    args = ap.parse_args()

    settings = simulation_settings(load_config("config_simulation.yml"))
    version = args.version or settings["data_version"]
    agent_cfg = load_config(args.agent_config)["agent"]

    experiment = HedgingExperiment(version, agent_cfg, settings)
    table = experiment.run(train_deep_agent=False)
    print(
        "\nTest-set performance:\n",
        table.drop(columns=["problem", "test_paths"]).round(4).to_string(),
    )
    print(f"\nResults saved in {experiment.result_dir}")
