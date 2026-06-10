import os
from pathlib import Path

from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
model = joblib.load(BASE_DIR / "phishing_model.pkl")
vectorizer = joblib.load(BASE_DIR / "vectorizer.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    email = request.form["email"]

    email_vector = vectorizer.transform([email])

    prediction = model.predict(email_vector)[0]
    prediction_label = "PHISHING" if int(prediction) == 1 else "LEGITIMATE"

    confidence = max(model.predict_proba(email_vector)[0]) * 100

    if confidence > 90:
        risk = "HIGH"
    elif confidence > 70:
        risk = "MEDIUM"
    else:
        risk = "LOW"

    return render_template(
        "index.html",
        result=prediction_label,
        confidence=round(confidence, 2),
        risk=risk
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))