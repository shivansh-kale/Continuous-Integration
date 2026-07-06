# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 26–30 Complete Notes (First Principles)

---

# Module 26 — Reusable Workflows

## Why Reusable Workflows?

Suppose you have 20 repositories.

Each repository needs the same CI pipeline.

Without reusable workflows:

```text
Repo A → CI.yml

Repo B → CI.yml

Repo C → CI.yml

...

20 Different Copies
```

Updating every repository becomes difficult.

---

## Solution

Create **one workflow** and reuse it everywhere.

```text
Shared Workflow
      │
 ┌────┼────┐
 ▼    ▼    ▼
RepoA RepoB RepoC
```

---

## How it Works

GitHub allows one workflow to call another.

Keyword

```yaml
workflow_call
```

---

## Workflow Flow

```text
Repository

↓

Main Workflow

↓

Reusable Workflow

↓

Execute Jobs

↓

Return Status
```

---

## Benefits

- Less duplicate code
- Easy maintenance
- Consistent CI
- Standardized pipelines
- Easier updates

---

## Typical Structure

```text
.github/

└── workflows/

    ├── ci.yml

    ├── reusable-test.yml

    └── deploy.yml
```

---

## When to Use?

Use when multiple repositories or workflows perform the same tasks.

Examples

- Python Testing
- Docker Build
- Security Scan
- Deployment

---

# Module 27 — Composite Actions

## What is a Composite Action?

A Composite Action groups multiple Steps into **one reusable Action**.

Think of it like creating your own function.

---

## Workflow

Without Composite Action

```text
Checkout

↓

Setup Python

↓

Install Packages

↓

Run Tests
```

Repeated in every workflow.

---

With Composite Action

```text
Run My-Test-Action
```

Everything happens internally.

---

## Difference

Reusable Workflow

```text
Workflow

↓

Calls Another Workflow
```

Composite Action

```text
Workflow

↓

Runs Custom Action
```

---

## Reusable Workflow vs Composite Action

| Reusable Workflow | Composite Action |
|-------------------|------------------|
| Reuses complete workflow | Reuses a group of steps |
| Contains Jobs | Contains Steps |
| Uses `workflow_call` | Uses `action.yml` |
| Larger automation | Smaller reusable logic |

---

## When to Use?

Composite Action

✔ Install packages

✔ Setup environment

✔ Repeated build process

Reusable Workflow

✔ Complete CI

✔ Deployment

✔ Organization-wide automation

---

# Module 28 — Docker in CI

## Why Docker in CI?

A project may work on your computer but fail elsewhere.

Docker solves this by creating a **consistent environment**.

---

## CI + Docker Workflow

```text
Push
  │
  ▼
Run Tests
  │
  ▼
Docker Build
  │
  ▼
Docker Image
  │
  ▼
Push Registry
```

---

## Docker Build Process

```text
Source Code

↓

Dockerfile

↓

Docker Build

↓

Docker Image
```

---

## Docker Registry

Images are uploaded to

- Docker Hub
- GitHub Container Registry (GHCR)
- AWS ECR
- Azure Container Registry

---

## Complete Pipeline

```text
Developer

↓

Push

↓

CI

↓

Tests

↓

Docker Build

↓

Push Image

↓

Ready for Deployment
```

---

## Why Build Docker in CI?

- Verify Dockerfile
- Detect dependency issues
- Prepare deployment
- Same environment everywhere

---

# Module 29 — Security in CI

## Why CI Security Matters?

CI pipelines often access

- Production servers
- Cloud accounts
- Databases
- Secrets

Poor security can expose the entire application.

---

## Security Workflow

```text
GitHub

↓

Secrets

↓

Runner

↓

Application
```

---

## Least Privilege Principle

Only give permissions that are required.

Example

Instead of

```text
Full Repository Access
```

Use

```text
Read Repository

Write Packages
```

---

## Secret Masking

GitHub automatically hides secrets inside logs.

Instead of

```text
AKIA123456789
```

GitHub displays

```text
********
```

---

## Dependency Scanning

Checks project dependencies for known vulnerabilities.

```text
Project

↓

Dependencies

↓

Security Database

↓

Vulnerabilities Found
```

---

## Secret Scanning

GitHub detects accidentally committed

- API Keys
- Passwords
- Tokens

---

## Code Scanning

Analyzes source code for

- Bugs
- Security flaws
- Unsafe patterns

---

## OIDC (OpenID Connect)

Traditional Way

```text
GitHub

↓

AWS Secret

↓

Deploy
```

Modern Way

```text
GitHub

↓

Temporary Token

↓

AWS

↓

Deploy
```

Advantages

- No long-term credentials
- Better security
- Automatic token expiration

---

## Security Best Practices

✔ Use Secrets

✔ Pin Action Versions

✔ Use Least Privilege

✔ Enable Secret Scanning

✔ Enable Dependency Scanning

✔ Avoid Hardcoded Credentials

---

# Module 30 — Branch Protection Rules

## Why Branch Protection?

Imagine anyone can directly push to

```text
main
```

One mistake could break production.

Branch Protection prevents this.

---

## Protected Branch Workflow

```text
Developer

↓

Pull Request

↓

CI Runs

↓

Code Review

↓

Merge Allowed
```

Direct pushes are blocked.

---

## Required Status Checks

GitHub waits until CI succeeds.

```text
Push

↓

Tests

↓

Pass ?

↓

Merge Allowed
```

If tests fail

```text
Merge Blocked
```

---

## Required Reviews

Before merging,

another developer must approve the Pull Request.

```text
Developer A

↓

Pull Request

↓

Developer B Review

↓

Approve

↓

Merge
```

---

## Dismiss Stale Reviews

If new commits are pushed,

previous approvals become invalid.

Reviewer must approve again.

---

## Common Protection Rules

✔ Require Pull Request

✔ Require CI Success

✔ Require Code Review

✔ Require Linear History

✔ Restrict Force Push

✔ Restrict Branch Deletion

---

## Complete Protected Workflow

```text
Feature Branch
      │
      ▼
Pull Request
      │
      ▼
GitHub Actions
      │
      ▼
Tests + Lint + Build
      │
      ▼
Reviewer Approval
      │
      ▼
Merge into Main
```

---

# Key Takeaways

- **Reusable Workflows** eliminate duplicate CI logic across repositories.
- **Composite Actions** package repeated steps into a reusable custom action.
- **Docker in CI** ensures applications are built and tested in a consistent environment before deployment.
- **CI Security** protects secrets, dependencies, source code, and cloud resources using best practices like Secret Scanning, Dependency Scanning, and OIDC.
- **Branch Protection Rules** enforce quality gates by requiring successful CI checks and code reviews before merging into protected branches like `main`.
- These modules introduce the practices that distinguish **production-grade CI pipelines** from simple automation scripts.