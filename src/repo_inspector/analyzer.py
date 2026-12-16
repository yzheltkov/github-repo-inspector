
"""Repository structure analyzer."""

from repo_inspector import checks
from repo_inspector.exceptions import (
    AuthenticationError,
    EmptyRepositoryError,
    GitHubAPIError,
    RateLimitError,
)
from repo_inspector.github_client import GitHubClient
from repo_inspector.models import (
    GitHubRepository,
    RepositoryAnalysis,
)


class RepositoryAnalyzer:
    """Analyze the engineering structure of repositories."""

    def __init__(self, client: GitHubClient) -> None:
        self.client = client

    def analyze(
        self,
        repository: GitHubRepository,
    ) -> RepositoryAnalysis:
        """Analyze a single GitHub repository."""

        try:
            tree = self.client.get_repository_tree(repository)

        except EmptyRepositoryError:
            return RepositoryAnalysis(
                repository=repository,
                empty=True,
                total_files=0,
                has_readme=False,
                has_license=False,
                has_gitignore=False,
                has_tests=False,
                has_ci=False,
                has_docs=False,
                has_agents=False,
                has_contributing=False,
            )

        except (AuthenticationError, RateLimitError):
            raise

        except GitHubAPIError as exc:
            return RepositoryAnalysis(
                repository=repository,
                error=str(exc),
            )

        paths = {
            entry.path
            for entry in tree.tree
            if entry.type == "blob"
        }

        def evaluate(found: bool) -> bool | None:
            """Avoid false negatives for truncated trees."""

            if found:
                return True

            if tree.truncated:
                return None

            return False

        return RepositoryAnalysis(
            repository=repository,
            has_readme=evaluate(checks.has_readme(paths)),
            has_license=evaluate(checks.has_license(paths)),
            has_gitignore=evaluate(checks.has_gitignore(paths)),
            has_tests=evaluate(checks.has_tests(paths)),
            has_ci=evaluate(checks.has_ci(paths)),
            has_docs=evaluate(checks.has_docs(paths)),
            has_agents=evaluate(checks.has_agents(paths)),
            has_contributing=evaluate(
                checks.has_contributing(paths)
            ),
            total_files=(
                None if tree.truncated else len(paths)
            ),
            empty=not tree.tree and not tree.truncated,
            truncated=tree.truncated,
        )

    def analyze_all(
        self,
        repositories: list[GitHubRepository],
    ) -> list[RepositoryAnalysis]:
        """Analyze multiple repositories."""

        return [
            self.analyze(repository)
            for repository in repositories
        ]
