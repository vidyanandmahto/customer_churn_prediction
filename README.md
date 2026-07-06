# 📊 Customer Churn Prediction Using Machine Learning

## 📌 Project Overview

Customer churn refers to customers who stop using a company's services. Predicting churn helps businesses identify customers who are likely to leave so that appropriate retention strategies can be implemented.

This project uses Machine Learning to predict whether a telecom customer is likely to churn based on customer demographics, service usage, contract details, and billing information.

The model is deployed using **Flask**, allowing users to enter customer information through a web interface and receive real-time predictions.

---

## 🚀 Features

- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Label Encoding of Categorical Features
- Feature Scaling using StandardScaler
- Model Training using Multiple Algorithms
- Model Comparison
- Logistic Regression selected as the best model
- Flask Web Application
- Real-time Customer Churn Prediction

---

## 📂 Dataset

**Dataset Name:** Telco Customer Churn Dataset

The dataset contains customer information such as:

- Gender
- Senior Citizen
- Partner
- Dependents
- Tenure
- Phone Service
- Multiple Lines
- Internet Service
- Online Security
- Online Backup
- Device Protection
- Tech Support
- Streaming TV
- Streaming Movies
- Contract Type
- Paperless Billing
- Payment Method
- Monthly Charges
- Total Charges

**Target Variable**

- Churn (Yes / No)

---

## 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Flask
- Joblib
- HTML
- CSS

---

## 🤖 Machine Learning Models Used

Three machine learning models were trained and evaluated:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

After evaluation, **Logistic Regression** achieved the best performance and was selected for deployment.

---

## 📈 Model Performance

| Model | Accuracy |
|--------|----------|
| Logistic Regression | **81.55%** |
| Decision Tree | 72.46% |
| Random Forest | 79.77% |

### Logistic Regression Metrics

- Accuracy : **81.55%**
- Precision : **67.71%**
- Recall : **57.91%**
- F1 Score : **62.43%**

---

## 📁 Project Structure

```
Customer_Churn_Prediction/
│
├── app.py
├── requirements.txt
├── model.lb
├── encoder.lb
├── scaler.lb
├── features.lb
│
├── templates/
│      └── index.html
│
├── static/
│      └── style.css
│
├── data/
│      └── Telco-Customer-Churn.csv
│
└── Customer_Churn_Prediction.ipynb
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/customer-churn-prediction.git
```

Move into the project directory

```bash
cd customer-churn-prediction
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the Flask application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## 📷 Application Preview

The web application allows users to:

- Enter customer information
- Predict whether a customer is likely to churn
- Display prediction results instantly

*(Add screenshots here after uploading them.)*

---

## 📌 Future Improvements

- Add Prediction Probability
- Deploy using Render or Railway
- Improve UI using Bootstrap
- Add Feature Importance Visualization
- Integrate Database for Prediction History

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Label Encoding
- Feature Scaling
- Model Training
- Model Evaluation
- Model Deployment using Flask
- Building an End-to-End Machine Learning Project

---

## 👨‍💻 Author

**Vidyanand Mahto**

Engineering Student | AI & Data Science Enthusiast

GitHub: https://github.com/vidyanandmahto

LinkedIn: https://www.linkedin.com/in/vidyanand-mahto-b9a283301/

---

## ⭐ If you found this project helpful, consider giving it a star!