# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project state

Freshly scaffolded with `uv init --package` (uv_build backend). The only code is a placeholder `main()` in `src/claudeagentsdk/__init__.py`. No dependencies, tests, linter, or formatter are configured yet. Update this file as those are added.

## Tooling

- Python **3.14** (pinned in `.python-version`, `requires-python = ">=3.14"`).
- Managed with **uv**. Use uv for everything rather than pip/venv directly.

```bash
uv sync                      # create .venv and install the project
uv run claudeagentsdk        # run the console entry point (claudeagentsdk:main)
uv add <pkg>                 # add a runtime dependency
uv add --dev <pkg>           # add a dev dependency (e.g. pytest, ruff)
uv build                     # build sdist/wheel into dist/
```

Once pytest is added: `uv run pytest`, and for a single test `uv run pytest path/to/test_file.py::test_name`.

## Layout

- `src/` layout: the importable package is `claudeagentsdk`, under `src/claudeagentsdk/`.
- The `[project.scripts]` entry `claudeagentsdk = "claudeagentsdk:main"` requires `main` to be exported from the package's `__init__.py`. Keep it there, or update `pyproject.toml` if it moves.
