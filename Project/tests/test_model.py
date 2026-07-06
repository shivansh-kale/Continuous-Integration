from sklearn.ensemble import RandomForestClassifier

from src.model import build_model


def test_build_model():

    model = build_model()

    assert isinstance(
        model,
        RandomForestClassifier,
    )

    assert model.n_estimators == 100
