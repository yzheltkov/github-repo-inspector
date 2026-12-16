
"""Tests for repository structure checks."""

import pytest

from repo_inspector import checks


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"README.md"}, True),
        ({"README.rst"}, True),
        ({"readme.txt"}, True),
        ({"README"}, True),
        ({"docs/README.md"}, False),
        ({"main.py"}, False),
        (set(), False),
    ],
)
def test_has_readme(paths, expected):
    assert checks.has_readme(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"LICENSE"}, True),
        ({"LICENSE.md"}, True),
        ({"COPYING"}, True),
        ({"src/LICENSE"}, False),
        (set(), False),
    ],
)
def test_has_license(paths, expected):
    assert checks.has_license(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({".gitignore"}, True),
        ({"src/.gitignore"}, False),
        (set(), False),
    ],
)
def test_has_gitignore(paths, expected):
    assert checks.has_gitignore(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"tests/test_main.py"}, True),
        ({"test_main.py"}, True),
        ({"src/main_test.py"}, True),
        ({"src/main.test.js"}, True),
        ({"src/main.spec.ts"}, True),
        ({"src/__tests__/main.js"}, True),
        ({"src/main.py"}, False),
        (set(), False),
    ],
)
def test_has_tests(paths, expected):
    assert checks.has_tests(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({".github/workflows/ci.yml"}, True),
        ({".github/workflows/build.yaml"}, True),
        ({".github/workflows/README.md"}, False),
        ({"ci.yml"}, False),
        (set(), False),
    ],
)
def test_has_ci(paths, expected):
    assert checks.has_ci(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"docs/index.md"}, True),
        ({"documentation/guide.md"}, True),
        ({"README.md"}, False),
        (set(), False),
    ],
)
def test_has_docs(paths, expected):
    assert checks.has_docs(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"AGENTS.md"}, True),
        ({"src/AGENTS.md"}, False),
        (set(), False),
    ],
)
def test_has_agents(paths, expected):
    assert checks.has_agents(paths) is expected


@pytest.mark.parametrize(
    "paths, expected",
    [
        ({"CONTRIBUTING.md"}, True),
        ({".github/CONTRIBUTING.md"}, True),
        ({"docs/CONTRIBUTING.md"}, True),
        ({"README.md"}, False),
        (set(), False),
    ],
)
def test_has_contributing(paths, expected):
    assert checks.has_contributing(paths) is expected
