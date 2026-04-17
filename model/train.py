import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import xgboost as xgb
import joblib
import os

# Load data
df = pd.read_csv("data/builds.csv")
X = df[["test_pass_rate", "lines_changed", "files_changed",
        "hour_of_deploy", "days_since_last_deploy", "build_duration_sec"]]
y = df["failed"]

# Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train XGBoost model
model = xgb.XGBClassifier(n_estimators=100, random_state=42, eval_metric="logloss")
model.fit(X_train_scaled, y_train)

# Evaluate
accuracy = model.score(X_test_scaled, y_test)
print(f"Model Accuracy: {accuracy:.2f}")

# Save model and scaler
os.makedirs("model", exist_ok=True)
joblib.dump(model, "model/risk_model.pkl")
joblib.dump(scaler, "model/scaler.pkl")
print("Model saved to model/risk_model.pkl")
print("Scaler saved to model/scaler.pkl")