# Deployment Risk Dashboard

A machine learning-powered dashboard to predict deployment risk.

## Tech Stack
- **Backend**: Python, FastAPI
- **Frontend**: React
- **ML Model**: Scikit-learn, XGBoost
- **Data**: CSV-based training data

## Project Structure
deployment-risk-dashboard/
├── api/
│   └── main.py          ← FastAPI entry point
├── dashboard/           ← React frontend
├── data/
│   └── builds.csv       ← Training data
├── model/
│   ├── risk_model.pkl   ← Trained model
│   └── scaler.pkl       ← Feature scaler
├── requirements.txt
└── Jenkinsfile

## Setup

### Backend
cd api
pip install -r requirements.txt
uvicorn main:app --reload

### Frontend
cd dashboard
npm install
npm start

## API Endpoints
| Method | Endpoint  | Description        |
|--------|-----------|--------------------|
| GET    | /         | Health check       |
| POST   | /predict  | Predict risk score |

## Troubleshooting
| Problem | Fix |
|---------|-----|
| Model not found | Make sure risk_model.pkl is in /model |
| CORS error | Check FastAPI CORS settings in main.py |
