from flask import Flask, render_template, request
import joblib
import pandas as pd

# Create Flask app
app = Flask(__name__)

# Load trained model
model = joblib.load("model/phishing_model.pkl")

# Feature names
feature_names = [
    'Index', 'UsingIP', 'LongURL', 'ShortURL', 'Symbol@',
    'Redirecting//', 'PrefixSuffix-', 'SubDomains', 'HTTPS',
    'DomainRegLen', 'Favicon', 'NonStdPort', 'HTTPSDomainURL',
    'RequestURL', 'AnchorURL', 'LinksInScriptTags',
    'ServerFormHandler', 'InfoEmail', 'AbnormalURL',
    'WebsiteForwarding', 'StatusBarCust', 'DisableRightClick',
    'UsingPopupWindow', 'IframeRedirection', 'AgeofDomain',
    'DNSRecording', 'WebsiteTraffic', 'PageRank',
    'GoogleIndex', 'LinksPointingToPage', 'StatsReport'
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    values = []

    for feature in feature_names:
        value = int(request.form[feature])
        values.append(value)

    features = pd.DataFrame([values], columns=feature_names)

    prediction = model.predict(features)

    if prediction[0] == 1:
        result = "Legitimate Website"
    else:
        result = "Phishing Website"

    return render_template('index.html', prediction_text=result)

if __name__ == '__main__':
    app.run(debug=True)