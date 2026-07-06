````markdown
# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 11–15 Complete Notes (First Principles)

---

# Module 11 — GitHub Actions (Reusable Actions)

## What is an Action?

An **Action** is a reusable automation component that performs a specific task inside a workflow.

Instead of writing the same commands repeatedly, GitHub provides reusable Actions.

**Think of an Action as a function in programming.**

```text
Workflow → Job → Step → Action
```

---

## Why Actions?

Without Actions

```text
Checkout Repository
↓
Install Git
↓
Clone Repository
↓
Configure Path
```

With Action

```text
uses: actions/checkout@v4
```

One line replaces many commands.

---

## `uses` vs `run`

### uses

Runs an existing Action.

```yaml
- uses: actions/checkout@v4
```

---

### run

Executes shell commands.

```yaml
- run: python train.py
```

---

## Common GitHub Actions

| Action | Purpose |
|---------|----------|
| actions/checkout | Download repository |
| actions/setup-python | Install Python |
| actions/setup-node | Install NodeJS |
| actions/cache | Cache dependencies |
| upload-artifact | Save files |
| download-artifact | Download saved files |

---

## Action Marketplace

GitHub provides thousands of reusable Actions.

```text
GitHub Marketplace
        ↓
Search Action
        ↓
Copy YAML
        ↓
Use in Workflow
```

---

## Action Versioning

Always specify a version.

```yaml
uses: actions/checkout@v4
```

Avoid

```yaml
uses: actions/checkout
```

Reason:

- Reproducibility
- Stability
- Prevent breaking updates

---

# Module 12 — Environment Variables (env)

## What are Environment Variables?

Environment Variables store reusable values that can be accessed throughout the workflow.

Instead of writing the same value multiple times,

Store once → Use everywhere.

---

## Why Use env?

Without env

```text
Project Name
↓

Written 15 Times
```

With env

```text
Store Once
↓

Reuse Everywhere
```

---

## Levels of Environment Variables

### Workflow Level

Accessible everywhere.

```yaml
env:
  APP_NAME: MLProject
```

---

### Job Level

Available only inside one Job.

```yaml
jobs:
  build:
    env:
      VERSION: 1.0
```

---

### Step Level

Available only in one Step.

```yaml
steps:
  - name: Example
    env:
      NAME: Shivansh
```

---

## Variable Scope

```text
Workflow Env
        │
        ├──────────────┐
        │              │
     Job A          Job B
        │              │
     Step Env      Step Env
```

Inner scopes override outer scopes.

---

## Default GitHub Variables

GitHub automatically provides variables.

Examples:

- github.repository
- github.actor
- github.ref
- github.sha

---

## Repository Variables

Can be stored inside GitHub Settings.

Useful for:

- Project names
- URLs
- Configuration values

Unlike Secrets,

Repository Variables are **not encrypted**.

---

# Module 13 — Expressions & Contexts

## What are Expressions?

Expressions allow GitHub Actions to calculate values dynamically.

Syntax:

```yaml
${{ }}
```

Think of it as Python's f-string.

---

## Example

```yaml
run: echo ${{ github.actor }}
```

Prints

```text
Username of Developer
```

---

## Common Contexts

| Context | Description |
|----------|-------------|
| github | Repository information |
| env | Environment variables |
| runner | Runner details |
| secrets | Repository secrets |
| job | Current Job |
| steps | Previous Step outputs |
| matrix | Matrix values |
| needs | Previous Job outputs |

---

## Frequently Used Expressions

```yaml
${{ github.actor }}
```

Current user.

---

```yaml
${{ github.ref }}
```

Current branch.

---

```yaml
${{ github.sha }}
```

Current commit SHA.

---

## Conditions

Run Steps only when a condition is true.

```yaml
if:
```

Example

```yaml
if: github.ref == 'refs/heads/main'
```

Meaning:

Only run on **main branch**.

---

## Common Functions

| Function | Purpose |
|----------|----------|
| success() | Previous steps passed |
| failure() | Previous step failed |
| always() | Always run |
| cancelled() | Workflow cancelled |

---

## Workflow Example

```text
Push
   │
   ├── Main Branch ──► Deploy
   │
   └── Other Branch ─► Skip Deploy
```

---

# Module 14 — Secrets

## What are Secrets?

Secrets store sensitive information securely.

Examples

- API Keys
- Passwords
- AWS Credentials
- Tokens
- Database URLs

---

## Why Secrets?

Never write this:

```yaml
PASSWORD: admin123
```

Anyone can read it.

Instead

```yaml
${{ secrets.DB_PASSWORD }}
```

---

## Secret Flow

```text
GitHub Secret
       │
Encrypted Storage
       │
Workflow Starts
       │
Runner Receives Secret
       │
Application Uses Secret
```

---

## Types of Secrets

### Repository Secret

Available inside one repository.

---

### Environment Secret

Available only for a specific environment.

Example

```text
Production
↓

Production Secrets
```

---

### Organization Secret

Shared across multiple repositories.

---

## Security Rules

✅ Store credentials as Secrets

✅ Rotate credentials regularly

✅ Give minimum permissions

❌ Never commit secrets into Git

❌ Never print secrets in logs

---

# Module 15 — Installing Dependencies

## Why Install Dependencies?

Every GitHub Runner starts as a **fresh machine**.

Nothing from your local computer exists.

```text
New Runner

↓

Empty Machine

↓

Install Everything

↓

Run Project
```

---

## Python Project

Typical installation

```text
Checkout
→ Setup Python
→ Install pip Packages
→ Run Tests
```

---

Example

```yaml
- uses: actions/setup-python@v5

- run: pip install -r requirements.txt
```

---

## NodeJS Project

```yaml
- uses: actions/setup-node@v4

- run: npm install
```

---

## Java Project

```text
Checkout
→ Setup Java
→ Maven
→ Gradle
```

---

## Dependency Installation Flow

```text
Checkout → Install Language → Install Packages → Verify Installation → Execute Code
```

---

## Why Use requirements.txt?

Instead of

```text
pip install pandas

pip install numpy

pip install matplotlib

pip install scikit-learn
```

Store everything inside

```text
requirements.txt
```

Then

```text
pip install -r requirements.txt
```

Advantages

- Reproducibility
- Easy maintenance
- Version control
- Team collaboration

---

# Key Takeaways

- **Actions** are reusable automation components used with `uses:`.
- **Environment Variables (`env`)** store reusable configuration values.
- **Expressions (`${{ }}`)** make workflows dynamic using GitHub contexts.
- **Secrets** securely store sensitive information like API keys and passwords.
- Every **GitHub Runner** starts with a clean environment, so dependencies must be installed during every workflow run.
- Understanding these concepts prepares you to build real-world CI pipelines with secure, configurable, and reusable workflows.
````

**Tip for your notes:** From this module onward, I recommend keeping each markdown file to **5 modules (≈250–350 lines)**. It stays readable on GitHub and LinkedIn, and Markdown previews remain fast.
