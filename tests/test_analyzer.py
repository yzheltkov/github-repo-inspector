
"""Tests for repository analyzer."""

from unittest.mock import Mock

import pytest

from repo_inspector.analyzer import RepositoryAnalyzer
from repo_inspector.exceptions import (
    AuthenticationError,
    EmptyRepositoryError,
    GitHubAPIError,
    RateLimitError,
)
from repo_inspector.github_client import GitHubClient
from repo_inspector.models import (
    GitHubRepository,
    GitHubRepositoryTree,
    GitHubTreeEntry,
)


@pytest.fixture
def repository():
    return GitHubRepository.model_validate(
        {
            "id": 1,
            "name": "example",
            "full_name": "user/example",
            "owner": {
                "login": "user",
                "id": 1,
                "avatar_url": "https://example.com/avatar",
            },
            "private": False,
            "html_url": "https://github.com/user/example",
            "default_branch": "main",
            "created_at": "2026-01-01T00:00:00Z",
            "updated_at": "2026-01-01T00:00:00Z",
        }
    )


@pytest.fixture
def client():
    return Mock(spec=GitHubClient)


def make_tree(paths, truncated=False):
    return GitHubRepositoryTree(
        sha="tree-sha",
        truncated=truncated,
        tree=[
            GitHubTreeEntry(
                path=path,
                type="blob",
                sha=f"sha-{index}",
            )
            for index, path in enumerate(paths)
        ],
    )


def test_analyze_repository(client, repository):
    client.get_repository_tree.return_value = make_tree(
        [
            "README.md",
            "LICENSE",
            ".gitignore",
            "tests/test_main.py",
            ".github/workflows/ci.yml",
            "docs/index.md",
            "AGENTS.md",
            "CONTRIBUTING.md",
        ]
    )

    analyzer = RepositoryAnalyzer(client)
    result = analyzer.analyze(repository)

    assert result.has_readme is True
    assert result.has_license is True
    assert result.has_gitignore is True
    assert result.has_tests is True
    assert result.has_ci is True
    assert result.has_docs is True
    assert result.has_agents is True
    assert result.has_contributing is True
    assert result.total_files == 8
    assert result.error is None
    assert result.empty is False

    client.get_repository_tree.assert_called_once_with(
        repository
    )


def test_missing_components(client, repository):
    client.get_repository_tree.return_value = make_tree(
        ["main.py"]
    )

    result = RepositoryAnalyzer(client).analyze(repository)

    assert result.has_readme is False
    assert result.has_tests is False
    assert result.has_ci is False
    assert result.total_files == 1


def test_empty_repository(client, repository):
    client.get_repository_tree.side_effect = (
        EmptyRepositoryError("Empty repository")
    )

    result = RepositoryAnalyzer(client).analyze(repository)

    assert result.empty is True
    assert result.total_files == 0
    assert result.has_readme is False
    assert result.error is None


def test_truncated_tree(client, repository):
    client.get_repository_tree.return_value = make_tree(
        ["README.md"],
        truncated=True,
    )

    result = RepositoryAnalyzer(client).analyze(repository)

    assert result.truncated is True
    assert result.has_readme is True
    assert result.has_tests is None
    assert result.total_files is None


def test_api_error(client, repository):
    client.get_repository_tree.side_effect = (
        GitHubAPIError("Access denied")
    )

    result = RepositoryAnalyzer(client).analyze(repository)

    assert result.error == "Access denied"
    assert result.has_readme is None
    assert result.total_files is None


@pytest.mark.parametrize(
    "exception",
    [AuthenticationError, RateLimitError],
)
def test_critical_errors(client, repository, exception):
    client.get_repository_tree.side_effect = (
        exception("Critical API error")
    )

    with pytest.raises(exception):
        RepositoryAnalyzer(client).analyze(repository)


def test_analyze_all(client, repository):
    client.get_repository_tree.return_value = make_tree(
        ["README.md"]
    )

    results = RepositoryAnalyzer(client).analyze_all(
        [repository, repository]
    )

    assert len(results) == 2
    assert all(result.has_readme for result in results)
    assert client.get_repository_tree.call_count == 2
