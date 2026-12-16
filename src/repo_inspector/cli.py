
"""Command-line entry point."""

import typer
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from rich.progress import track
from rich.text import Text

from repo_inspector import __version__
from repo_inspector.config import GitHubConfig
from repo_inspector.github_client import GitHubClient
from repo_inspector.exceptions import RepoInspectorError
from repo_inspector.analyzer import RepositoryAnalyzer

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


def render_check(value: bool | None) -> Text:
    """Render a repository check result."""

    if value is True:
        return Text("YES", style=ACCENT)

    if value is False:
        return Text("NO", style="red")

    return Text("?", style="dim")


@app.command()
def scan() -> None:
    """Analyze the engineering structure of repositories."""

    try:
        config = GitHubConfig.load()

        with GitHubClient(config) as client:
            repositories = client.list_repositories()
            analyzer = RepositoryAnalyzer(client)

            results = []

            for repository in track(
                repositories,
                description="Analyzing repositories...",
                console=console,
            ):
                result = analyzer.analyze(repository)
                results.append(result)

    except RepoInspectorError as exc:
        error_console.print(
            f"Error: {exc}",
            style="red",
            markup=False,
        )

        raise typer.Exit(code=1) from exc

    table = Table(
        title="Repository Analysis",
        box=box.ROUNDED,
        header_style=f"bold {ACCENT}",
    )

    table.add_column("Repository")
    table.add_column("README", justify="center")
    table.add_column("License", justify="center")
    table.add_column("Gitignore", justify="center")
    table.add_column("Tests", justify="center")
    table.add_column("CI/CD", justify="center")
    table.add_column("Docs", justify="center")
    table.add_column("Agents", justify="center")
    table.add_column("Contributing", justify="center")
    table.add_column("Files", justify="right")
    table.add_column("Status")

    for result in results:

        if result.error:
            status = Text("ERROR", style="red")

        elif result.empty:
            status = Text("EMPTY", style="yellow")

        elif result.truncated:
            status = Text("PARTIAL", style="yellow")

        else:
            status = Text("OK", style=ACCENT)

        table.add_row(
            result.repository.name,
            render_check(result.has_readme),
            render_check(result.has_license),
            render_check(result.has_gitignore),
            render_check(result.has_tests),
            render_check(result.has_ci),
            render_check(result.has_docs),
            render_check(result.has_agents),
            render_check(result.has_contributing),
            (
                str(result.total_files)
                if result.total_files is not None
                else "?"
            ),
            status,
        )

    console.print(table)

    errors = [
        result
        for result in results
        if result.error
    ]

    empty_count = sum(result.empty for result in results)

    partial_count = sum(
        result.truncated for result in results
    )

    console.print(
        Panel(
            f"Repositories analyzed: {len(results)}\n"
            f"Empty repositories: {empty_count}\n"
            f"Partial results: {partial_count}\n"
            f"Errors: {len(errors)}",
            title="Analysis Summary",
            border_style=ACCENT,
        )
    )

    for result in errors:
        error_console.print(
            f"{result.repository.name}: {result.error}",
            style="red",
            markup=False,
        )

def run() -> None:
    app()
