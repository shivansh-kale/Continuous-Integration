from src.predict import predict
from src.train import train


def test_prediction():

    # Ensure model exists

    train()

    student = {
        "hours_studied": 7,
        "attendance": 90,
        "previous_score": 85,
        "assignments": 9,
    }

    result = predict(student)

    assert isinstance(result, dict)

    assert "prediction" in result

    assert "confidence" in result

    assert result["prediction"] in [0, 1]
