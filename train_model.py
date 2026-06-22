import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# Dataset Load
df = pd.read_csv("data/placement_dataset.csv")

# Features
X = df.drop("Placed", axis=1)

# Target
y = df["Placed"]

# Split Data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Training
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, predictions)

print(f"Model Accuracy: {accuracy*100:.2f}%")

# Save Model
joblib.dump(model, "model/placement_model.pkl")

print("Model Saved Successfully")

import matplotlib.pyplot as plt

features = X.columns

importance = model.feature_importances_

plt.figure(figsize=(8,5))

plt.barh(features, importance)

plt.xlabel("Importance")

plt.title("Feature Importance")

plt.tight_layout()

plt.savefig("static/images/feature_importance.png")

print("Graph Saved")

placement_counts = df["Placed"].value_counts()

plt.figure(figsize=(5,5))

plt.pie(
    placement_counts,
    labels=["Placed","Not Placed"],
    autopct="%1.1f%%"
)

plt.title("Placement Distribution")

plt.savefig(
    "static/images/placement_distribution.png"
)

plt.close()

# Placement Distribution Pie Chart

placement_counts = df["Placed"].value_counts()

plt.figure(figsize=(5,5))

plt.pie(
    placement_counts,
    labels=["Placed", "Not Placed"],
    autopct="%1.1f%%"
)

plt.title("Placement Distribution")

plt.savefig(
    "static/images/placement_distribution.png"
)

plt.close()

print("Placement Distribution Graph Saved")