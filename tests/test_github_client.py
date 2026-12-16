
"""Tests for GitHub REST API client."""

import httpx
import pytest

from repo_inspector.config import GitHubConfig
from repo_inspector.github_client import GitHubClient
from repo_inspector.exceptions import (
    AuthenticationError,
    GitHubAPIError,
    RateLimitError,
)


@pytest.fixture
def config() -> GitHubConfig:
    return GitHubConfig(token="test-token")


def create_mock_client(config, handler):
    """Create a client with simulated HTTP responses."""

    client = GitHubClient(config)
    client.close()

    client._client = httpx.Client(
        base_url=config.base_url,
        transport=httpx.MockTransport(handler),
        headers={
            "Authorization": f"Bearer {config.token}",
        },
    )

    return client


def repository_data(repo_id: int, name: str) -> dict:
    """Generate example repository data."""

    return {
        "id": repo_id,
        "name": name,
        "full_name": f"test-user/{name}",
        "owner": {
            "login": "test-user",
            "id": 1,
            "avatar_url": "https://example.com/avatar.png",
        },
        "private": False,
        "description": "Test repository",
        "language": "Python",
        "html_url": f"https://github.com/test-user/{name}",
        "default_branch": "main",
        "stargazers_count": 5,
        "forks_count": 1,
        "open_issues_count": 2,
        "archived": False,
        "created_at": "2026-01-01T00:00:00Z",
        "updated_at": "2026-01-02T00:00:00Z",
        "pushed_at": "2026-01-02T00:00:00Z",
    }


def test_authenticated_user(config):
    def handler(request):
        assert request.url.path == "/user"
        assert request.headers["Authorization"] == "Bearer test-token"

        return httpx.Response(
            200,
            json={"login": "test-user", "id": 1},
        )

    with create_mock_client(config, handler) as client:
        user = client.get_authenticated_user()

    assert user["login"] == "test-user"


def test_list_repositories(config):
    def handler(request):
        return httpx.Response(
            200,
            json=[
                repository_data(1, "python-project"),
                repository_data(2, "cpp-project"),
            ],
        )

    with create_mock_client(config, handler) as client:
        repositories = client.list_repositories()

    assert len(repositories) == 2
    assert repositories[0].name == "python-project"
    assert repositories[0].stargazers_count == 5


def test_pagination(config):
    def handler(request):
        if request.url.params.get("page") == "2":
            return httpx.Response(
                200,
                json=[repository_data(2, "second-project")],
            )

        return httpx.Response(
            200,
            json=[repository_data(1, "first-project")],
            headers={
                "Link": (
                    '<https://api.github.com/user/repos?page=2>; '
                    'rel="next"'
                ),
            },
        )

    with create_mock_client(config, handler) as client:
        repositories = client.list_repositories()

    assert len(repositories) == 2
    assert repositories[1].name == "second-project"


def test_authentication_error(config):
    def handler(request):
        return httpx.Response(
            401,
            json={"message": "Bad credentials"},
        )

    with create_mock_client(config, handler) as client:
        with pytest.raises(AuthenticationError):
            client.get_authenticated_user()


def test_rate_limit_error(config):
    def handler(request):
        return httpx.Response(
            403,
            headers={"X-RateLimit-Remaining": "0"},
        )

    with create_mock_client(config, handler) as client:
        with pytest.raises(RateLimitError):
            client.list_repositories()


def test_api_error(config):
    def handler(request):
        return httpx.Response(500)

    with create_mock_client(config, handler) as client:
        with pytest.raises(GitHubAPIError):
            client.list_repositories()


def test_connection_error(config):
    def handler(request):
        raise httpx.ConnectError(
            "Connection failed",
            request=request,
        )

    with create_mock_client(config, handler) as client:
        with pytest.raises(GitHubAPIError):
            client.list_repositories()


def test_unsafe_pagination_url(config):
    def handler(request):
        return httpx.Response(
            200,
            json=[],
            headers={
                "Link": '<https://example.com/repos>; rel="next"',
            },
        )

    with create_mock_client(config, handler) as client:
        with pytest.raises(GitHubAPIError):
            client.list_repositories()
