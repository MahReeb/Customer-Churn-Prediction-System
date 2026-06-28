"""
Prediction functions for Customer Churn Prediction System
"""

import joblib
import pandas as pd

from preprocess import preprocess_customer
from config import MODEL_PATH, SCALER_PATH


def load_model():
    """
    Load the trained model and scaler.
    """
    model = joblib.load(MODEL_PATH)
    scaler = joblib.load(SCALER_PATH)

    return model, scaler


def predict_customer(customer, reference_df):
    """
    Predict churn for a single customer.

    Parameters
    ----------
    customer : dict
        Customer information entered by the user.

    reference_df : pandas.DataFrame
        Feature-engineered dataset.

    Returns
    -------
    prediction : int
        0 = No Churn
        1 = Churn

    probability : float
        Probability of churn.
    """

    model, scaler = load_model()

    # Create customer dataframe
    customer_df = preprocess_customer(
        customer,
        reference_df
    )

    # Training feature columns
    X = reference_df.drop(columns=["Churn Value"])

    X = pd.get_dummies(
        X,
        drop_first=True
    )

    feature_names = X.columns

    # Encode customer
    customer_df = pd.get_dummies(
        customer_df,
        drop_first=True
    )

    # Match columns
    customer_df = customer_df.reindex(
        columns=feature_names,
        fill_value=0
    )

    # Scale
    customer_scaled = scaler.transform(
        customer_df
    )

    # Predict
    prediction = model.predict(
        customer_scaled
    )[0]

    probability = model.predict_proba(
        customer_scaled
    )[0][1]

    return prediction, probability