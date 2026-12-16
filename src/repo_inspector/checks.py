
"""Repository structure checks."""

from pathlib import PurePosixPath


def has_readme(paths: set[str]) -> bool:
    """Check for a README file in the repository root."""

    return any(
        "/" not in path
        and (
            path.lower() == "readme"
            or path.lower().startswith("readme.")
        )
        for path in paths
    )


def has_license(paths: set[str]) -> bool:
    """Check for a license file in the repository root."""

    return any(
        "/" not in path
        and (
            path.lower() in {"license", "licence", "copying"}
            or path.lower().startswith(
                ("license.", "licence.", "copying.")
            )
        )
        for path in paths
    )


def has_gitignore(paths: set[str]) -> bool:
    """Check for a root .gitignore file."""

    return ".gitignore" in paths


def has_tests(paths: set[str]) -> bool:
    """Detect common test file and directory conventions."""

    for path in paths:
        file = PurePosixPath(path)

        directories = {
            part.lower()
            for part in file.parts[:-1]
        }

        if directories.intersection(
            {"test", "tests", "__tests__"}
        ):
            return True

        name = file.name.lower()

        if (
            name.startswith("test_")
            or name.endswith("_test.py")
            or ".test." in name
            or ".spec." in name
        ):
            return True

    return False


def has_ci(paths: set[str]) -> bool:
    """Check for GitHub Actions workflow files."""

    return any(
        path.startswith(".github/workflows/")
        and path.lower().endswith((".yml", ".yaml"))
        for path in paths
    )


def has_docs(paths: set[str]) -> bool:
    """Check for a documentation directory."""

    return any(
        path.lower().startswith(
            ("docs/", "documentation/")
        )
        for path in paths
    )


def has_agents(paths: set[str]) -> bool:
    """Check for root AI agent instructions."""

    return "AGENTS.md" in paths


def has_contributing(paths: set[str]) -> bool:
    """Check for contribution guidelines."""

    return any(
        path.lower() in {
            "contributing.md",
            ".github/contributing.md",
            "docs/contributing.md",
        }
        for path in paths
    )
