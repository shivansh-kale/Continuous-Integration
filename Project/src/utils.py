from pathlib import Path

import joblib

MODEL_DIR = Path("model")
MODEL_PATH = MODEL_DIR / "model.pkl"


def save_model(model):

    MODEL_DIR.mkdir(exist_ok=True)

    joblib.dump(model, MODEL_PATH)


def load_model():

    return joblib.load(MODEL_PATH)
