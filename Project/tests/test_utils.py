import os

from src.model import build_model
from src.utils import (
    load_model,
    save_model,
)


def test_save_and_load_model():

    model = build_model()

    save_model(model)

    assert os.path.exists("model/model.pkl")

    loaded_model = load_model()

    assert loaded_model is not None
