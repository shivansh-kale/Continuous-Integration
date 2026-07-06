from src.preprocess import (
    load_data,
    preprocess_data,
    split_features_target,
)


def test_load_data():

    df = load_data("data/train.csv")

    assert len(df) > 0

    assert "passed" in df.columns


def test_split_features_target():

    df = load_data("data/train.csv")

    X, y = split_features_target(df)

    assert "passed" not in X.columns

    assert len(X) == len(y)


def test_preprocess():

    X_train, X_test, y_train, y_test = preprocess_data("data/train.csv")

    assert len(X_train) > 0

    assert len(X_test) > 0
