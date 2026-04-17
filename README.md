# 🚀 Deployment Risk Predictor

An ML-powered system that automatically predicts whether a software deployment is safe or risky before it is released to production.

## 📌 What It Does
In real companies, when developers push new code, it sometimes breaks the system.
This project solves that by automatically checking the risk level before deployment.
- If risk is **HIGH** → deployment is blocked ❌
- If risk is **LOW** → deployment is allowed ✅

## 🛠️ Technologies Used
| Technology | Purpose |
|-----------|---------|
| XGBoost | ML model for risk prediction |
| FastAPI | REST API to serve the model |
| React | Frontend dashboard |
| Docker | Containerization |
| Jenkins | CI/CD pipeline automation |
| Scikit-learn | Data preprocessing |

## ⚙️ Setup & Installation

### Step 1 — Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/deployment-risk-dashboard.git
cd deployment-risk-dashboard
```

### Step 2 — Set Up Python Environment
```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### Step 3 — Train the Model
```powershell
python data/generate_data.py
python model/train.py
```

### Step 4 — Start the API
```powershell
python -m uvicorn api.main:app --reload --port 8000
```

### Step 5 — Start the React Dashboard
```powershell
cd dashboard
npm install
npm start
```

## 🌐 URLs
| URL | What it shows |
|-----|--------------|
| http://localhost:3000 | React Dashboard |
| http://localhost:8000/docs | FastAPI Swagger Docs |
| http://localhost:8080 | Jenkins Pipeline |

## 📊 Input Features
| Feature | Description | Example |
|---------|-------------|---------|
| test_pass_rate | % of tests passed (0 to 1) | 0.95 |
| lines_changed | Number of lines changed | 20 |
| files_changed | Number of files modified | 2 |
| hour_of_deploy | Hour of deployment (0-23) | 10 |
| days_since_last_deploy | Days since last deployment | 1 |
| build_duration_sec | Build time in seconds | 60 |

## 🔌 API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Health check |
| POST | /predict | Predict deployment risk |
| GET | /docs | Swagger API documentation |

## 🧪 Test Data

### ✅ LOW RISK
```json
{
  "test_pass_rate": 0.95,
  "lines_changed": 20,
  "files_changed": 2,
  "hour_of_deploy": 10,
  "days_since_last_deploy": 1,
  "build_duration_sec": 60
}
```

### ❌ HIGH RISK
```json
{
  "test_pass_rate": 0.40,
  "lines_changed": 500,
  "files_changed": 20,
  "hour_of_deploy": 23,
  "days_since_last_deploy": 30,
  "build_duration_sec": 900
}
```

## 🔧 Troubleshooting
| Problem | Solution |
|---------|----------|
| API shuts down immediately | Run `python -m uvicorn` not just `uvicorn` |
| Model not found error | Run `python model/train.py` first |
| React not starting | Run `npm start` from external terminal |
| Port already in use | Restart VS Code and run again |
| Jenkins not opening | Search Jenkins in Windows → Start service |

## 👩‍💻 Author
**Pisari Pooja**