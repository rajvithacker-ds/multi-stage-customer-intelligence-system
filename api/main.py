"""FastAPI REST API for churn prediction.

Recreated after the original deployment; see deploy/ec2/README.md.
Run from the project root: uvicorn api.main:app --reload
"""
import io
import json

import pandas as pd
from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic import BaseModel

from src.prediction_engine import PredictionEngine

app = FastAPI(
    title="Customer Intelligence API",
    version="1.0.0",
    description="Predicts customer churn, assigns risk tiers, segments customers "
    "and suggests retention actions.",
)
engine = PredictionEngine()


class Customer(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: float
    TotalCharges: float


@app.get("/health", tags=["System"])
def health():
    return {"status": "ok"}


@app.get("/model/info", tags=["System"])
def model_info():
    return engine.get_model_info()


@app.post("/predict", tags=["Predictions"])
def predict_single(customer: Customer):
    return engine.predict_single(customer.model_dump())


@app.post("/predict/batch", tags=["Predictions"])
def predict_batch(file: UploadFile = File(...)):
    """Upload a CSV with the same columns as the training data."""
    try:
        df = pd.read_csv(io.BytesIO(file.file.read()))
    except (ValueError, UnicodeDecodeError):
        raise HTTPException(status_code=400, detail="Could not read the CSV file.")
    missing = sorted(set(Customer.model_fields) - set(df.columns))
    if missing:
        raise HTTPException(status_code=400, detail=f"Missing columns: {missing}")
    if df.empty:
        raise HTTPException(status_code=400, detail="The file has no customer rows.")
    result = engine.predict_batch(df)
    return {
        "summary": {
            "total": len(result),
            "predicted_churn": int(result["churn_prediction"].sum()),
            "risk_tiers": result["risk_tier"].value_counts().to_dict(),
        },
        # to_json turns blank cells into null
        "predictions": json.loads(result.to_json(orient="records")),
    }
