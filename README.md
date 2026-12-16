
# GitHub Repository Inspector

![Version](https://img.shields.io/badge/version-0.2.0-0D1117?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12+-0D1117?style=flat-square&logo=python&logoColor=C4E879)
![HTTPX](https://img.shields.io/badge/HTTPX-0D1117?style=flat-square)
![Pydantic](https://img.shields.io/badge/Pydantic-0D1117?style=flat-square&logo=pydantic&logoColor=C4E879)
![Typer](https://img.shields.io/badge/Typer-0D1117?style=flat-square)
![Rich](https://img.shields.io/badge/Rich-0D1117?style=flat-square)
![Pytest](https://img.shields.io/badge/Pytest-0D1117?style=flat-square&logo=pytest&logoColor=C4E879)
![Tests](https://img.shields.io/badge/tests-57%20passed-C4E879?style=flat-square)

**Inspect. Analyze. Improve.**

A Python CLI tool for inspecting, analyzing and improving GitHub repositories.

GitHub Repository Inspector helps developers understand the engineering structure of their repositories, identify missing project components and maintain consistent development practices.

## Features

### GitHub API Client

- GitHub REST API integration
- Authentication through GitHub CLI or environment variables
- Public and private repository discovery
- Automatic API pagination
- Repository metadata validation
- API error and rate-limit handling
- Secure pagination URL validation

### Repository Analyzer

- Recursive repository tree inspection
- README file detection
- License file detection
- Gitignore file detection
- Automated test structure detection
- GitHub Actions workflow detection
- Documentation directory detection
- AGENTS.md detection
- Contribution guidelines detection
- Repository file counting
- Empty repository handling
- Truncated repository tree handling
- Repository-level error handling

### Command-Line Interface

- Rich terminal interface
- Repository overview tables
- Repository analysis dashboard
- Repository scanning progress indicator
- Color-coded analysis results
- Analysis summary

### Quality Assurance

- Automated unit tests
- Parameterized testing
- HTTP API mocking
- Repository analyzer mocking
- 57 passing automated tests

## Requirements

- Python 3.12+
- Git
- GitHub account
- GitHub CLI or a valid GitHub access token

## Installation

Clone the repository:

```bash
git clone https://github.com/yzheltkov/github-repo-inspector.git
cd github-repo-inspector
```

### Windows

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the virtual environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the package:

```powershell
python -m pip install -e .
```

### macOS / Linux

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the package:

```bash
python -m pip install -e .
```

### Development Installation

Install the package with development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Authentication

### GitHub CLI

The recommended authentication method is GitHub CLI.

Authenticate with your GitHub account:

```bash
gh auth login
```

Verify the authentication status:

```bash
gh auth status
```

GitHub Repository Inspector can retrieve the authentication token directly from GitHub CLI.

### Environment Variables

Alternatively, configure one of the following environment variables:

- `GH_TOKEN`
- `GITHUB_TOKEN`

The token must have sufficient permissions to access the repositories being inspected.

> Never store access tokens in source code, documentation or Git repositories.

## Usage

### Available Commands

| Command | Description |
|---|---|
| `repo-inspector version` | Display the application version |
| `repo-inspector repos` | List GitHub repositories |
| `repo-inspector scan` | Analyze repository structures |
| `repo-inspector --help` | Display available commands |

### Display Application Version

```bash
repo-inspector version
```

### List Repositories

```bash
repo-inspector repos
```

Displays metadata for repositories owned by the authenticated GitHub user.

### Analyze Repositories

```bash
repo-inspector scan
```

Retrieves the repository tree of each repository's default branch and performs independent engineering structure checks.

Example output:

```text
Analyzing repositories... 100%

                      Repository Analysis
+-----------------------+--------+---------+-------+--------+
| Repository            | README | License | Tests | CI/CD  |
+-----------------------+--------+---------+-------+--------+
| github-repo-inspector | YES    | NO      | YES   | NO     |
| example-project       | YES    | YES     | YES   | YES    |
| empty-project         | NO     | NO      | NO    | NO     |
+-----------------------+--------+---------+-------+--------+

Analysis Summary

Repositories analyzed: 3
Empty repositories: 1
Partial results: 0
Errors: 0
```

The output above is an illustrative example. The actual dashboard includes all available repository checks.

### Run as a Python Module

The application can also be executed directly as a Python module:

```bash
python -m repo_inspector version
python -m repo_inspector repos
python -m repo_inspector scan
```

## Repository Analysis

### Repository Checks

| Check | Description |
|---|---|
| README | Detects a README file in the repository root |
| License | Detects LICENSE, LICENCE or COPYING files |
| Gitignore | Detects a root .gitignore file |
| Tests | Detects common test directories and file naming conventions |
| CI/CD | Detects GitHub Actions workflow files |
| Docs | Detects docs or documentation directories |
| Agents | Detects a root AGENTS.md file |
| Contributing | Detects contribution guidelines |
| Files | Counts Git blob entries in the default branch |

### Check Results

| Result | Description |
|---|---|
| YES | Component detected |
| NO | Component not detected |
| ? | Insufficient information to determine the result |

### Repository Status

| Status | Description |
|---|---|
| OK | Repository tree successfully analyzed |
| EMPTY | Repository is empty |
| PARTIAL | GitHub returned a truncated repository tree |
| ERROR | Repository analysis failed |

### Analysis Principles

The analyzer uses the GitHub Git Trees API to retrieve repository structures without downloading file contents.

Each repository is inspected independently.

Repository checks are based on file names, paths and common engineering conventions.

The analyzer distinguishes missing components from components that could not be verified.

A missing component does not necessarily indicate poor repository quality. Different repository types may require different engineering practices.

The current implementation analyzes repository structure, not source code quality, security vulnerabilities, test coverage or documentation content.

## Architecture

### Project Structure

```text
github-repo-inspector/
├── src/
│   └── repo_inspector/
│       ├── __init__.py
│       ├── __main__.py
│       ├── analyzer.py
│       ├── checks.py
│       ├── cli.py
│       ├── config.py
│       ├── exceptions.py
│       ├── github_client.py
│       └── models.py
├── tests/
│   ├── test_analyzer.py
│   ├── test_checks.py
│   ├── test_cli.py
│   └── test_github_client.py
├── .gitattributes
├── .gitignore
├── CHANGELOG.md
├── README.md
└── pyproject.toml
```

### Application Architecture

```mermaid
flowchart TD
    USER[User] --> CLI[CLI Interface]

    CLI --> CONFIG[Configuration]
    CLI --> CLIENT[GitHub Client]
    CLI --> ANALYZER[Repository Analyzer]

    CONFIG --> CLIENT

    CLIENT <--> API[GitHub REST API]
    CLIENT --> MODELS[Data Models]

    ANALYZER --> CLIENT
    ANALYZER --> CHECKS[Repository Checks]
    ANALYZER --> MODELS

    ANALYZER --> REPORT[Analysis Results]
    REPORT --> DASHBOARD[Rich Dashboard]
    DASHBOARD --> USER
```

### Components

| Component | Responsibility |
|---|---|
| CLI | Command processing and terminal output |
| Configuration | Authentication and API configuration |
| GitHub Client | HTTP communication with GitHub |
| Data Models | Data validation and representation |
| Repository Analyzer | Repository analysis orchestration |
| Repository Checks | Independent structure validation |
| Exceptions | Application-specific error handling |
| Rich Dashboard | Presentation of analysis results |

### Design Principles

- Separation of Concerns
- Single Responsibility Principle
- Modular architecture
- Independent business logic
- Explicit error handling
- Validated data models
- Testable components

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| HTTPX | HTTP client |
| Pydantic | Data validation and models |
| Typer | Command-line interface |
| Rich | Terminal visualization |
| Pytest | Automated testing |
| unittest.mock | Dependency mocking |
| GitHub REST API | Repository data source |
| Git | Version control |

## Testing

Install development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Run all automated tests:

```bash
python -m pytest -v
```

Run tests in quiet mode:

```bash
python -m pytest -q
```

Run repository check tests:

```bash
python -m pytest tests/test_checks.py -v
```

Run repository analyzer tests:

```bash
python -m pytest tests/test_analyzer.py -v
```

Run GitHub API client tests:

```bash
python -m pytest tests/test_github_client.py -v
```

### Test Results

Latest verified local test run for version 0.2.0:

```text
57 passed in 2.53s
```

| Test Category | Tests |
|---|---:|
| Existing functionality | 9 |
| Repository Checks | 40 |
| Repository Analyzer | 8 |
| Total | 57 |

Unit tests use HTTPX MockTransport and unittest.mock.

A real GitHub connection is not required to execute the unit test suite.

## Development Workflow

The project follows a feature branch development workflow.

```mermaid
flowchart LR
    ISSUE[GitHub Issue]
    BRANCH[Feature Branch]
    DEV[Implementation]
    TEST[Testing]
    COMMIT[Commit and Push]
    PR[Pull Request]
    REVIEW[Review]
    MERGE[Merge to Main]

    ISSUE --> BRANCH
    BRANCH --> DEV
    DEV --> TEST
    TEST --> COMMIT
    COMMIT --> PR
    PR --> REVIEW
    REVIEW --> MERGE
```

Development principles:

- Issue-driven development
- Feature branch isolation
- Meaningful Git commits
- Automated testing
- Pull Request integration
- Semantic Versioning
- Changelog maintenance

## Roadmap

### v0.0.1 — Project Foundation

- [x] Initial project structure
- [x] Python package configuration
- [x] CLI entry point

### v0.1.0 — GitHub API Client

- [x] GitHub authentication
- [x] REST API integration
- [x] Repository discovery
- [x] Automatic pagination
- [x] Data validation
- [x] API error handling
- [x] Initial automated tests

### v0.2.0 — Repository Analyzer

- [x] Git Trees API integration
- [x] Recursive repository inspection
- [x] Repository structure checks
- [x] Repository analysis dashboard
- [x] Progress indicator
- [x] Empty repository handling
- [x] Truncated tree handling
- [x] Extended automated test suite

### v0.3.0 — Repository Health Score

- [ ] Repository scoring system
- [ ] Configurable check weights
- [ ] Repository quality indicators
- [ ] Improvement recommendations
- [ ] Repository ranking

### v0.4.0 — Advanced CLI and Reporting

- [ ] Repository filtering
- [ ] Repository sorting
- [ ] Individual repository inspection
- [ ] JSON report export
- [ ] CSV report export
- [ ] Extended analysis statistics

### v0.5.0 — Automation

- [ ] GitHub Actions integration
- [ ] Automated CI/CD
- [ ] Automated quality checks
- [ ] Code coverage reports
- [ ] Static code analysis
- [ ] Automated package builds

### v1.0.0 — Stable Public Release

- [ ] Stable application interface
- [ ] Complete documentation
- [ ] Cross-platform testing
- [ ] Package distribution
- [ ] Official GitHub release

## Version History

| Version | Description |
|---|---|
| 0.2.0 | Repository Analyzer |
| 0.1.0 | GitHub REST API Client |
| 0.0.1 | Project Foundation |

See [CHANGELOG.md](CHANGELOG.md) for detailed version history.

## Contributing

Suggestions, bug reports and feature requests are welcome.

Please use [GitHub Issues](https://github.com/yzheltkov/github-repo-inspector/issues) to report problems or propose improvements.

## Author

**Yuri Zheltkov**

Software Engineering · ML/DL & AI Engineering · SAP Engineering

[![GitHub](https://img.shields.io/badge/GitHub-yzheltkov-0D1117?style=flat-square&logo=github&logoColor=C4E879)](https://github.com/yzheltkov)

## Project Status

Active development.

Current version: **0.2.0**

---

**Inspect. Analyze. Improve.**
