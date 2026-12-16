"""Application configuration and GitHub authentication."""

import os
import subprocess
from dataclasses import dataclass, field

from repo_inspector.exceptions import AuthenticationError


@dataclass(frozen=True)
class GitHubConfig:
    """GitHub API configuration."""

    token: str = field(repr=False)
    base_url: str = "https://api.github.com"
    timeout: float = 30.0
    per_page: int = 100

    @classmethod
    def load(cls) -> "GitHubConfig":
        """Load configuration from environment or GitHub CLI."""

        token = (
            os.getenv("GH_TOKEN")
            or os.getenv("GITHUB_TOKEN")
            or cls._get_cli_token()
        )

        return cls(token=token)

    @staticmethod
    def _get_cli_token() -> str:
        """Retrieve authentication token from GitHub CLI."""

        try:
            result = subprocess.run(
                ["gh", "auth", "token", "--hostname", "github.com"],
                capture_output=True,
                text=True,
                check=True,
                timeout=10,
            )

            token = result.stdout.strip()

            if not token:
                raise AuthenticationError("GitHub token is empty.")

            return token

        except FileNotFoundError as exc:
            raise AuthenticationError(
                "GitHub CLI is not installed or not available in PATH."
            ) from exc

        except subprocess.CalledProcessError as exc:
            raise AuthenticationError(
                "GitHub authentication failed. Run gh auth login."
            ) from exc

        except subprocess.TimeoutExpired as exc:
            raise AuthenticationError(
                "GitHub CLI authentication timed out."
            ) from exc