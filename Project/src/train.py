from sklearn.metrics import accuracy_score

from src.model import build_model
from src.preprocess import preprocess_data
from src.utils import save_model


def train():

    X_train, X_test, y_train, y_test = preprocess_data("data/train.csv")

    model = build_model()

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    save_model(model)

    print("=" * 40)
    print("Training Completed")
    print(f"Accuracy : {accuracy:.2f}")
    print("Model Saved")
    print("=" * 40)

    return accuracy


if __name__ == "__main__":
    train()
