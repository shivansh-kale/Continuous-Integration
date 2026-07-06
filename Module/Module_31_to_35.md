# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 31–35 Complete Notes (First Principles)

---

# Module 31 — Notifications

## Why Notifications?

A CI pipeline is only useful if developers know **when something goes wrong**.

Instead of manually checking GitHub after every push,

CI automatically notifies the team.

---

## Notification Workflow

```text
Developer Push
      │
      ▼
CI Pipeline
      │
      ▼
Success / Failure
      │
      ▼
Notification
```

---

## Common Notification Channels

```text
GitHub UI

Email

Slack

Microsoft Teams

Discord

Telegram (via Bots)

Webhook
```

---

## When to Send Notifications?

```text
Workflow Failed

↓

Notify Developer
```

---

```text
Deployment Successful

↓

Notify Team
```

---

```text
Security Scan Failed

↓

Notify Security Team
```

---

## Typical Notification Flow

```text
Push
 │
 ▼
Tests
 │
 ▼
Success?
 │
 ├── Yes → Merge Ready
 │
 └── No  → Send Notification
```

---

## Best Practices

- Notify only important events.
- Avoid notification spam.
- Send failure notifications immediately.
- Include workflow logs or links.

---

# Module 32 — Debugging GitHub Actions

## Why Debugging?

Sometimes workflows fail even when the code is correct.

The problem may be

- Wrong YAML
- Missing dependency
- Incorrect permissions
- Invalid secrets
- Wrong operating system

Debugging helps identify the root cause.

---

## Debugging Workflow

```text
Workflow Failed
      │
      ▼
Read Logs
      │
      ▼
Find Error
      │
      ▼
Fix Workflow
      │
      ▼
Re-run
```

---

## Workflow Logs

Every Step generates logs.

```text
Workflow

↓

Job

↓

Step

↓

Logs
```

Logs show

- Commands executed
- Errors
- Warnings
- Execution time

---

## Exit Codes

GitHub determines success using exit codes.

```text
0 → Success

Non-Zero → Failure
```

Example

```text
pytest

↓

Exit Code = 1

↓

Workflow Failed
```

---

## Common Failure Reasons

```text
Missing Package

Wrong Python Version

Syntax Error

Missing Secret

Wrong File Path

Permission Error
```

---

## Re-run Workflow

GitHub allows failed workflows to be executed again after fixing the issue.

```text
Fix Code

↓

Push

↓

Run Again
```

---

## Best Practices

- Read logs carefully.
- Fix the first error before checking others.
- Keep workflows simple.
- Test locally whenever possible.

---

# Module 33 — Performance Optimization

## Why Optimize CI?

A slow pipeline reduces developer productivity.

Example

```text
Push

↓

Wait 40 Minutes

↓

Tests Finish
```

Developers lose valuable time.

---

## Goal

Build pipelines that are

- Fast
- Reliable
- Efficient

---

## Optimization Workflow

```text
Slow Pipeline

↓

Find Bottleneck

↓

Optimize

↓

Fast Pipeline
```

---

## Common Optimization Techniques

### Cache Dependencies

```text
Install Once

↓

Save Cache

↓

Reuse Later
```

---

### Parallel Jobs

Instead of

```text
Build

↓

Test

↓

Lint
```

Run

```text
Build   Test   Lint
```

simultaneously.

---

### Matrix Optimization

Only test required versions.

Instead of

```text
Python 3.8

3.9

3.10

3.11

3.12
```

Test only supported versions.

---

### Reusable Workflows

Avoid duplicate YAML.

```text
One Workflow

↓

Many Repositories
```

---

### Composite Actions

Reuse repeated Steps.

---

## Typical Optimized Pipeline

```text
Push
 │
 ▼
Checkout
 │
 ▼
Restore Cache
 │
 ▼
Parallel Jobs
 │
 ├── Test
 ├── Lint
 └── Security Scan
 │
 ▼
Package
```

---

## Benefits

- Faster feedback
- Lower CI cost
- Better developer experience

---

# Module 34 — CI for Machine Learning (MLOps)

## Why ML CI is Different?

Traditional Software

```text
Code

↓

Build

↓

Deploy
```

Machine Learning

```text
Code

+

Data

+

Model

↓

Validate Everything
```

---

## Typical ML CI Pipeline

```text
Push
 │
 ▼
Checkout
 │
 ▼
Install Dependencies
 │
 ▼
Lint
 │
 ▼
Run Unit Tests
 │
 ▼
Validate Dataset
 │
 ▼
Run Small Training
 │
 ▼
Validate Model
 │
 ▼
Log to MLflow
 │
 ▼
Build Docker Image
 │
 ▼
Upload Artifacts
```

---

## Additional CI Checks

Unlike normal software,

ML projects also verify

- Dataset schema
- Missing values
- Data quality
- Feature consistency
- Model accuracy
- Model size

---

## Typical ML Tools

| Tool | Purpose |
|------|----------|
| Git | Code Versioning |
| DVC | Data Versioning |
| MLflow | Experiment Tracking |
| Pytest | Testing |
| Docker | Packaging |
| GitHub Actions | CI |

---

## Why Train Only a Small Model?

Training the full model may take hours.

Instead

```text
Sample Dataset

↓

Quick Training

↓

Verify Pipeline
```

The goal is to **verify**, not achieve maximum accuracy.

---

## Typical Production ML Workflow

```text
Push
 │
 ▼
Code Tests
 │
 ▼
Data Validation
 │
 ▼
Model Validation
 │
 ▼
MLflow Logging
 │
 ▼
Docker Build
 │
 ▼
Ready for CD
```

---

# Module 35 — CI Best Practices

## General Principles

A good CI pipeline should be

- Fast
- Reliable
- Reproducible
- Secure
- Easy to maintain

---

## Best Practices

### Small Commits

```text
Small Commit

↓

Easy Review

↓

Easy Debugging
```

Avoid huge commits.

---

### Keep Pipeline Fast

Ideal

```text
< 10 Minutes
```

Long pipelines reduce productivity.

---

### Fail Fast

Run quick checks first.

```text
Lint

↓

Tests

↓

Build

↓

Deploy
```

If lint fails,

stop immediately.

---

### Cache Dependencies

Avoid repeated downloads.

---

### Pin Action Versions

Good

```text
actions/checkout@v4
```

Avoid

```text
@latest
```

---

### Never Store Secrets in Code

Always use GitHub Secrets.

---

### Protect Main Branch

Require

- Pull Requests
- CI Success
- Code Reviews

---

### Write Good Tests

Good tests are

- Small
- Independent
- Fast
- Deterministic

---

### Modular Workflows

Instead of

```text
One Giant Workflow
```

Use

```text
CI

Testing

Docker

Deployment
```

Separate responsibilities.

---

### Use Meaningful Branch Names

Examples

```text
feature/login

bugfix/payment

hotfix/auth

release/v2.0
```

---

## Complete Production CI Pipeline

```text
Developer
      │
      ▼
Feature Branch
      │
      ▼
Commit
      │
      ▼
Push
      │
      ▼
GitHub Actions Trigger
      │
      ▼
Checkout
      │
      ▼
Restore Cache
      │
      ▼
Install Dependencies
      │
      ▼
Parallel Jobs
 ┌────────┼─────────┐
 ▼        ▼         ▼
Lint    Tests   Security Scan
 └────────┼─────────┘
          ▼
    Build Package
          │
          ▼
 Upload Artifacts
          │
          ▼
 Notify Team
          │
          ▼
 Pull Request Ready
```

---

# Final Summary — Continuous Integration (CI)

## Complete Learning Flow

```text
Introduction
      │
      ▼
Git Fundamentals
      │
      ▼
GitHub Basics
      │
      ▼
GitHub Actions
      │
      ▼
YAML
      │
      ▼
Workflow Files
      │
      ▼
Triggers
      │
      ▼
Runners
      │
      ▼
Jobs & Steps
      │
      ▼
Actions
      │
      ▼
Environment Variables
      │
      ▼
Expressions
      │
      ▼
Secrets
      │
      ▼
Dependency Installation
      │
      ▼
Python CI
      │
      ▼
Testing
      │
      ▼
Linting
      │
      ▼
Build
      │
      ▼
Matrix Builds
      │
      ▼
Artifacts
      │
      ▼
Cache
      │
      ▼
Conditional Execution
      │
      ▼
Parallel Jobs
      │
      ▼
Job Dependencies
      │
      ▼
Reusable Workflows
      │
      ▼
Composite Actions
      │
      ▼
Docker Integration
      │
      ▼
Security
      │
      ▼
Branch Protection
      │
      ▼
Notifications
      │
      ▼
Debugging
      │
      ▼
Performance Optimization
      │
      ▼
MLOps CI
      │
      ▼
Best Practices
```

---
