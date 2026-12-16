# GitHub Repository Inspector

**Inspect. Analyze. Improve.**

A cross-platform Python CLI for inspecting GitHub repositories.

## Status

Project foundation (v0.0.1). GitHub API integration is planned for the first feature branch.

## Development setup (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m repo_inspector version
.\.venv\Scripts\python.exe -m pytest
```

Never commit GitHub tokens or other secrets. The future API client will use an environment variable for authentication.

## Roadmap

- GitHub API client with pagination and error handling.
- Repository analysis: README, license, tests and CI metadata.
- Terminal dashboard, filtering and report export.

## Author

Yuri Zheltkov
