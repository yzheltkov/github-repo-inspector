"""GitHub REST API client."""

import httpx
from urllib.parse import quote
from repo_inspector.config import GitHubConfig
from repo_inspector.exceptions import (
    AuthenticationError,
    EmptyRepositoryError,
    GitHubAPIError,
    RateLimitError,
)
from repo_inspector.models import (
    GitHubRepository,
    GitHubRepositoryTree,
)


class GitHubClient:
    """Client for interacting with GitHub REST API."""

    def __init__(self, config: GitHubConfig) -> None:
        self.config = config

        self._client = httpx.Client(
            base_url=config.base_url,
            timeout=config.timeout,
            headers={
                "Authorization": f"Bearer {config.token}",
                "Accept": "application/vnd.github+json",
                "X-GitHub-Api-Version": "2022-11-28",
                "User-Agent": "github-repo-inspector",
            },
        )

    def __enter__(self) -> "GitHubClient":
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()

    def close(self) -> None:
        """Close the HTTP client."""
        self._client.close()

    def _get(
        self,
        endpoint: str,
        params: dict | None = None,
    ) -> httpx.Response:
        """Execute a GET request and handle API errors."""

        try:
            response = self._client.get(
                endpoint,
                params=params,
            )

        except httpx.RequestError as exc:
            raise GitHubAPIError(
                "Unable to connect to GitHub API."
            ) from exc

        if response.status_code == 401:
            raise AuthenticationError(
                "Invalid GitHub credentials."
            )

        if response.status_code in (403, 429):
            if (
                response.status_code == 429
                or response.headers.get("X-RateLimit-Remaining") == "0"
                or response.headers.get("Retry-After")
                or "rate limit" in response.text.lower()
            ):
                raise RateLimitError(
                    "GitHub API rate limit exceeded."
                )

        if (
            response.status_code == 409
            and "git/trees/" in endpoint
            and "empty" in response.text.lower()
        ):
            raise EmptyRepositoryError(
                "The Git repository is empty."
            )
        
        if response.is_error:
            raise GitHubAPIError(
                f"GitHub API returned HTTP {response.status_code}."
            )

        return response

    def get_authenticated_user(self) -> dict:
        """Retrieve the authenticated GitHub user."""

        response = self._get("/user")

        return response.json()

    def list_repositories(self) -> list[GitHubRepository]:
        """Retrieve repositories owned by the authenticated user."""

        repositories: list[GitHubRepository] = []

        endpoint = "/user/repos"

        params = {
            "per_page": self.config.per_page,
            "affiliation": "owner",
            "sort": "updated",
            "direction": "desc",
        }

        while endpoint:
            response = self._get(endpoint, params)

            repositories.extend(
                GitHubRepository.model_validate(item)
                for item in response.json()
            )

            next_link = response.links.get("next", {})
            endpoint = next_link.get("url")

            # Follow pagination only on the configured API host.
            if endpoint:
                next_url = httpx.URL(endpoint)
                base_url = httpx.URL(self.config.base_url)

                if (
                    next_url.scheme != base_url.scheme
                    or next_url.host != base_url.host
                    or next_url.port != base_url.port
                ):
                    raise GitHubAPIError(
                        "Invalid pagination URL."
                    )

            params = None

        return repositories


    def get_repository_tree(
        self,
        repository: GitHubRepository,
    ) -> GitHubRepositoryTree:
        """Retrieve the repository file tree recursively."""

        owner = quote(repository.owner.login, safe="")
        name = quote(repository.name, safe="")
        branch = quote(repository.default_branch, safe="")

        endpoint = (
            f"/repos/{owner}/{name}/git/trees/{branch}"
        )

        response = self._get(
            endpoint,
            params={"recursive": "1"},
        )

        return GitHubRepositoryTree.model_validate(
            response.json()
        )
