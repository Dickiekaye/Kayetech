from flask import Flask, render_template, request
import pandas as pd
import joblib
import csv
from datetime import datetime

from url_feature_extraction import extract_features

app = Flask(__name__)

# Load trained model
model = joblib.load("model/url_phishing_model.pkl")


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    url = request.form["url"]

    features = extract_features(url)

    df = pd.DataFrame([features])

    prediction = model.predict(df)

    probability = model.predict_proba(df)
    confidence = max(probability[0]) * 100

    if prediction[0] == 1:
        result = f"✅ Legitimate Website (Confidence: {confidence:.2f}%)"
        status = "Legitimate"
    else:
        result = f"⚠️ Phishing Website Detected (Confidence: {confidence:.2f}%)"
        status = "Phishing"

    with open("scan_history.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            url,
            status,
            f"{confidence:.2f}%",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])

    return render_template(
        "index.html",
        prediction_text=result
    )


@app.route("/history")
def history():

    history = pd.read_csv("scan_history.csv")

    return render_template(
        "history.html",
        tables=[history.to_html(classes="table table-striped", index=False)],
        titles=history.columns.values
    )


if __name__ == "__main__":
    app.run(debug=True)