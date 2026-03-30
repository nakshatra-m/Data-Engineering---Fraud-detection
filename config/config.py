"""
Configuration file for the fraud detection pipeline
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "data"
SRC_DIR = PROJECT_ROOT / "src"
MODELS_DIR = PROJECT_ROOT / "models"
REPORTS_DIR = PROJECT_ROOT / "reports"

# Create directories if they don't exist
MODELS_DIR.mkdir(exist_ok=True)
REPORTS_DIR.mkdir(exist_ok=True)

# Data configuration
RAW_DATA_PATH = DATA_DIR / "credit_card_fraud_10k.csv"
PROCESSED_DATA_PATH = DATA_DIR / "processed_data.csv"

# Model configuration
MODEL_PATH = MODELS_DIR / "fraud_model.pkl"
SCALER_PATH = MODELS_DIR / "scaler.pkl"

# Feature configuration
NUMERICAL_FEATURES = [
    'amount',
    'transaction_hour',
    'device_trust_score',
    'velocity_last_24h',
    'cardholder_age'
]

CATEGORICAL_FEATURES = [
    'merchant_category',
    'foreign_transaction',
    'location_mismatch'
]

TARGET = 'is_fraud'

# Model hyperparameters
TEST_SIZE = 0.2
RANDOM_STATE = 42
TRAIN_TEST_SPLIT_RANDOM_STATE = 42

# Fraud detection thresholds
FRAUD_PROBABILITY_THRESHOLD = 0.5

# Logging configuration
LOG_LEVEL = "INFO"
