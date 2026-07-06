# Project Architecture

```text
                 train.py
                     │
                     ▼
             preprocess.py
                     │
                     ▼
              load train.csv
                     │
                     ▼
          Split Features / Target
                     │
                     ▼
               model.py
                     │
                     ▼
        RandomForestClassifier
                     │
                     ▼
                 model.fit()
                     │
                     ▼
              Evaluate Accuracy
                     │
                     ▼
               utils.save_model()
                     │
                     ▼
                model/model.pkl
```

# Prediction Flow

```text
predict.py
      │
      ▼
load_model()
      │
      ▼
Convert Dict → DataFrame
      │
      ▼
RandomForest.predict()
      │
      ▼
Prediction
```

# File Responsibilities

| File | Responsibility |
|------|----------------|
| preprocess.py | Load and split dataset |
| model.py | Create ML model |
| utils.py | Save & load model |
| train.py | Train and save model |
| predict.py | Load model and predict |