import pandas as pd
from sklearn.model_selection import train_test_split


def load_data(path: str) -> pd.DataFrame:
    """
    Load dataset from CSV.
    """
    return pd.read_csv(path)


def split_features_target(df: pd.DataFrame):
    """
    Split dataframe into X and y.
    """
    X = df.drop(columns=["passed"])
    y = df["passed"]

    return X, y


def preprocess_data(path: str):
    """
    Complete preprocessing pipeline.
    """

    df = load_data(path)

    X, y = split_features_target(df)

    return train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )
