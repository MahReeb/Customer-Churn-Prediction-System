"""
Preprocessing functions for Customer Churn Prediction System
"""

import pandas as pd


def preprocess_customer(customer, reference_df):
    """
    Preprocess a single customer record so it matches the
    training dataset used by the machine learning model.

    Parameters
    ----------
    customer : dict
        Customer information entered by the user.

    reference_df : pandas.DataFrame
        Feature-engineered dataset used during training.

    Returns
    -------
    pandas.DataFrame
        Processed customer ready for scaling and prediction.
    """

    # Convert dictionary to DataFrame
    customer_df = pd.DataFrame([customer])

    # ----------------------------
    # Feature Engineering
    # ----------------------------

    customer_df["CLTV_per_Month"] = (
        customer_df["CLTV"]
        / (customer_df["Tenure Months"] + 1)
    )

    customer_df["High_Value_Customer"] = (
        customer_df["CLTV"]
        > reference_df["CLTV"].median()
    ).astype(int)

    customer_df["Charge_Group"] = pd.cut(
        customer_df["Monthly Charges"],
        bins=[0, 35, 70, 120],
        labels=["Low", "Medium", "High"]
    )

    customer_df["Tenure_Group"] = pd.cut(
        customer_df["Tenure Months"],
        bins=[0, 12, 24, 48, 72],
        labels=[
            "New",
            "Developing",
            "Established",
            "Loyal"
        ]
    )

    risk_map = {
        "Month-to-month": "High",
        "One year": "Medium",
        "Two year": "Low"
    }

    customer_df["Contract_Risk"] = (
        customer_df["Contract"].map(risk_map)
    )

    service_cols = [
        "Phone Service",
        "Online Security",
        "Online Backup",
        "Device Protection",
        "Tech Support",
        "Streaming TV",
        "Streaming Movies"
    ]

    customer_df["Service_Count"] = (
        customer_df[service_cols]
        .eq("Yes")
        .sum(axis=1)
    )

    customer_df["Spend_Per_Month"] = (
        customer_df["Total Charges"]
        / (customer_df["Tenure Months"] + 1)
    )

    return customer_df