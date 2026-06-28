# 📊 Customer Churn Prediction System

An end-to-end Machine Learning project that predicts whether a telecom customer is likely to churn. The project includes data analysis, feature engineering, model training, evaluation, a prediction pipeline, and a Streamlit web application for real-time predictions.

---

## 🚀 Project Overview

Customer churn is one of the biggest challenges for subscription-based businesses. Acquiring a new customer is often much more expensive than retaining an existing one.

This project builds a machine learning model that predicts customer churn and helps businesses identify high-risk customers so they can take proactive retention actions.

---

## 🎯 Business Problem

Companies lose significant revenue when customers stop using their services.

This project helps answer:

- Which customers are most likely to churn?
- What factors contribute most to churn?
- How can businesses reduce customer attrition?

---

## 📂 Dataset

**Dataset:** IBM Telco Customer Churn Dataset

The dataset includes:

- Customer demographics
- Contract information
- Internet services
- Payment methods
- Monthly charges
- Total charges
- Customer Lifetime Value (CLTV)
- Churn status

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Joblib
- Streamlit

---

## 📈 Machine Learning Workflow

1. Business Understanding
2. Data Understanding
3. Exploratory Data Analysis (EDA)
4. Data Preprocessing
5. Feature Engineering
6. Model Training
7. Model Evaluation
8. Model Explainability
9. Prediction Pipeline
10. Streamlit Deployment

---

## 🤖 Models Evaluated

- Logistic Regression ✅ (Selected)
- Decision Tree
- Random Forest
- Gradient Boosting
- XGBoost

---

## 📊 Final Model Performance

| Metric | Score |
|--------|------:|
| Accuracy | **80.3%** |
| Precision | **64.9%** |
| Recall | **55.9%** |
| F1 Score | **60.0%** |
| ROC-AUC | **85.4%** |

---

## 💡 Key Business Insights

- Fiber optic customers showed a higher churn tendency.
- New customers were more likely to churn.
- Long-term contracts reduced churn significantly.
- Customers with Online Security and Tech Support were less likely to churn.
- Payment method was an important churn indicator.

---

## 📁 Project Structure

```text
Customer-Churn-Prediction-System/

├── app/
├── data/
├── images/
├── models/
├── notebooks/
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ▶️ Run the Project

Clone the repository:

```bash
git clone https://github.com/MahReeb/Customer-Churn-Prediction-System.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app/streamlit_app.py
```

---

## 📸 Screenshots

Add screenshots here after deployment:

- Dashboard
- Churn Prediction
- Confusion Matrix
- ROC Curve
- Feature Importance

---

## 🔮 Future Improvements

- Hyperparameter tuning
- Cross-validation
- SHAP explainability
- Docker deployment
- Cloud deployment (AWS/Azure/GCP)
- CI/CD pipeline

---

## 👨‍💻 Author

**Muhammad Abdullah Hameed**

Machine Learning | Data Science | Python | Power BI

---

⭐ If you found this project useful, consider giving it a star!