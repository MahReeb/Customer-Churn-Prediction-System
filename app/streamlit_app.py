import streamlit as st
import pandas as pd

from predict import predict_customer
from config import APP_TITLE, APP_DESCRIPTION

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

st.title(APP_TITLE)
st.write(APP_DESCRIPTION)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "churn_feature_engineered.csv"
from config import DATA_PATH
df = pd.read_csv(DATA_PATH)

st.sidebar.header("Customer Information")

gender = st.sidebar.selectbox(
    "Gender",
    ["Male", "Female"]
)

senior = st.sidebar.selectbox(
    "Senior Citizen",
    ["Yes", "No"]
)

partner = st.sidebar.selectbox(
    "Partner",
    ["Yes", "No"]
)

dependents = st.sidebar.selectbox(
    "Dependents",
    ["Yes", "No"]
)

tenure = st.sidebar.slider(
    "Tenure Months",
    0,
    72,
    12
)

monthly = st.sidebar.slider(
    "Monthly Charges",
    0.0,
    120.0,
    70.0
)

total = st.sidebar.number_input(
    "Total Charges",
    value=1500.0
)

cltv = st.sidebar.number_input(
    "CLTV",
    value=4500
)

contract = st.sidebar.selectbox(
    "Contract",
    [
        "Month-to-month",
        "One year",
        "Two year"
    ]
)

internet = st.sidebar.selectbox(
    "Internet Service",
    [
        "DSL",
        "Fiber optic",
        "No"
    ]
)

payment = st.sidebar.selectbox(
    "Payment Method",
    [
        "Electronic check",
        "Mailed check",
        "Bank transfer (automatic)",
        "Credit card (automatic)"
    ]
)

if st.button("Predict Churn"):
    customer = {
        "Gender": gender,
        "Senior Citizen": senior,
        "Partner": partner,
        "Dependents": dependents,
        "Tenure Months": tenure,
        "Phone Service": "Yes",
        "Multiple Lines": "No",
        "Internet Service": internet,
        "Online Security": "No",
        "Online Backup": "Yes",
        "Device Protection": "No",
        "Tech Support": "No",
        "Streaming TV": "Yes",
        "Streaming Movies": "Yes",
        "Contract": contract,
        "Paperless Billing": "Yes",
        "Payment Method": payment,
        "Monthly Charges": monthly,
        "Total Charges": total,
        "CLTV": cltv
    }

    prediction, probability = predict_customer(
        customer,
        df
    )

    st.divider()

    st.subheader("Prediction Result")

    st.metric(
        "Churn Probability",
        f"{probability:.2%}"
    )

    if prediction == 1:
        st.error("⚠️ Customer is likely to churn.")
    else:
        st.success("✅ Customer is not likely to churn.")

    if probability >= 0.80:
        st.error("🔴 High Risk")

    elif probability >= 0.50:
        st.warning("🟡 Medium Risk")

    else:
        st.success("🟢 Low Risk")

    st.subheader("Business Recommendation")

    if probability >= 0.80:
        st.write("""
        - Contact the customer immediately.
        - Offer a loyalty discount.
        - Assign a customer success representative.
        """)

    elif probability >= 0.50:
        st.write("""
        - Send a promotional offer.
        - Monitor customer engagement.
        - Recommend additional services.
        """)

    else:
        st.write("""
        - Continue regular engagement.
        - Maintain customer satisfaction.
        """)