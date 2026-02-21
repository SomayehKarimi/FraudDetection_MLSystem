from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

from fraud_system.api.schemas import PredictRequest, PredictResponse

model_path = Path("models/fraud_model.pkl")
app = FastAPI(title="Fraud Detection API")
model = joblib.load(model_path)

@app.post("/predict", response_model=PredictResponse)
def predict(request: PredictRequest):
    df = pd.DataFrame([inst.model_dump() for inst in request.instances])
    proba = model.predict_proba(df)[:, 1].tolist()
    return PredictResponse(probabilities=proba)