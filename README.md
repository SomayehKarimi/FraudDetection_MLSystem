# FraudDetection_MLSystem
In this repository, I created a production-grade ML system for a Fraud Detection Classification Model

The following is the structure of this repo:
FraudDetection_MLSystem/
  README.md
  requirements.txt
  data/
    raw/
      creditcard.csv
  src/
    fraud_system/
      __init__.py
      config/
        settings.py        # Pydantic config
      data/
        schemas.py         # Pydantic feature schemas
        load_data.py
        preprocess.py
      models/
        train.py
        predict.py
      api/
        main.py            # FastAPI app
        schemas.py         # Request/response models
  tests/
    test_data.py
    test_models.py
    test_api.py

## Input Data:
Input data is Credit Card Fraud Detection dataset on Kaggle:
https://www.kaggle.com/datasets/mlg-ulb/creditcardfraud
