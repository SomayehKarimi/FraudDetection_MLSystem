import pandas as pd
from sklearn.model_selection import train_test_split

feature_cols = [ "Time", "Amount"] +[f"V{i}" for i in range(1, 29)]
target_col = "Class"

def preprocess(df: pd.DataFrame):
    df = df.copy()

    # normalize columns names to lowercase
    df.columns = df.columns.str.lower()

    X = df[[c.lower() for c in feature_cols]]
    y = df[target_col.lower()]
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    return X_train, X_test, y_train, y_test