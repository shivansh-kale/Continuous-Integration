# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 21–25 Complete Notes (First Principles)

---

# Module 21 — Artifacts

## What is an Artifact?

An **Artifact** is a file or collection of files generated during a workflow that you want to keep **after the Runner is destroyed**.

Since every GitHub Runner is temporary, anything not uploaded is permanently lost.

---

## Why Artifacts?

Without Artifacts

```text
Runner
   │
Generate Report
   │
Runner Deleted
   │
Report Lost ❌
```

With Artifacts

```text
Runner
   │
Generate Report
   │
Upload Artifact
   │
GitHub Stores It
   │
Download Anytime ✅
```

---

## Common Artifacts

- Test Reports
- Coverage Reports
- Log Files
- Build Files
- Executables
- Python Wheels (.whl)
- JAR Files
- Docker Scan Reports

---

## Artifact Workflow

```text
Workflow
    │
Generate File
    │
Upload Artifact
    │
GitHub Storage
    │
Download Later
```

---

## Artifact Lifecycle

```text
Runner
      │
Generate Files
      │
Upload
      │
GitHub Storage
      │
Retention Period
      │
Automatic Deletion
```

---

## Artifact vs Local File

| Local File | Artifact |
|------------|----------|
| Deleted with Runner | Stored by GitHub |
| Temporary | Persistent |
| Cannot access later | Download anytime |

---

## Typical ML Artifact

```text
Model Training
      │
      ▼
model.pkl
      │
      ▼
Upload Artifact
```

---

# Module 22 — Cache

## What is Cache?

A **Cache** stores reusable files so future workflow runs don't need to download them again.

Purpose:

> Improve workflow speed.

---

## Why Cache?

Without Cache

```text
Run 1

Install Packages (3 min)

Run 2

Install Packages Again (3 min)

Run 3

Install Packages Again (3 min)
```

---

With Cache

```text
Run 1

Install Packages

↓

Save Cache

Run 2

↓

Restore Cache

↓

Skip Installation
```

---

## Cache Workflow

```text
Install Packages
       │
       ▼
Save Cache
       │
Next Workflow
       │
Restore Cache
       │
Continue
```

---

## Common Cache Items

Python

```text
pip packages
```

Node

```text
node_modules
```

Java

```text
Maven Cache

Gradle Cache
```

Docker

```text
Docker Layers
```

---

## Cache Key

Each cache has a unique identifier.

```text
requirements.txt

↓

Hash

↓

Cache Key

↓

Restore Matching Cache
```

If dependencies change,

GitHub creates a new cache.

---

## Cache vs Artifact

| Cache | Artifact |
|--------|----------|
| Speed Optimization | File Preservation |
| Reused Automatically | Downloaded Manually |
| Temporary | Persistent |
| Dependency Files | Reports / Builds |

---

## When to Cache?

✔ Dependencies

✔ Package Managers

✔ Build Files

❌ Reports

❌ Test Results

❌ Logs

---

# Module 23 — Conditional Execution

## Why Conditional Execution?

Sometimes we don't want every Step to run.

Example

Deploy only on

```text
main
```

Skip deployment on

```text
feature/login
```

---

## Workflow

```text
Push
   │
Branch?
   │
 ├── main → Deploy
 │
 └── feature → Skip
```

---

## `if` Keyword

GitHub Actions uses

```yaml
if:
```

to execute Steps or Jobs conditionally.

---

## Common Conditions

### Main Branch

```text
Current Branch

↓

main ?

↓

Run Step
```

---

### Pull Request

```text
Is Pull Request?

↓

Yes

↓

Run Tests
```

---

### Tag

```text
Release Tag?

↓

Yes

↓

Deploy
```

---

## Built-in Functions

| Function | Purpose |
|----------|----------|
| success() | Previous steps passed |
| failure() | Previous step failed |
| always() | Always execute |
| cancelled() | Workflow cancelled |

---

## Typical Example

```text
Run Tests
      │
      ▼
Success?
      │
 ├── Yes → Build
 │
 └── No → Stop
```

---

## Benefits

- Faster workflows
- Avoid unnecessary work
- Better deployment control
- Lower CI cost

---

# Module 24 — Parallel Execution

## Why Parallel Execution?

Independent Jobs don't need to wait for each other.

Running them simultaneously saves time.

---

## Sequential Execution

```text
Build
   │
   ▼
Test
   │
   ▼
Lint
```

Total Time

```text
5 + 5 + 5 = 15 Minutes
```

---

## Parallel Execution

```text
         Workflow
      ┌────┼────┐
      ▼    ▼    ▼
   Build Test Lint
```

Total Time

```text
≈ 5 Minutes
```

---

## When to Run in Parallel?

Independent Jobs

```text
Build

Test

Lint

Security Scan
```

---

## When NOT to Run in Parallel?

Dependent Jobs

```text
Build
   │
   ▼
Deploy
```

Deployment requires Build to finish first.

---

## Benefits

- Faster pipelines
- Better resource usage
- Reduced waiting time
- Better scalability

---

## Parallel Workflow Example

```text
Push
  │
  ▼
Checkout
  │
  ▼
──────────────────────────
│        │         │
▼        ▼         ▼
Build   Test     Lint
│        │         │
─────────┼─────────
          ▼
      Workflow End
```

---

# Module 25 — Job Dependencies (`needs`)

## Why Job Dependencies?

Some Jobs require outputs from previous Jobs.

Example

Deployment cannot begin before Build succeeds.

---

## Dependency Workflow

```text
Build

↓

Test

↓

Package

↓

Deploy
```

---

## The `needs` Keyword

GitHub Actions uses

```yaml
needs:
```

to create dependencies.

Meaning

> Wait until another Job finishes successfully.

---

## Independent vs Dependent Jobs

### Independent

```text
Build

Test

Lint
```

All start together.

---

### Dependent

```text
Build
   │
   ▼
Package
   │
   ▼
Deploy
```

Each waits for the previous Job.

---

## Real Production Workflow

```text
Push
   │
   ▼
Checkout
   │
   ▼
Build
   │
   ▼
Run Tests
   │
   ▼
Security Scan
   │
   ▼
Package Application
   │
   ▼
Deploy
```

---

## Combining Parallel + Dependencies

```text
             Build
                │
     ┌──────────┼──────────┐
     ▼          ▼          ▼
   Test      Lint     Security
      \         │         /
       └────────┼────────┘
                ▼
             Package
                │
                ▼
             Deploy
```

Notice

- Test
- Lint
- Security

run simultaneously,

but **Package** waits for all three.

---

## Advantages

- Organized pipelines
- Better scalability
- Maximum parallelism
- Correct execution order

---

# Key Takeaways

- **Artifacts** preserve files generated during a workflow, allowing them to be downloaded after the Runner is destroyed.
- **Cache** stores reusable dependencies to speed up future workflow runs.
- **Conditional Execution (`if`)** runs Jobs or Steps only when specified conditions are met.
- **Parallel Execution** improves pipeline speed by running independent Jobs simultaneously.
- **Job Dependencies (`needs`)** enforce execution order when one Job relies on another.
- Combining **parallel execution** with **dependencies** creates fast, efficient, and production-ready CI pipelines.