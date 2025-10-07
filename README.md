# Ports & Adapters (Hexagonal) Template

A minimal, testable Python template demonstrating Hexagonal Architecture (Ports & Adapters), built with uv, pytest, ruff, and Pydantic. Includes config overlays, Docker files, gateways, and Sphinx docs.

## What Is Hexagonal Architecture?

- Purpose: Separate your core application logic from the outside world.
- Core ideas:
  - Domain and Use-Cases are framework-agnostic and do not depend on I/O.
  - Ports define abstract capabilities the core needs (e.g., writing, persistence).
  - Adapters implement those capabilities for specific technologies (CLI, console, HTTP, DB, filesystem).
- Benefits: Testability, clear boundaries, easier to swap infrastructure, and long-term maintainability.

In this template:
- Core logic: `application/` (use-cases) and `domain/` (Pydantic entities).
- Ports: `application/ports/` define interfaces consumed by use-cases.
- Adapters: `adapters/` implement ports for real world I/O (CLI inbound, console outbound).
- Gateways: `gateways/` provide reusable infra APIs independent from ports (REST, SQL, filesystem).
- Entrypoint: `entrypoint/` wires everything and provides the `app` CLI.

## Repository Layout

- `entrypoint/cli.py` – Main CLI wiring `app` entrypoint.
- `src/domain/` – Pydantic entities (pure data models).
- `src/application/` – Use-cases and ports (pure business logic and interfaces).
- `src/adapters/` – Inbound/outbound adapters (implement ports; call gateways).
- `src/gateways/` – Technology gateways (REST/SQL/FS) usable by adapters or ports.
- `src/config/` – Settings loader (TOML overlays under `config/`).
- `config/` – `base.toml`, `dev.toml`, `prod.toml` environment overlays.
- `tests/` – Pytest test suite (uses `pytest-mock`).
- `docker/` and `docker-compose.yml` – Containerization for prod/dev.
- `docs/` – Sphinx configuration and Autodoc pages.

## Quickstart

- Install uv: https://docs.astral.sh/uv/getting-started/installation/
- Create and sync venv with dev tools:
  - `uv sync --dev`
- Run the app:
  - `uv run app --name World`
- Test, lint, format, type-check:
  - `uv run pytest -q`
  - `uv run ruff check .`
  - `uv run ruff format .`
  - `uv run mypy src`

## Dev Watch (no Python module)

Use the included shell/PowerShell scripts that leverage uvx + watchmedo to watch files and run all tasks on change.

- macOS/Linux: `bash scripts/watch.sh`
- Windows (PowerShell): `pwsh -File scripts/watch.ps1`

These scripts run, in order: format (ruff), lint (ruff), type-check (mypy), and tests (pytest).

Alternative one-liner (Linux/macOS):

`uvx watchmedo shell-command --recursive --patterns="*.py;*.toml;*.md;*.rst" --command "uv run ruff format . && uv run ruff check . && uv run mypy src && uv run pytest -q" src tests`

## Sphinx Docs (Autodoc)

- Build HTML docs:
  - `uv run sphinx-build -b html docs docs/_build/html`
- Open `docs/_build/html/index.html` in your browser.

Autodoc pages are in `docs/api.md` and include modules from `entrypoint`, `application`, and `gateways`.

## Docker

- Prod:
  - `docker compose up --build app`
- Dev (mounts source):
  - `docker compose up --build dev`

Images use `ghcr.io/astral-sh/uv` for fast, reproducible installs.

## Testing Philosophy

- Unit tests target use-cases and adapters with lightweight fakes/mocks.
- `pytest-mock` is used for patching where needed.
- Gateways have deterministic unit tests (e.g., urllib monkeypatch for REST, in-memory SQLite for SQL, tmpdir for filesystem).
