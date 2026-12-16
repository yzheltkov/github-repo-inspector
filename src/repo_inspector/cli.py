
"""Command-line entry point."""

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from repo_inspector import __version__
from repo_inspector.config import GitHubConfig
from repo_inspector.github_client import GitHubClient
from repo_inspector.exceptions import RepoInspectorError


app = typer.Typer(
    no_args_is_help=True,
    help="Inspect GitHub repositories.",
)

console = Console()
error_console = Console(stderr=True)

ACCENT = "#C4E879"


@app.callback()
def main() -> None:
    """Inspect. Analyze. Improve."""


@app.command()
def version() -> None:
    """Display the installed version."""

    console.print(
        f"GitHub Repository Inspector v{__version__}",
        markup=False,
    )


@app.command()
def repos() -> None:
    """List repositories owned by the authenticated user."""

    try:
        config = GitHubConfig.load()

        with GitHubClient(config) as client:
            with console.status(
                "[bold]Connecting to GitHub...[/bold]",
                spinner="dots",
            ):
                user = client.get_authenticated_user()
                repositories = client.list_repositories()

    except RepoInspectorError as exc:
        error_console.print(f"Error: {exc}", style="red", markup=False)
        raise typer.Exit(code=1) from exc

    public_count = sum(not repo.private for repo in repositories)
    private_count = sum(repo.private for repo in repositories)

    console.print(
        Panel(
            f"Authenticated as: {user['login']}\n"
            f"Total repositories: {len(repositories)}\n"
            f"Public: {public_count}\n"
            f"Private: {private_count}",
            title="GitHub Repository Inspector",
            subtitle=f"v{__version__}",
            border_style=ACCENT,
        )
    )

    table = Table(
        title="GitHub Repositories",
        box=box.ROUNDED,
        header_style=f"bold {ACCENT}",
        show_lines=False,
    )

    table.add_column("#", justify="right")
    table.add_column("Repository")
    table.add_column("Visibility")
    table.add_column("Language")
    table.add_column("Stars", justify="right")
    table.add_column("Forks", justify="right")
    table.add_column("Issues", justify="right")

    for index, repo in enumerate(repositories, start=1):

        visibility = (
            "[yellow]Private[/yellow]"
            if repo.private
            else f"[{ACCENT}]Public[/{ACCENT}]"
        )

        table.add_row(
            str(index),
            repo.name,
            visibility,
            repo.language or "-",
            str(repo.stargazers_count),
            str(repo.forks_count),
            str(repo.open_issues_count),
        )

    console.print(table)

    console.print(
        "\nScan completed successfully.",
        style=ACCENT,
    )


def run() -> None:
    app()
