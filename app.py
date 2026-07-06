# ============================================
# Import Required Libraries
# ============================================

from flask import Flask, render_template, request
import joblib
import pandas as pd


# ============================================
# Create Flask App
# ============================================

app = Flask(__name__)


# ============================================
# Load Saved Files
# ============================================

model = joblib.load("model.lb")
encoder = joblib.load("encoder.lb")
scaler = joblib.load("scaler.lb")
feature_names = joblib.load("features.lb")


# ============================================
# Home Page
# ============================================

@app.route("/")
def home():
    return render_template("index.html")


# ============================================
# Prediction Route
# ============================================

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # ===============================
        # Get Data From Form
        # ===============================

        data = {
            "gender": request.form["gender"],
            "SeniorCitizen": int(request.form["SeniorCitizen"]),
            "Partner": request.form["Partner"],
            "Dependents": request.form["Dependents"],
            "tenure": int(request.form["tenure"]),
            "PhoneService": request.form["PhoneService"],
            "MultipleLines": request.form["MultipleLines"],
            "InternetService": request.form["InternetService"],
            "OnlineSecurity": request.form["OnlineSecurity"],
            "OnlineBackup": request.form["OnlineBackup"],
            "DeviceProtection": request.form["DeviceProtection"],
            "TechSupport": request.form["TechSupport"],
            "StreamingTV": request.form["StreamingTV"],
            "StreamingMovies": request.form["StreamingMovies"],
            "Contract": request.form["Contract"],
            "PaperlessBilling": request.form["PaperlessBilling"],
            "PaymentMethod": request.form["PaymentMethod"],
            "MonthlyCharges": float(request.form["MonthlyCharges"]),
            "TotalCharges": float(request.form["TotalCharges"])
        }

        # ===============================
        # Convert Dictionary to DataFrame
        # ===============================

        df = pd.DataFrame([data])

        # ===============================
        # Apply Label Encoding
        # ===============================

        categorical_columns = encoder.keys()

        for col in categorical_columns:
            if col != "Churn":
                df[col] = encoder[col].transform(df[col])

        # ===============================
        # Arrange Columns
        # ===============================

        df = df[feature_names]

        # ===============================
        # Scale Features
        # ===============================

        scaled_data = scaler.transform(df)

        # ===============================
        # Prediction
        # ===============================

        prediction = model.predict(scaled_data)[0]

        # ===============================
        # Result
        # ===============================

        if prediction == 1:
            result = "Customer is likely to Churn."
        else:
            result = "Customer is likely to Stay."

        return render_template("index.html", prediction_text=result)

    except Exception as e:

        return render_template(
            "index.html",
            prediction_text=f"Error : {str(e)}"
        )


# ============================================
# Run Flask App
# ============================================

if __name__ == "__main__":
    app.run(debug=True)