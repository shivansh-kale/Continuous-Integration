# 🌳 Continuous Integration (CI) Learning Tree

```text
Continuous Integration (CI)
│
├── Module 1 : Introduction to CI
│   ├── What is CI?
│   ├── Why CI Exists
│   ├── Problems Before CI
│   ├── Manual vs Automated Integration
│   ├── CI vs CD vs DevOps vs MLOps
│   ├── CI Workflow
│   └── Core Concepts
│       ├── Commit
│       ├── Push
│       ├── Merge
│       ├── Integration
│       └── Pipeline
│
├── Module 2 : Git Fundamentals
│   ├── clone
│   ├── add
│   ├── commit
│   ├── push
│   ├── fetch
│   ├── pull
│   ├── merge
│   ├── rebase
│   ├── branch
│   ├── checkout
│   ├── reset
│   ├── revert
│   ├── tags
│   └── Git Branch Workflow
│
├── Module 3 : GitHub Basics
│   ├── Repository
│   ├── Fork
│   ├── Pull Request
│   ├── Issues
│   ├── Actions
│   ├── Secrets
│   ├── Releases
│   ├── Environments
│   └── Repository Structure
│
├── Module 4 : CI Workflow
│   ├── Complete Lifecycle
│   ├── Checkout
│   ├── Dependency Installation
│   ├── Testing
│   ├── Linting
│   ├── Build
│   └── Status Generation
│
├── Module 5 : GitHub Actions Basics
│   ├── Workflow
│   ├── Runner
│   ├── Job
│   ├── Step
│   ├── Action
│   └── Marketplace
│
├── Module 6 : YAML
│   ├── Syntax
│   ├── Indentation
│   ├── Lists
│   ├── Objects
│   ├── Comments
│   └── Multi-line Strings
│
├── Module 7 : Workflow Files
│   ├── ci.yml
│   ├── name
│   ├── on
│   ├── jobs
│   ├── runs-on
│   ├── steps
│   ├── uses
│   ├── run
│   ├── env
│   └── if
│
├── Module 8 : Workflow Triggers
│   ├── push
│   ├── pull_request
│   ├── workflow_dispatch
│   ├── schedule
│   ├── release
│   ├── workflow_call
│   └── workflow_run
│
├── Module 9 : Runners
│   ├── GitHub Hosted Runner
│   ├── Self Hosted Runner
│   ├── Runner Lifecycle
│   ├── Operating Systems
│   └── Runner Responsibilities
│
├── Module 10 : Jobs & Steps
│   ├── Workflow Hierarchy
│   ├── Jobs
│   ├── Steps
│   ├── Sequential Execution
│   ├── Parallel Execution
│   └── needs
│
├── Module 11 : GitHub Actions
│   ├── Reusable Actions
│   ├── uses
│   ├── run
│   ├── Marketplace
│   └── Versioning
│
├── Module 12 : Environment Variables
│   ├── Workflow Env
│   ├── Job Env
│   ├── Step Env
│   ├── Repository Variables
│   └── Default Variables
│
├── Module 13 : Expressions & Contexts
│   ├── ${{ }}
│   ├── github
│   ├── env
│   ├── runner
│   ├── secrets
│   ├── matrix
│   ├── needs
│   ├── if
│   └── Built-in Functions
│
├── Module 14 : Secrets
│   ├── Repository Secrets
│   ├── Environment Secrets
│   ├── Organization Secrets
│   ├── Secret Flow
│   └── Security Practices
│
├── Module 15 : Dependency Installation
│   ├── Python
│   ├── NodeJS
│   ├── Java
│   ├── requirements.txt
│   └── Installation Workflow
│
├── Module 16 : Python CI
│   ├── Python Setup
│   ├── Install Packages
│   ├── Project Structure
│   └── Complete Python Pipeline
│
├── Module 17 : Testing
│   ├── Unit Testing
│   ├── Integration Testing
│   ├── Pytest
│   ├── Assertions
│   ├── Test Discovery
│   ├── Exit Codes
│   └── Coverage
│
├── Module 18 : Linting & Formatting
│   ├── Ruff
│   ├── Flake8
│   ├── Pylint
│   ├── Black
│   ├── Static Analysis
│   └── Best Practices
│
├── Module 19 : Build Stage
│   ├── Build Process
│   ├── Python Wheel
│   ├── Java JAR
│   ├── Executables
│   ├── Docker Build
│   └── Build Artifacts
│
├── Module 20 : Matrix Builds
│   ├── Strategy Matrix
│   ├── Python Versions
│   ├── Operating Systems
│   ├── Multi-dimensional Matrix
│   └── Parallel Testing
│
├── Module 21 : Artifacts
│   ├── Upload
│   ├── Download
│   ├── Retention
│   ├── Artifact Lifecycle
│   └── Artifact vs Local File
│
├── Module 22 : Cache
│   ├── Cache Workflow
│   ├── Cache Keys
│   ├── Dependency Cache
│   ├── Cache vs Artifact
│   └── Optimization
│
├── Module 23 : Conditional Execution
│   ├── if
│   ├── success()
│   ├── failure()
│   ├── always()
│   ├── cancelled()
│   └── Branch-based Execution
│
├── Module 24 : Parallel Execution
│   ├── Parallel Jobs
│   ├── Sequential Jobs
│   ├── Performance Benefits
│   └── Resource Optimization
│
├── Module 25 : Job Dependencies
│   ├── needs
│   ├── Dependency Graph
│   ├── Parallel + Dependency
│   └── Execution Order
│
├── Module 26 : Reusable Workflows
│   ├── workflow_call
│   ├── Shared Pipelines
│   ├── Cross Repository Reuse
│   └── Workflow Organization
│
├── Module 27 : Composite Actions
│   ├── action.yml
│   ├── Reusable Steps
│   ├── Composite vs Workflow
│   └── Custom Actions
│
├── Module 28 : Docker in CI
│   ├── Docker Build
│   ├── Docker Image
│   ├── Registry
│   └── Container Workflow
│
├── Module 29 : CI Security
│   ├── Least Privilege
│   ├── Secret Masking
│   ├── Dependency Scanning
│   ├── Code Scanning
│   ├── Secret Scanning
│   └── OIDC
│
├── Module 30 : Branch Protection
│   ├── Required Checks
│   ├── Required Reviews
│   ├── Protected Branches
│   ├── Merge Rules
│   └── Branch Policies
│
├── Module 31 : Notifications
│   ├── GitHub
│   ├── Email
│   ├── Slack
│   ├── Teams
│   └── Discord
│
├── Module 32 : Debugging
│   ├── Logs
│   ├── Exit Codes
│   ├── Workflow Errors
│   ├── Re-run
│   └── Troubleshooting
│
├── Module 33 : Performance Optimization
│   ├── Cache
│   ├── Parallel Jobs
│   ├── Matrix Optimization
│   ├── Reusable Workflows
│   └── Composite Actions
│
├── Module 34 : MLOps CI
│   ├── Data Validation
│   ├── Model Validation
│   ├── DVC
│   ├── MLflow
│   ├── Docker
│   └── ML Pipeline
│
├── Module 35 : Best Practices
    ├── Small Commits
    ├── Fast Pipelines
    ├── Fail Fast
    ├── Modular Workflows
    ├── Protected Main
    ├── Version Pinning
    └── Good Testing

```