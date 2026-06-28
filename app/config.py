"""
Configuration file for the Customer Churn Prediction System.
"""

# Risk thresholds
HIGH_RISK_THRESHOLD = 0.80
MEDIUM_RISK_THRESHOLD = 0.50

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "churn_model.pkl"
SCALER_PATH = BASE_DIR / "models" / "scaler.pkl"
DATA_PATH = BASE_DIR / "data" / "processed" / "churn_feature_engineered.csv"

# Application title
APP_TITLE = "📊 Customer Churn Prediction System"

# Application description
APP_DESCRIPTION = (
    "Predict whether a telecom customer is likely to churn "
    "using a trained Machine Learning model."
)