from pydantic import BaseModel, Field
from typing import Optional

class FraudFeatures(BaseModel):
    # credit card fraud dataset features
    time: float = Field(..., description="Time (in seconds) elapsed between this transaction and the first transaction in the dataset")
    amount: float = Field(..., ge=0,description="Transaction amount")
    v1: float
    v2: float
    v3: float
    v4: float
    v5: float
    v6: float
    v7: float
    v8: float
    v9: float
    v10: float
    v11: float
    v12: float
    v13: float
    v14: float
    v15: float
    v16: float
    v17: float
    v18: float
    v19: float
    v20: float
    v21: float
    v22: float
    v23: float
    v24: float
    v25: float
    v26: float
    v27: float
    v28: float

class FraudLabel(BaseModel):
    # fraud label
    is_fraud: int = Field(..., ge=0, le=1, description="1 indicates fraudulent transaction, 0 indicates legitimate transaction")