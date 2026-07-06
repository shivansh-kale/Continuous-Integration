````markdown
#  Continuous Integration (CI) using GitHub Actions
## Module 1–5 Complete Notes (First Principles)

---

# Module 1 — Introduction to Continuous Integration (CI)

## What is Continuous Integration (CI)?

### Definition

Continuous Integration (CI) is the practice of **automatically integrating code changes into a shared repository and verifying them through automated checks** whenever developers push new code.

Instead of manually checking whether new code works, CI performs tasks such as:

- Building the project
- Running automated tests
- Checking code quality (linting/formatting)
- Reporting success or failure

**Goal:** Detect bugs as early as possible.

---

## Why was CI Created?

Imagine a team of five developers working on the same project.

Without CI:

- Developers work independently.
- No one knows whether another developer's code broke the project.
- Bugs are discovered only after merging.
- Fixing bugs becomes difficult because many changes are mixed together.

This problem was called **Integration Hell**.

CI solves this by automatically testing every code change immediately after it is pushed.

---

## Problems Before CI

### 1. Integration Hell

Developers worked separately for days or weeks.

```text
Developer A ───────┐
Developer B ───────┤
Developer C ───────┘

        ↓

Merge Everything

        ↓

Hundreds of Conflicts

        ↓

Days of Debugging
```

---

### 2. Late Bug Detection

A bug introduced on Monday might only be discovered on Friday after everyone merges their work.

Finding the root cause becomes much harder.

---

### 3. Manual Testing

Developers manually had to:

- Run tests
- Build software
- Check dependencies
- Verify deployments

This process was slow and error-prone.

---

### 4. Merge Conflicts

When multiple developers modified the same files, Git couldn't always merge them automatically.

Long-lived branches produced larger conflicts.

---

### 5. No Confidence in Releases

Teams were often unsure whether the software actually worked before releasing it.

---

## CI Philosophy

> **Every code change should be verified automatically as soon as it is integrated.**

Instead of trusting humans, CI trusts automation.

---

## Manual vs Automated Integration

### Manual Integration

```text
Developer
     ↓
Write Code
     ↓
Commit
     ↓
Push
     ↓
Someone Runs Tests
     ↓
Someone Builds Project
     ↓
Someone Finds Bugs
     ↓
Merge
```

Problems:

- Slow
- Human mistakes
- Easy to forget
- Not scalable

---

### Automated Integration (CI)

```text
Developer
     ↓
Push Code
     ↓
GitHub Actions
     ↓
Install Dependencies
     ↓
Run Tests
     ↓
Lint Code
     ↓
Build Project
     ↓
Pass / Fail
```

Advantages:

- Fast
- Reliable
- Repeatable
- Immediate feedback
- Runs on every commit

---

## CI vs CD vs DevOps vs MLOps

### Continuous Integration (CI)

**Purpose:** Verify every code change automatically.

Typical tasks:

- Install dependencies
- Run tests
- Run linting
- Build project

**Output:** Verified code.

---

### Continuous Delivery (CD)

**Purpose:** Prepare verified code for deployment.

Tasks:

- Build Docker image
- Package application
- Upload artifacts
- Prepare release

Deployment still requires manual approval.

---

### Continuous Deployment

Every successful build is deployed automatically.

```text
Push
  ↓
Tests Pass
  ↓
Deploy Automatically
```

---

### DevOps

DevOps is a culture combining:

- Development
- Operations
- Automation
- Monitoring
- Deployment

CI and CD are part of DevOps.

---

### MLOps

MLOps extends DevOps for Machine Learning.

Additional responsibilities:

- Data validation
- Dataset versioning (DVC)
- Experiment tracking (MLflow)
- Model validation
- Model registry
- Model deployment
- Model monitoring

---

## Complete CI Workflow

```text
Developer
     ↓
Write Code
     ↓
Git Commit
     ↓
Git Push
     ↓
GitHub Receives Push
     ↓
Workflow Triggered
     ↓
Runner Starts
     ↓
Checkout Repository
     ↓
Install Dependencies
     ↓
Run Tests
     ↓
Run Linter
     ↓
Build Project
     ↓
Generate Status
     ↓
Ready to Merge
```

---

## Important Concepts

### Commit

A snapshot of your project stored in Git.

---

### Push

Uploading local commits to GitHub.

---

### Merge

Combining two branches.

```text
Feature Branch
      ↓
Main Branch
```

---

### Integration

Combining work from multiple developers into one shared codebase.

---

### Pipeline

A sequence of automated tasks.

```text
Checkout
    ↓
Install
    ↓
Test
    ↓
Lint
    ↓
Build
    ↓
Upload Results
```

---

## Benefits of CI

- Detect bugs early
- Reduce merge conflicts
- Improve software quality
- Automate repetitive work
- Increase confidence before merging
- Faster development

---

# Module 2 — Git Fundamentals Required for CI

Git is a **Distributed Version Control System (DVCS)**.

CI depends on Git because every workflow starts after a Git event.

---

## Git Workflow

```text
Working Directory
        ↓
git add
        ↓
Staging Area
        ↓
git commit
        ↓
Local Repository
        ↓
git push
        ↓
Remote Repository (GitHub)
        ↓
GitHub Actions Trigger
```

---

## Essential Git Commands

### git clone

Copies a remote repository to your local computer.

```text
GitHub Repository
        ↓
Local Computer
```

---

### git add

Moves modified files into the staging area.

---

### git commit

Creates a permanent snapshot of staged files.

Every commit contains:

- SHA ID
- Author
- Timestamp
- Commit Message

---

### git push

Uploads commits to GitHub.

Usually triggers CI.

---

### git fetch

Downloads updates without modifying your current branch.

---

### git pull

Equivalent to:

```text
git fetch
      +
git merge
```

Downloads and merges remote changes.

---

### git merge

Combines two branches.

```text
feature/login
      ↓
main
```

---

### git rebase (Basic)

Moves your commits on top of another branch.

Purpose:

- Cleaner history
- Linear commit graph

---

### git branch

Creates or lists branches.

---

### git checkout

Switches between branches.

---

### git reset

Moves the branch pointer backward.

Usually used to undo local commits.

---

### git revert

Creates a new commit that reverses an earlier commit.

Safe for shared repositories.

---

### Tags

Mark important commits.

Example:

```text
v1.0
v2.0
v3.1
```

---

## Git Branching Workflow

```text
Developer
     ↓
Create Feature Branch
     ↓
Write Code
     ↓
Commit
     ↓
Push
     ↓
Open Pull Request
     ↓
GitHub Actions Runs
     ↓
Tests Pass
     ↓
Merge into Main
```

---

# Module 3 — GitHub Basics

GitHub is a cloud platform for hosting Git repositories and collaboration.

GitHub Actions is built into GitHub.

---

## Repository

Stores:

- Source code
- Git history
- Issues
- Releases
- Workflows
- Documentation

---

## Fork

Your own copy of someone else's repository.

Used mainly in open-source projects.

---

## Pull Request (PR)

Requests permission to merge changes.

```text
Feature Branch
      ↓
Pull Request
      ↓
Code Review
      ↓
CI Checks
      ↓
Merge
```

---

## Issues

Track:

- Bugs
- Features
- Improvements
- Tasks

---

## Actions Tab

Displays:

- Workflow runs
- Logs
- Success/Failure
- Workflow history

---

## Secrets

Securely store:

- API Keys
- Passwords
- Tokens
- AWS Credentials

Secrets are encrypted.

---

## Releases

Stable versions of software.

Usually linked with Git Tags.

```text
v1.0
    ↓
Release Notes
    ↓
Download Assets
```

---

## Environments

Different deployment targets.

Examples:

- Development
- Testing
- Staging
- Production

Each environment may have:

- Secrets
- Protection Rules
- Review Requirements

---

## Standard Repository Structure

```text
project/

├── src/
├── tests/
├── .github/
│   └── workflows/
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Module 4 — CI Workflow

A CI workflow is the automated sequence executed after a trigger.

---

## Complete Lifecycle

```text
Write Code
      ↓
Commit
      ↓
Push
      ↓
GitHub
      ↓
Workflow Trigger
      ↓
Runner Starts
      ↓
Checkout Code
      ↓
Install Dependencies
      ↓
Run Tests
      ↓
Run Linter
      ↓
Build Application
      ↓
Generate Logs
      ↓
Workflow Success / Failure
```

---

## Step-by-Step

### 1. Write Code

Developer modifies project files.

---

### 2. Commit

Save changes into Git.

---

### 3. Push

Upload commits to GitHub.

---

### 4. Workflow Trigger

GitHub detects the event.

---

### 5. Runner Starts

A fresh virtual machine is created.

---

### 6. Checkout

Downloads repository into the runner.

---

### 7. Install Dependencies

Examples:

- pip install
- npm install
- Maven
- Gradle

---

### 8. Run Tests

Execute automated test cases.

---

### 9. Run Linter

Check code quality and style.

---

### 10. Build

Compile or package the project.

Examples:

- Docker Image
- Python Wheel
- Java JAR
- Executable

---

### 11. Generate Status

GitHub reports:

- ✅ Success
- ❌ Failed

---

# Module 5 — GitHub Actions Basics

GitHub Actions is GitHub's built-in automation platform.

It automates software workflows.

---

## What is GitHub Actions?

GitHub Actions listens for GitHub events and executes workflows automatically.

Examples of events:

- Push
- Pull Request
- Release
- Schedule

---

## Core Components

### Workflow

The complete automation pipeline.

Stored inside:

```text
.github/workflows/
```

Written in YAML.

---

### Runner

The machine that executes the workflow.

Types:

- GitHub Hosted
- Self Hosted

Each workflow gets a fresh runner.

---

### Job

A workflow contains one or more jobs.

Jobs may run:

- Sequentially
- Parallelly

---

### Step

Each job contains ordered steps.

Example:

```text
Checkout
    ↓
Install Dependencies
    ↓
Run Tests
    ↓
Build
```

---

### Action

Reusable automation components.

Example:

```text
actions/checkout
```

downloads the repository automatically.

---

### GitHub Marketplace

Collection of reusable actions.

Examples:

- Setup Python
- Setup Node
- Docker Build
- AWS Login
- Upload Artifact

---

## GitHub Actions Hierarchy

```text
Workflow
    ↓
Job
    ↓
Step
    ↓
Action / Command
```

Example:

```text
Workflow: Python CI
        ↓
Job: Test
        ↓
Step 1 → Checkout
        ↓
Step 2 → Setup Python
        ↓
Step 3 → Install Requirements
        ↓
Step 4 → Run Pytest
        ↓
Step 5 → Upload Coverage
```

---

## Internal Working

```text
Developer Pushes Code
          ↓
GitHub Detects Event
          ↓
Workflow File Loaded
          ↓
Runner Created
          ↓
Repository Downloaded
          ↓
Jobs Executed
          ↓
Steps Executed
          ↓
Logs Generated
          ↓
Status Sent to GitHub
          ↓
Merge Allowed / Blocked
```

---

# Key Takeaways

- **CI** automatically verifies every code change.
- **Git** provides version control and triggers CI.
- **GitHub** hosts repositories and collaboration tools.
- **GitHub Actions** automates CI/CD workflows.
- A **Workflow** contains one or more **Jobs**.
- A **Job** contains multiple **Steps**.
- A **Step** executes either an **Action** (`uses`) or shell commands (`run`).
- Every workflow runs on a fresh **Runner**.
- These five modules form the conceptual foundation for mastering GitHub Actions and production CI pipelines.
````
