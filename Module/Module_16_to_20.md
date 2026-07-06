# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 16–20 Complete Notes (First Principles)

---

# Module 16 — Python CI Pipeline

## What is Python CI?

Python CI is the process of **automatically verifying a Python project** whenever code is pushed to GitHub.

Instead of manually running everything, GitHub Actions performs all verification automatically.

---

## Typical Python CI Pipeline

```text
Push
 → Checkout
 → Setup Python
 → Install Dependencies
 → Lint
 → Run Tests
 → Generate Coverage
 → Success / Failure
```

---

## Complete Workflow

```text
Developer
      │
      ▼
Git Push
      │
      ▼
GitHub Actions
      │
      ▼
Checkout Repository
      │
      ▼
Setup Python
      │
      ▼
Install Requirements
      │
      ▼
Run Linter
      │
      ▼
Run Tests
      │
      ▼
Coverage Report
      │
      ▼
Workflow Complete
```

---

## Setting up Python

GitHub does not automatically install Python.

Use

```yaml
uses: actions/setup-python@v5
```

Example

```yaml
- uses: actions/setup-python@v5
  with:
    python-version: "3.12"
```

---

## Installing Packages

```yaml
- run: pip install -r requirements.txt
```

Every workflow installs packages from scratch.

---

## Why `requirements.txt`?

```text
requirements.txt

↓

Package List

↓

Install Everything

↓

Same Environment Everywhere
```

Advantages

- Reproducible
- Easy deployment
- Team collaboration

---

## Typical Python Project Structure

```text
project/

├── src/
├── tests/
├── requirements.txt
├── pyproject.toml
├── README.md
└── .github/
```

---

## CI Checklist

✔ Checkout

✔ Setup Python

✔ Install Dependencies

✔ Run Formatting

✔ Run Linting

✔ Run Tests

✔ Generate Coverage

---

# Module 17 — Testing

## Why Testing?

Writing code does **not** guarantee correctness.

Testing verifies that the application behaves as expected.

---

## Testing Workflow

```text
Write Code
      │
      ▼
Write Test
      │
      ▼
Run Test
      │
      ▼
Pass / Fail
```

---

## Unit Testing

Tests one small component.

```text
Application

├── Function A ✔
├── Function B ✔
└── Function C ✔
```

Each function is tested independently.

---

## Integration Testing

Checks whether multiple modules work together.

```text
API
 │
 ▼
Database
 │
 ▼
Response
```

---

## Popular Python Frameworks

| Framework | Purpose |
|-----------|----------|
| unittest | Built-in testing |
| pytest | Most popular |
| nose2 | Older framework |

---

## Pytest

Most Python projects use

```text
pytest
```

Advantages

- Simple syntax
- Automatic test discovery
- Plugins
- Fixtures
- Coverage support

---

## Test Discovery

Pytest automatically searches

```text
tests/

test_*.py

*_test.py
```

No need to manually specify files.

---

## Assertions

Assertions verify expected output.

```text
Expected

↓

Actual

↓

Match ?

↓

Pass / Fail
```

---

## Exit Codes

```text
0 → Success

1 → Failure
```

GitHub Actions uses exit codes to determine workflow status.

---

## Coverage

Coverage measures how much code was tested.

```text
100 Functions

↓

80 Tested

↓

Coverage = 80%
```

Higher coverage generally means better reliability.

---

## Good Testing Practices

- Small tests
- Independent tests
- Fast execution
- Clear assertions
- One responsibility per test

---

# Module 18 — Linting & Formatting

## What is Linting?

Linting checks **code quality** without executing the program.

It detects

- Errors
- Bad practices
- Unused imports
- Style violations

---

## Linting Workflow

```text
Python Code

↓

Linter

↓

Issues Found

↓

Fix Problems
```

---

## Popular Linters

| Tool | Purpose |
|------|----------|
| Ruff | Modern all-in-one linter |
| Flake8 | Traditional linter |
| Pylint | Strict analysis |

---

## What is Formatting?

Formatting changes the appearance of code.

Examples

- Indentation
- Line spacing
- Quotes
- Line length

---

## Popular Formatter

```text
Black
```

Black automatically formats code into a consistent style.

---

## Linting vs Formatting

| Linting | Formatting |
|----------|------------|
| Finds problems | Changes appearance |
| Detects mistakes | Improves readability |
| Code analysis | Code styling |

---

## Static Analysis

Static Analysis = analyzing code **without executing it**.

```text
Source Code

↓

Static Analyzer

↓

Warnings
```

Examples

- Undefined variables
- Dead code
- Possible bugs

---

## Recommended Python Tools

```text
Black
      │
      ▼
Ruff
      │
      ▼
Pytest
```

---

# Module 19 — Build Stage

## What is Build?

Building converts source code into a distributable artifact.

Not every language builds the same way.

---

## Build Workflow

```text
Source Code

↓

Compile / Package

↓

Artifact
```

---

## Examples

### Python

```text
Source Code

↓

Wheel (.whl)
```

---

### Java

```text
Source Code

↓

JAR File
```

---

### C++

```text
Source Code

↓

Executable (.exe)
```

---

### Docker

```text
Application

↓

Docker Build

↓

Docker Image
```

---

## Why Build?

- Verify project compiles
- Prepare deployment
- Package application
- Catch build errors early

---

## Build in CI

```text
Push
   │
   ▼
Tests
   │
   ▼
Build
   │
   ▼
Ready for Deployment
```

---

## Build Artifacts

Examples

- Docker Images
- Python Wheels
- JAR Files
- ZIP Files
- Executables

---

# Module 20 — Matrix Builds

## What is a Matrix Build?

A Matrix Build runs the same workflow using multiple configurations.

Example

```text
Python

├── 3.10
├── 3.11
└── 3.12
```

Instead of writing three workflows,

GitHub automatically creates three runners.

---

## Matrix Workflow

```text
Workflow
      │
      ▼
Matrix Strategy
      │
 ┌────┼────┐
 ▼    ▼    ▼
3.10 3.11 3.12
```

---

## Why Matrix Builds?

Suppose users install your package using different Python versions.

Your application should work on all supported versions.

---

## Matrix Dimensions

Examples

```text
Python Version

Operating System

Node Version

Java Version
```

---

## Multi-Dimensional Matrix

```text
            Ubuntu
           /
Python 3.10
           \
            Windows

            Ubuntu
           /
Python 3.11
           \
            Windows
```

GitHub automatically creates all combinations.

---

## Advantages

- Test multiple environments
- Better compatibility
- Detect version-specific bugs
- Parallel execution

---

## When to Use Matrix Builds

✔ Open-source libraries

✔ Cross-platform software

✔ Multiple language versions

✔ Large production applications

Avoid for very small projects where only one environment is supported.

---

# Key Takeaways

- **Python CI** automates setup, dependency installation, testing, and validation.
- **Testing** ensures code correctness using frameworks like `pytest`.
- **Coverage** measures how much of your code is exercised by tests.
- **Linting** checks code quality, while **Formatting** improves code style.
- The **Build Stage** packages source code into deployable artifacts.
- **Matrix Builds** execute the same workflow across multiple versions or operating systems, improving compatibility while keeping workflows concise.