````markdown
# 🚀 Continuous Integration (CI) using GitHub Actions
## Module 6–10 Complete Notes (First Principles)

---

# Module 6 — YAML (YAML Ain't Markup Language)

## What is YAML?

YAML is a **human-readable data serialization language** used to define configurations.

GitHub Actions workflows are written in YAML.

Unlike programming languages, YAML **does not execute logic**. It only describes the configuration that GitHub Actions should follow.

---

## Why GitHub Actions Uses YAML?

Instead of writing Python or Java code to define a workflow, GitHub reads a YAML file and understands:

- When to run
- What machine to use
- Which jobs to execute
- Which commands to run

Think of YAML as an **instruction sheet**.

```text
Developer

↓

Writes YAML

↓

GitHub Reads YAML

↓

Creates Workflow

↓

Runner Executes Commands
```

---

## Basic YAML Syntax

### Key-Value Pair

```yaml
name: Python CI
```

- `name` → Key
- `Python CI` → Value

---

### Nested Values (Indentation)

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
```

Indentation represents hierarchy.

Never use tabs.

Always use spaces.

---

### Lists

```yaml
python-version:
  - "3.10"
  - "3.11"
  - "3.12"
```

or

```yaml
python-version: [3.10, 3.11, 3.12]
```

---

### Dictionary (Object)

```yaml
env:
  APP_NAME: MLProject
  VERSION: 1.0
```

---

### Boolean Values

```yaml
enabled: true
debug: false
```

---

### Numbers

```yaml
version: 1
timeout: 30
```

---

### Strings

```yaml
name: GitHub Actions
```

Quotes are optional unless special characters are present.

---

### Comments

```yaml
# Install Python
```

Everything after `#` is ignored.

---

### Multi-line Strings

```yaml
message: |
  This is line 1.
  This is line 2.
```

---

## YAML Rules

- Indentation matters.
- Use spaces (not tabs).
- Keys are case-sensitive.
- Child elements must be indented consistently.

Correct:

```yaml
jobs:
  build:
    runs-on: ubuntu-latest
```

Incorrect:

```yaml
jobs:
build:
runs-on: ubuntu-latest
```

---

## YAML Hierarchy Example

```text
Workflow
│
├── name
├── on
└── jobs
      │
      └── build
            │
            ├── runs-on
            └── steps
```

---

# Module 7 — Workflow File

## What is a Workflow?

A workflow is an automation pipeline defined inside a YAML file.

Every workflow lives inside:

```text
.github/
└── workflows/
      ci.yml
```

GitHub automatically scans this folder.

---

## Workflow File Structure

```yaml
name: Python CI

on:
  push:

jobs:
  build:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4
      - run: echo "Hello World"
```

---

## Main Sections

### name

Human-readable workflow name.

```yaml
name: Python CI
```

Appears inside the GitHub Actions tab.

---

### on

Specifies **when** the workflow should start.

Example:

```yaml
on:
  push:
```

---

### jobs

Contains one or more jobs.

```yaml
jobs:
  build:
```

---

### runs-on

Specifies the operating system.

```yaml
runs-on: ubuntu-latest
```

---

### steps

Defines the sequence of actions.

```yaml
steps:
```

Steps execute from top to bottom.

---

### uses

Runs an existing reusable Action.

Example:

```yaml
uses: actions/checkout@v4
```

---

### run

Runs shell commands.

Example:

```yaml
run: python app.py
```

---

### env

Defines environment variables.

```yaml
env:
  APP_NAME: MyProject
```

---

### if

Runs a step only when a condition is true.

```yaml
if: github.ref == 'refs/heads/main'
```

---

## Internal Workflow Execution

```text
GitHub Detects Event
          ↓
Read ci.yml
          ↓
Parse YAML
          ↓
Create Runner
          ↓
Execute Jobs
          ↓
Execute Steps
          ↓
Generate Logs
```

---

## Workflow Folder Structure

```text
project/

.github/
└── workflows/
      ci.yml
      test.yml
      docker.yml
```

Each file is a separate workflow.

---

# Module 8 — Workflow Triggers

## What is a Trigger?

A trigger tells GitHub **when to execute a workflow**.

Without a trigger, the workflow never runs.

---

## Common Triggers

### push

Runs after every push.

```yaml
on:
  push:
```

Workflow:

```text
Developer
      ↓
git push
      ↓
GitHub
      ↓
Workflow Starts
```

---

### pull_request

Runs when a Pull Request is opened, updated, or synchronized.

```yaml
on:
  pull_request:
```

---

### workflow_dispatch

Manual trigger.

```yaml
on:
  workflow_dispatch:
```

Useful for testing workflows.

---

### schedule

Runs automatically using Cron syntax.

```yaml
on:
  schedule:
    - cron: "0 0 * * *"
```

Example:

Every midnight.

---

### release

Runs whenever a GitHub Release is published.

```yaml
on:
  release:
```

---

### workflow_call

Allows another workflow to call this workflow.

Used for reusable workflows.

---

### workflow_run

Runs after another workflow completes.

Example:

```text
Test Workflow

↓

Deployment Workflow
```

---

## Trigger Comparison

### Push

```text
Developer

↓

Push

↓

Workflow Runs
```

---

### Pull Request

```text
Developer

↓

Open PR

↓

Workflow Runs
```

---

### Manual

```text
Developer

↓

Click Run Workflow

↓

Workflow Starts
```

---

### Scheduled

```text
GitHub Clock

↓

Cron Time

↓

Workflow Starts
```

---

## Multiple Triggers

One workflow can have multiple triggers.

```yaml
on:
  push:
  pull_request:
  workflow_dispatch:
```

---

# Module 9 — Runners

## What is a Runner?

A Runner is the machine that executes a workflow.

Without a Runner, nothing can be executed.

---

## Runner Lifecycle

```text
Workflow Triggered
        ↓
Runner Created
        ↓
Repository Downloaded
        ↓
Dependencies Installed
        ↓
Steps Executed
        ↓
Runner Destroyed
```

Every GitHub-hosted Runner starts fresh.

---

## GitHub Hosted Runner

GitHub provides virtual machines.

Supported operating systems:

```text
Ubuntu

Windows

macOS
```

Example:

```yaml
runs-on: ubuntu-latest
```

Advantages:

- No setup
- Automatically maintained
- Free minutes (depending on plan)

---

## Self Hosted Runner

A machine managed by you.

Can be:

- Laptop
- Desktop
- Server
- Cloud VM

Advantages:

- Full control
- Custom software
- Better performance
- Unlimited customization

Disadvantages:

- Maintenance responsibility
- Security management

---

## Runner File System

Every new workflow starts with an empty machine.

Only after checkout:

```text
Runner

↓

actions/checkout

↓

Project Files Available
```

---

## Runner Responsibilities

Runner performs:

- Download repository
- Install dependencies
- Execute commands
- Run Actions
- Generate logs
- Upload artifacts

---

# Module 10 — Jobs and Steps

## Workflow Hierarchy

```text
Workflow
      ↓
Jobs
      ↓
Steps
      ↓
Commands / Actions
```

---

## What is a Job?

A Job is a collection of related steps.

Example:

```text
Build Job

↓

Checkout

↓

Install

↓

Build
```

Another Job:

```text
Test Job

↓

Checkout

↓

Install

↓

Run Tests
```

Each Job gets its own Runner.

---

## What is a Step?

A Step is a single task inside a Job.

Example:

```yaml
steps:
  - uses: actions/checkout@v4

  - run: pip install -r requirements.txt

  - run: pytest
```

Steps run sequentially.

---

## Sequential Execution

```text
Step 1

↓

Step 2

↓

Step 3
```

If Step 2 fails,

Step 3 never runs (unless configured otherwise).

---

## Parallel Jobs

Different Jobs can run simultaneously.

```text
Workflow

├── Build Job
├── Test Job
└── Lint Job
```

All three may execute at the same time.

Advantages:

- Faster pipelines
- Better resource utilization

---

## Job Dependency

Sometimes one Job must finish before another.

Example:

```text
Build

↓

Test

↓

Deploy
```

This is achieved using:

```yaml
needs:
```

Example:

```yaml
test:
  needs: build
```

Meaning:

> Run **test** only after **build** succeeds.

---

## Job vs Step

| Job | Step |
|------|------|
| Runs on a separate Runner | Runs inside a Job |
| Can run in parallel | Runs sequentially |
| Contains multiple Steps | Performs one task |
| Can depend on another Job | Depends on previous Step |

---

## Complete Workflow Execution

```text
Developer Pushes Code
          ↓
Trigger Activated
          ↓
Workflow Starts
          ↓
Runner Created
          ↓
Job 1 Starts
          ↓
Step 1 → Checkout
          ↓
Step 2 → Setup Python
          ↓
Step 3 → Install Packages
          ↓
Step 4 → Run Tests
          ↓
Job Finished
          ↓
Job 2 Starts (if needed)
          ↓
Workflow Completed
```

---

# Key Takeaways

- **YAML** is the configuration language used by GitHub Actions.
- Every automation is stored inside `.github/workflows/`.
- A **Workflow** defines the complete CI pipeline.
- **Triggers (`on:`)** decide when the workflow starts.
- A **Runner** is the machine that executes the workflow.
- A **Workflow** contains one or more **Jobs**.
- A **Job** contains multiple **Steps**.
- **Steps** execute sequentially, while **Jobs** can execute sequentially or in parallel.
- `uses:` runs reusable GitHub Actions, while `run:` executes shell commands.
- Understanding these modules enables you to read and write real GitHub Actions workflows confidently.
````
