# Python Project Template

This repository is a template for a Python project that uses `uv`. It does the basic lifting for a Python project
(dependency management, formatting, linting, testing, CI) so that people can hit the ground running with their ideas.

## Quick Facts
- **Language:** Python `3.14` only (`requires-python = "==3.14.*"`; `.python-version` pins `3.14`; CI tests 3.14).
- **Package manager:** [`uv`](https://docs.astral.sh/uv/) version `0.13.8`. Dependencies live in `pyproject.toml` and
  are locked in `uv.lock`.
- **Task runner:** `make` (all targets are in the `Makefile`).
- **Tests:** `pytest`, in the `tests/` directory.
- **Formatting and linting:** `ruff` (formatter and linter), run through `pre-commit`. Its settings (target Python
  version, line length 80, lint rules) live in `[tool.ruff]` in `pyproject.toml`; the hook version is pinned in
  `.pre-commit-config.yaml`.
- **Type checking:** [`ty`](https://docs.astral.sh/ty/), configured in `[tool.ty]` in `pyproject.toml`.
- **Source package:** `project/`. Its entry point is `project/__main__.py`.
- **Runtime dependency:** `requests`.
- **Dev dependencies** (the `dev` group in `pyproject.toml`): `pre-commit`, `pytest`, `responses`, `ty`.

## Repository Layout
```
.
├── .github/
│   ├── CODEOWNERS
│   ├── pull_request_template.md
│   └── workflows/
│       ├── check-pr-title.yml    # PR title rules
│       └── ci.yaml               # one job: format and lint, type check, tests
├── project/
│   ├── __init__.py
│   └── __main__.py               # entry point: `python -m project`
├── tests/
│   ├── __init__.py
│   └── test_example.py           # reference for how tests are written
├── .pre-commit-config.yaml       # pre-commit hooks (ruff hook version is pinned here)
├── .python-version
├── Makefile
├── pyproject.toml                # project metadata, dependencies, ruff, ty and pytest config
└── uv.lock
```

## Setup and Commands
Run these from the repository root.

1. `make install` creates `.venv` and installs all dependencies from `uv.lock`.
2. `source .venv/bin/activate` activates the environment.

| Command                | What it does                                              |
|------------------------|-----------------------------------------------------------|
| `make install`         | Runs `uv sync`: installs dependencies into `.venv`.       |
| `make run`             | Runs `python -m project`, which executes `project/__main__.py`. |
| `make test`            | Runs `pytest -vs tests/`.                                 |
| `make test-and-fail`   | Runs `pytest -vsx tests/`: stops at the first failure.    |
| `make format`          | Runs `pre-commit run --all-files` (ruff, `ty` type check, and the other hooks). This is the default target. |

The `make` targets call `pytest` and `python` directly, so activate the environment first. Without activating it,
use `uv run pytest tests` and `uv run python -m project` instead.

## Conventions
Follow these when changing code, whether you are a person or an AI assistant.

- **Dependencies:** add them with `uv add <package>`, or `uv add --dev <package>` for development-only tools.
  Never edit `uv.lock` by hand.
- **Formatting:** do not hand-format code. Run `make format`, which applies the `ruff` rules (configured in
  `pyproject.toml`) and the other `pre-commit` hooks. Files may be modified by the run; re-run until it makes no
  changes. Change ruff settings in `pyproject.toml`, not in the hook arguments.
- **Types:** the `ty` hook in `.pre-commit-config.yaml` (run by `make format`) must pass. Add type annotations to new code.
- **Docstrings:** every Python module starts with a docstring before any other statement (enforced by the
  `check-docstring-first` hook).
- **Tests:**
  - Put tests in `tests/`, in files named `test_*.py`, with functions named `test_*`.
  - When several tests share the same logic and differ only in their inputs or expected outputs, write one test
    decorated with [`pytest.mark.parametrize`](https://docs.pytest.org/en/stable/how-to/parametrize.html) instead of
    copying the test or looping inside it.
  - Pass the argument names as a tuple and the cases as a list, and give each case a readable `id` with
    `pytest.param(..., id="...")`.
  - `tests/test_example.py` is a working example, including a parametrized test that expects an exception.
  - Mock HTTP calls with [`responses`](https://github.com/getsentry/responses). Tests must not make real network
    requests.
- **HTTP:** use [`requests`](https://requests.readthedocs.io/en/latest/) for calls to external APIs.

## Before Opening a Pull Request
1. `make format` runs cleanly, including the `ty` type check, and leaves no further changes.
2. `make test` passes.
3. The PR title follows the rules below.

If your PR is not ready for review for whatever reason, please mark it as a
[draft](https://github.blog/news-insights/product-news/introducing-draft-pull-requests/). Do not mark it as open until
all GitHub Actions pass.

### Pull Request Rules
GitHub Actions fail the PR, and block merging, if any of these are not met:
- **Check-PR-Title:** the title is in the present imperative tense (for example "Fix issue in the dispatcher where…" or
  "Improve our handling of…"), not past tense or `-ing` form ("Fixed…", "Fixing…"). The first word must be
  capitalized (a leading emoji is fine), and the title must not start with `WIP`.
- **CI** (the single `ci` job in `ci.yaml`, run on Python 3.14): `pre-commit` finds nothing to change and its hooks
  (including the `ty` type check) pass, and `pytest` passes.

## Required Post-templating Changes
1. Create a new repository, [using this one as a template](https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-repository-from-a-template).
2. Change the `project` folder name to the kebab-case name of your project. Update `python -m project` in the
   `Makefile` to match.
3. Update the information in `pyproject.toml` (name, description, authors) with your project's and your personal
   information.
4. Update the `CODEOWNERS` file so that it uses your GitHub ID and the name of your project folder.
