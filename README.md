# GitHub Repository Inspector

![Version](https://img.shields.io/badge/version-0.1.0-0D1117?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12+-0D1117?style=flat-square&logo=python&logoColor=C4E879)
![HTTPX](https://img.shields.io/badge/HTTPX-0D1117?style=flat-square)
![Pydantic](https://img.shields.io/badge/Pydantic-0D1117?style=flat-square&logo=pydantic&logoColor=C4E879)
![Pytest](https://img.shields.io/badge/Pytest-0D1117?style=flat-square&logo=pytest&logoColor=C4E879)

**Inspect. Analyze. Improve.**

A Python CLI tool for inspecting, analyzing and improving GitHub repositories.

## Features

- GitHub REST API integration
- Authentication through GitHub CLI or environment variables
- Public and private repository discovery
- Automatic API pagination
- Repository metadata validation
- API error and rate-limit handling
- Rich terminal interface
- Automated unit tests

## Requirements

- Python 3.12+
- GitHub account
- GitHub CLI or a valid GitHub access token

## Installation

```bash
git clone https://github.com/yzheltkov/github-repo-inspector.git
cd github-repo-inspector
python -m pip install -e ".[dev]"
```

## Authentication

Authenticate using GitHub CLI:

```bash
gh auth login
```

Alternatively, configure the `GH_TOKEN` or `GITHUB_TOKEN` environment variable.

Never store access tokens in source code or commit them to Git.

## Usage

Display application version:

```bash
repo-inspector version
```

List repositories:

```bash
repo-inspector repos
```

Display available commands:

```bash
repo-inspector --help
```

## Architecture

```text
repo_inspector/
├── __init__.py
├── __main__.py
├── cli.py
├── config.py
├── exceptions.py
├── github_client.py
└── models.py
```

## Testing

```bash
python -m pytest -v
```

Unit tests use HTTPX MockTransport and do not require a real GitHub connection.

## Roadmap

- [x] Project Foundation
- [x] GitHub API Client
- [ ] Repository Analyzer
- [ ] Advanced CLI Dashboard
- [ ] JSON and CSV Export
- [ ] Repository Health Score
- [ ] Automated CI/CD
- [ ] Release v1.0.0

## Author

[Yuri Zheltkov](https://github.com/yzheltkov)

Software Engineering · ML/DL & AI Engineering · SAP Engineering

---

**Inspect. Analyze. Improve.**
