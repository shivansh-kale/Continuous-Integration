import pandas as pd

from src.utils import load_model


def predict(student_data: dict):

    model = load_model()

    df = pd.DataFrame([student_data])

    prediction = model.predict(df)[0]

    probability = model.predict_proba(df)[0][prediction]

    return {
        "prediction": int(prediction),
        "confidence": round(float(probability), 3),
    }


if __name__ == "__main__":

    sample = {
        "hours_studied": 7,
        "attendance": 90,
        "previous_score": 85,
        "assignments": 9,
    }

    result = predict(sample)

    print(result)
