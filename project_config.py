"""Shared path configuration for the Explainable CNN-LSTM IDS project.

Google Colab default:
    /content/drive/MyDrive/Explainable_CNN_LSTM_IDS

For another environment, set IDS_PROJECT_ROOT to the location of the
project's data/artifacts directory before importing this module.
"""

import os
from pathlib import Path

DEFAULT_PROJECT_ROOT = Path(
    "/content/drive/MyDrive/Explainable_CNN_LSTM_IDS"
)

PROJECT_ROOT = Path(
    os.environ.get("IDS_PROJECT_ROOT", str(DEFAULT_PROJECT_ROOT))
).expanduser().resolve()

DATASETS_DIR = PROJECT_ROOT / "datasets"
PROCESSED_DIR = PROJECT_ROOT / "processed"
MODELS_DIR = PROJECT_ROOT / "models"
RESULTS_DIR = PROJECT_ROOT / "results"

# This module deliberately does not create directories or mount Google Drive.
# Mount Drive explicitly in a Colab notebook before using these paths.
