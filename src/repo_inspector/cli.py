"""Command-line entry point."""

import typer
from rich.console import Console

from repo_inspector import __version__

app = typer.Typer(no_args_is_help=True, help="Inspect GitHub repositories.")
console = Console()


@app.command()
def version() -> None:
    """Display the installed version."""
    console.print(f"GitHub Repository Inspector v{__version__}", markup=False)


@app.callback()
def main() -> None:
    """Inspect. Analyze. Improve."""


def run() -> None:
    app()
