# src/config.py

import os

# Root of the project
ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

# Data paths
DATA_DIR        = os.path.join(ROOT_DIR, "data")
RAW_DATA_PATH   = os.path.join(DATA_DIR, "diabetes_binary_5050split_health_indicators_BRFSS2015.csv")  # ← added .csv

# Output paths
MODELS_DIR      = os.path.join(ROOT_DIR, "models")
FIGURES_DIR     = os.path.join(ROOT_DIR, "figures")