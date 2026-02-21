from pathlib import Path
import joblib
from sklearn.metrics import roc_auc_score
from xgboost import XGBClassifier

from fraud_system.data.load_data import load_raw_data
from fraud_system.data.preprocess import preprocess


def train_model(data_path: str | Path, model_output_path: str | Path = "models/fraud_model.pkl"):
    df = load_raw_data(data_path)
    X_train, X_test, y_train, y_test = preprocess(df)

    model = XGBClassifier(
        n_estimators=200,
        max_depth=4,
        learning_rate=0.1,
        subsample=0.8,
        colsample_bytree=0.8,
        random_state=42,
        n_jobs=-1,
    )

    model.fit(X_train, y_train)

    y_pred_proba = model.predict_proba(X_test)[:, 1]
    auc = roc_auc_score(y_test, y_pred_proba)
    print(f"Validation AUC-ROC Score: {auc:.4f}")

    # IMPORTANT: do NOT reuse the argument name here
    output_path = Path(model_output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, output_path)

    return output_path, auc


if __name__ == "__main__":
    import sys
    data_path = sys.argv[1]
    train_model(data_path)

