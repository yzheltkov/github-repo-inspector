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