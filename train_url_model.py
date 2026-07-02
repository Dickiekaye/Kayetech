import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

from url_feature_extraction import extract_features

# Load dataset
data = pd.read_csv("url_dataset.csv")

# Extract features
feature_list = []

for url in data["url"]:
    feature_list.append(extract_features(url))

X = pd.DataFrame(feature_list)

# Labels
y = data["label"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Train model
model = LogisticRegression()

model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print("MODEL ACCURACY:")
print(accuracy)

# Save model
joblib.dump(model, "model/url_phishing_model.pkl")

print("URL model saved successfully")