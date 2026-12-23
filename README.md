
# Python for DevOps: Programming Fundamentals

Part of the **Python DevOps Engineering Mastery** course series.

## Overview

Learn Python programming through practical DevOps examples, from basic programming concepts to building a complete, tested command-line application.

This repository contains the source code, practical exercises, automated tests, and lesson checkpoints for Course 01.

## Course Curriculum

| Section | Topic | Lessons |
|---|---|---:|
| 01 | Introduction and Setup | 4 |
| 02 | Python Fundamentals | 5 |
| 03 | Data Structures and Functions | 5 |
| 04 | Files and Robust Scripts | 4 |
| 05 | Object-Oriented and Tested Python | 4 |
| 06 | Final OpsFlow CLI Project | 2 |
| | Total | 24 |

## Final Project — OpsFlow CLI

OpsFlow is a Python command-line application that analyzes operational logs against an infrastructure inventory.

### Architecture

```text
Application Log      Infrastructure Inventory
      |                         |
      +------------+------------+
                   |
                   v
              OpsFlow CLI
                   |
           +-------+-------+
           |               |
       Log Parser    Inventory Loader
           |               |
           +-------+-------+
                   |
                   v
          Operational Analysis
                   |
          +--------+--------+
          |                 |
      JSON Report       Exit Code
```

### Planned Features

- Command-line argument parsing
- Infrastructure inventory validation
- Incremental log processing
- Severity aggregation
- Malformed record detection
- Unknown-host detection
- JSON report generation
- Diagnostic logging
- Predictable process exit codes
- Automated testing
- Reproducible dependency management

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Application development |
| uv | Project and dependency management |
| Visual Studio Code | Development environment |
| pytest | Automated testing |
| Ruff | Linting and formatting |
| mypy | Static type checking |
| Git | Version control and lesson checkpoints |

## Development Requirements

- Python 3.14
- uv
- Git
- Visual Studio Code

The instructor environment uses Python 3.14.7.

All application demonstrations run locally. No paid cloud subscriptions or external API services are required.

## Exit Codes

| Code | Meaning |
|---|---|
| 0 | Analysis completed without operational findings |
| 1 | Analysis completed with operational findings |
| 2 | Invalid input or execution failure |

## Lesson Checkpoints

Each lesson will have a corresponding Git tag.

Practical checkpoints will be published after their implementation and verification.

## Course Series

1. Python for DevOps — Programming Fundamentals
2. Python for DevOps — Linux, APIs and Database Automation
3. Jenkins CI/CD with Python, Kubernetes and Argo CD
4. Infrastructure Automation with Python, Terraform and Ansible
5. Advanced Python for DevOps and SRE

## Project Status

Under development.

Installation instructions, application examples, and verified lesson checkpoints will be added as implementation progresses.

## Author

Saqib Butt

DevOps, Cloud Infrastructure and Software Engineering

GitHub: https://github.com/gopher-opsx
