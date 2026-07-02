import joblib
import pandas as pd

from url_feature_extraction import extract_features

model = joblib.load("model/url_phishing_model.pkl")

url = input("Enter URL: ")

features = extract_features(url)

df = pd.DataFrame([features])

prediction = model.predict(df)

if prediction[0] == 1:
    print("Legitimate Website")
else:
    print("Phishing Website")