# Understanding Each Step

## Trigger

```yaml
on:
  push:
  pull_request:
  workflow_dispatch:
```

Meaning

```text
Push

OR

Pull Request

OR

Manual Run

↓

Start CI
```

---

## Matrix Build

```yaml
strategy:
  matrix:
    python-version:
      - "3.11"
      - "3.12"
```

GitHub creates

```text
Runner 1 → Python 3.11

Runner 2 → Python 3.12
```

Both execute simultaneously.

---

## Checkout

```yaml
uses: actions/checkout@v4
```

Downloads repository onto the Runner.

Without checkout

```text
Runner

↓

No Files
```

---

## Setup Python

```yaml
uses: actions/setup-python@v5
```

Installs Python.

Every Runner starts empty.

---

## Cache

```yaml
actions/cache
```

Without cache

```text
Download Packages

Every Workflow
```

With cache

```text
Restore Packages

↓

Skip Download
```

Much faster.

---

## Install Dependencies

```yaml
pip install -r requirements.txt
```

Installs

```text
Pandas

NumPy

Scikit-Learn

Pytest

Black

Ruff
```

---

## Black

```yaml
black --check .
```

Checks formatting only.

Does **not** modify code.

---

## Ruff

```yaml
ruff check .
```

Detects

- Unused imports
- Style issues
- Potential bugs

---

## Pytest

```yaml
pytest
```

Runs

```text
test_model.py

test_utils.py

test_predict.py

test_preprocess.py
```

---

## Coverage

```yaml
pytest --cov=src
```

Measures

```text
How Much Code Was Tested?
```

Example

```text
Coverage = 97%
```

---

## Train Model

```yaml
python src/train.py
```

Verifies

- Dataset loads
- Model trains
- model.pkl generated

---

## Upload Artifact

```yaml
actions/upload-artifact
```

Stores

```text
model.pkl
```

Even after Runner deletion.

Downloadable from GitHub Actions.

---

## Docker Build

```yaml
docker build
```

Checks

```text
Dockerfile

↓

Docker Image

↓

Build Successful
```

No deployment yet.

Only build verification.

---

# Complete Workflow

```text
Push
 │
 ▼
Checkout
 │
 ▼
Setup Python
 │
 ▼
Restore Cache
 │
 ▼
Install Packages
 │
 ▼
Black
 │
 ▼
Ruff
 │
 ▼
Pytest
 │
 ▼
Coverage
 │
 ▼
Train Model
 │
 ▼
Upload model.pkl
 │
 ▼
Docker Build
 │
 ▼
Workflow Passed
```

---

# What Happens If Ruff Fails?

```text
Push
 │
 ▼
Black ✔
 │
 ▼
Ruff ❌
 │
 ▼
Workflow Stops
```

Everything below Ruff is skipped.

---

# What Happens If Tests Fail?

```text
Push
 │
 ▼
Tests ❌
 │
 ▼
Stop
```

No model training.

No artifact.

No Docker build.

---

# GitHub Actions Tab

```text
Actions

↓

Student Performance CI

↓

Run #15

↓

Job

↓

Logs

↓

Artifacts