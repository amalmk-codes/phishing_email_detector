from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model = joblib.load("phishing_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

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
    app.run(debug=True)