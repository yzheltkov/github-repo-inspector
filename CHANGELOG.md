
# Changelog

All notable changes to GitHub Repository Inspector will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.2.0] - 2026-12-16

### Added

- Repository Analyzer.
- Recursive repository tree inspection using GitHub Git Trees API.
- Eight independent repository structure checks:
  - README detection.
  - License detection.
  - Gitignore detection.
  - Test structure detection.
  - GitHub Actions workflow detection.
  - Documentation detection.
  - AGENTS.md detection.
  - Contribution guidelines detection.
- Repository file counting.
- New `scan` CLI command.
- Rich repository analysis dashboard.
- Repository scanning progress indicator.
- Analysis summary.
- Empty repository handling.
- Truncated repository tree handling.
- Repository-level error handling.
- Repository tree and analysis data models.
- 48 new automated test scenarios.
- CHANGELOG.md.

### Changed

- Extended GitHub API client.
- Extended application data models.
- Expanded CLI functionality.
- Updated README documentation.
- Updated application version to 0.2.0.
- Increased automated test suite from 9 to 57 tests.

## [0.1.0]

### Added

- Authenticated GitHub REST API client.
- GitHub CLI authentication.
- Environment variable authentication.
- Public and private repository discovery.
- Automatic API pagination.
- Secure pagination URL validation.
- Pydantic data models.
- Custom application exceptions.
- API error handling.
- Rate-limit handling.
- Rich terminal interface.
- `repos` CLI command.
- 9 automated tests.
- Git line-ending configuration.

## [0.0.1]

### Added

- Initial project structure.
- Python package configuration.
- CLI entry point.
- `version` CLI command.
- Development dependencies.
- Initial README documentation.
- Gitignore configuration.
