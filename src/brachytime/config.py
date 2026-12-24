"""Central configuration for Brachy-Time."""

from pathlib import Path


APP_NAME = "Brachy-Time"
APP_VERSION = "0.1.0"

PROJECT_DIRECTORY = Path(__file__).resolve().parents[2]

MODEL_DIRECTORY = PROJECT_DIRECTORY / "models" / "legacy"

OUTCOME_NAME = "OTT_gt_50d"
OTT_THRESHOLD_DAYS = 50
POSITIVE_CLASS = 1
