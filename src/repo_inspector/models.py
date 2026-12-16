
"""GitHub API data models."""

from datetime import datetime

from pydantic import BaseModel


class GitHubOwner(BaseModel):
    """GitHub repository owner."""

    login: str
    id: int
    avatar_url: str


class GitHubRepository(BaseModel):
    """GitHub repository metadata."""

    id: int
    name: str
    full_name: str
    owner: GitHubOwner

    private: bool
    description: str | None = None
    language: str | None = None

    html_url: str
    default_branch: str

    stargazers_count: int = 0
    forks_count: int = 0
    open_issues_count: int = 0

    archived: bool = False

    created_at: datetime
    updated_at: datetime
    pushed_at: datetime | None = None


class GitHubTreeEntry(BaseModel):
    """A file or directory in a Git repository."""

    path: str
    type: str
    sha: str
    size: int | None = None


class GitHubRepositoryTree(BaseModel):
    """Git repository tree returned by GitHub."""

    sha: str
    tree: list[GitHubTreeEntry]
    truncated: bool = False


class RepositoryAnalysis(BaseModel):
    """Repository inspection results."""

    repository: GitHubRepository

    has_readme: bool | None = None
    has_license: bool | None = None
    has_gitignore: bool | None = None
    has_tests: bool | None = None
    has_ci: bool | None = None
    has_docs: bool | None = None
    has_agents: bool | None = None
    has_contributing: bool | None = None

    total_files: int | None = None

    empty: bool = False
    truncated: bool = False
    error: str | None = None
