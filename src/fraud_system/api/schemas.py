from pydantic import BaseModel
from typing import List
from fraud_system.data.schemas import FraudFeatures

class PredictRequest(BaseModel):
    instances: List[FraudFeatures]

class PredictResponse(BaseModel):
    probabilities: List[float]