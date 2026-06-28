# 📊 Customer Churn Prediction System

![Python](https://img.shields.io/badge/Python-3.11-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-ML-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-Web%20App-red)
![License](https://img.shields.io/badge/License-MIT-green)

An end-to-end Machine Learning project that predicts customer churn using customer demographics, subscription information, billing history, and contract details. The project includes exploratory data analysis, feature engineering, model comparison, evaluation, and deployment through a Streamlit web application.

---

## 🚀 Live Demo

🌐 https://customer-churn-prediction-system-hqf6kmye2tbmn8n5mzjurn.streamlit.app/

---

# 📌 Project Overview

Customer churn is one of the biggest challenges for subscription-based businesses. Losing customers directly impacts revenue, while acquiring new customers is significantly more expensive than retaining existing ones.

This project develops a machine learning system capable of identifying customers who are likely to churn so businesses can proactively improve retention strategies.

---

# 🎯 Business Objective

The objectives of this project are to:

- Predict customer churn using Machine Learning
- Compare multiple classification algorithms
- Identify the most important churn drivers
- Generate actionable business insights
- Deploy a real-time prediction application using Streamlit

---

# 📂 Dataset

**IBM Telco Customer Churn Dataset**

Dataset includes:

- Customer demographics
- Contract information
- Internet services
- Payment methods
- Monthly Charges
- Total Charges
- Customer Lifetime Value (CLTV)
- Churn Status

---

# 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-Learn
- XGBoost
- Joblib
- Streamlit
- Git & GitHub

---

# 📈 Machine Learning Workflow

- Business Understanding
- Data Understanding
- Exploratory Data Analysis
- Data Preprocessing
- Feature Engineering
- Model Training
- Model Evaluation
- Feature Importance Analysis
- Prediction Pipeline
- Streamlit Deployment

---

# 🤖 Models Compared

| Model | Accuracy | ROC-AUC |
|--------|---------:|--------:|
| Logistic Regression | **80.3%** | **85.4%** |
| Gradient Boosting | 79.8% | 85.2% |
| Random Forest | 79.7% | 84.3% |
| XGBoost | 79.8% | 84.2% |
| Decision Tree | 72.6% | 65.2% |

✅ **Selected Model:** Logistic Regression

---

# 📊 Model Performance

| Metric | Score |
|---------|-------:|
| Accuracy | **80.3%** |
| Precision | **64.9%** |
| Recall | **55.9%** |
| F1 Score | **60.0%** |
| ROC-AUC | **85.4%** |

---

# 📷 Application Dashboard

## Dashboard

![Dashboard](images/dashboard.png)

---

## Prediction Result

![Prediction Result](images/prediction_result.png)

---

# 📊 Exploratory Data Analysis

## Churn Distribution

![Churn Distribution](images/churn_distribution.png)

---

## Contract Type vs Churn

![Contract Type vs Churn](images/contract_type_vs_churn.png)

---

## Monthly Charges vs Churn

![Monthly Charges vs Churn](images/monthly_charges_vs_churn.png)

---

## Payment Method vs Churn

![Payment Method vs Churn](images/payment_method_vs_churn.png)

---

## Internet Service vs Churn

![Internet Service vs Churn](images/internet_service_vs_churn.png)

---

## Gender vs Churn

![Gender vs Churn](images/gender_vs_churn.png)

---

## Senior Citizen vs Churn

![Senior Citizen vs Churn](images/senior_citizen_vs_churn.png)

---

## Tenure vs Churn

![Tenure vs Churn](images/tenure_vs_churn.png)

---

## Correlation Heatmap

![Correlation Heatmap](images/correlation_heatmap.png)

---

# 📈 Model Evaluation

## Confusion Matrix

![Confusion Matrix](images/confusion_matrix.png)

---

## ROC Curve

![ROC Curve](images/roc_curve.png)

---

## Top 20 Feature Importance

![Top Features](images/top20_churn_drivers.png)

---

# 💡 Key Business Insights

- Fiber Optic customers have a higher probability of churn.
- Month-to-month contracts are associated with increased churn.
- Customers with longer tenure are less likely to leave.
- Technical Support and Online Security reduce churn risk.
- Payment method influences customer retention.

---

# 📁 Project Structure

```text
Customer-Churn-Prediction-System/
│
├── app/
│   ├── streamlit_app.py
│   ├── predict.py
│   ├── preprocess.py
│   └── config.py
│
├── data/
│   ├── raw/
│   └── processed/
│
├── images/
│
├── models/
│
├── notebooks/
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

# ▶️ Installation

Clone the repository

```bash
git clone https://github.com/MahReeb/Customer-Churn-Prediction-System.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app/streamlit_app.py
```

---

# 🔮 Future Improvements

- Hyperparameter Optimization
- Cross Validation
- SHAP Explainability
- Docker Deployment
- AWS / Azure Deployment
- CI/CD Pipeline
- REST API using FastAPI

---

# 👨‍💻 Author

**Muhammad Abdullah Hameed**

Machine Learning • Data Science • Python • Power BI

GitHub: https://github.com/MahReeb

LinkedIn: https://linkedin.com/in/muhammadabdullahhameed/

---

⭐ If you found this project useful, please consider giving it a ⭐ on GitHub.