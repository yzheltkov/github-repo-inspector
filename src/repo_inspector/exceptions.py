"""Custom application exceptions."""


class RepoInspectorError(Exception):
    """Base application exception."""


class GitHubAPIError(RepoInspectorError):
    """GitHub API request failed."""


class AuthenticationError(GitHubAPIError):
    """GitHub authentication failed."""


class RateLimitError(GitHubAPIError):
    """GitHub API rate limit exceeded."""

class EmptyRepositoryError(GitHubAPIError):
    """The Git repository is empty."""