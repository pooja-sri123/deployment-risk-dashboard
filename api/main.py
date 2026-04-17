import os
import joblib
import numpy as np
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, "..", "model", "risk_model.pkl"))
scaler = joblib.load(os.path.join(BASE_DIR, "..", "model", "scaler.pkl"))

app = FastAPI(title="Deployment Risk API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class DeploymentData(BaseModel):
    test_pass_rate: float
    lines_changed: int
    files_changed: int
    hour_of_deploy: int
    days_since_last_deploy: int
    build_duration_sec: int

@app.get("/")
def root():
    return {"status": "Deployment Risk API is running"}

@app.post("/predict")
def predict(data: DeploymentData):
    features = np.array([[
        data.test_pass_rate,
        data.lines_changed,
        data.files_changed,
        data.hour_of_deploy,
        data.days_since_last_deploy,
        data.build_duration_sec
    ]])
    scaled = scaler.transform(features)
    risk_score = int(model.predict(scaled)[0])
    risk_level = "HIGH" if risk_score == 1 else "LOW"
    return {"risk_score": risk_score, "risk_level": risk_level}