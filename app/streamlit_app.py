import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Customer Churn Prediction System")

st.write(
    "Predict whether a telecom customer is likely to churn."
)

model = joblib.load("../models/churn_model.pkl")

scaler = joblib.load("../models/scaler.pkl")

df = pd.read_csv(
    "../data/processed/churn_feature_engineered.csv"
)

X = df.drop(columns=["Churn Value"])

X = pd.get_dummies(
    X,
    drop_first=True
)

feature_names = X.columns

gender = st.sidebar.selectbox(
    "Gender",
    ["Male","Female"]
)

senior = st.sidebar.selectbox(
    "Senior Citizen",
    ["Yes","No"]
)

partner = st.sidebar.selectbox(
    "Partner",
    ["Yes","No"]
)

dependents = st.sidebar.selectbox(
    "Dependents",
    ["Yes","No"]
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
    150.0,
    70.0
)

total = st.sidebar.number_input(
    "Total Charges",
    0.0,
    10000.0,
    1500.0
)

cltv = st.sidebar.number_input(
    "CLTV",
    0,
    10000,
    4500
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
        "Fiber optic",
        "DSL",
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

if st.button("Predict"):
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

    customer_df = pd.DataFrame([customer])
    
    customer_df["CLTV_per_Month"] = (
        customer_df["CLTV"] /
        (customer_df["Tenure Months"] + 1)
    )

    customer_df["High_Value_Customer"] = (
        customer_df["CLTV"] > df["CLTV"].median()
    ).astype(int)

    customer_df["Charge_Group"] = pd.cut(
        customer_df["Monthly Charges"],
        bins=[0,35,70,120],
        labels=["Low","Medium","High"]
    )

    customer_df["Tenure_Group"] = pd.cut(
        customer_df["Tenure Months"],
        bins=[0,12,24,48,72],
        labels=[
            "New",
            "Developing",
            "Established",
            "Loyal"
        ]
    )

    risk_map = {
        "Month-to-month":"High",
        "One year":"Medium",
        "Two year":"Low"
    }

    customer_df["Contract_Risk"] = (
        customer_df["Contract"]
        .map(risk_map)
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
        customer_df["Total Charges"] /
        (customer_df["Tenure Months"] + 1)
    )

    customer_df = pd.get_dummies(
        customer_df,
        drop_first=True
    )

    customer_df = customer_df.reindex(
        columns=feature_names,
        fill_value=0
    )

    customer_scaled = scaler.transform(
        customer_df
    )
    
    prediction = model.predict(
        customer_scaled
    )
    
    probability = model.predict_proba(
        customer_scaled
    )[0][1]
    
    st.subheader("Prediction Result")
    
    st.metric(
        "Churn Probability",
        f"{probability:.2%}"
    )
    
    if prediction[0] == 1:
        st.error("Customer is likely to churn.")
    
    else:
        st.success("Customer is not likely to churn.")
    
    st.subheader("Recommended Action")
    
    if probability >= 0.80:
    
        st.write("""
    - Contact customer immediately
    - Offer loyalty discount
    - Assign customer success manager
    """)
    
    elif probability >= 0.50:
    
        st.write("""
    - Send promotional offer
    - Monitor customer engagement
    """)
    
    else:
    
        st.write("""
    - Continue regular engagement
    - Maintain customer satisfaction
    """)