#!/usr/bin/env bash
set -euo pipefail

# File watcher that formats, lints, type-checks, and runs tests on changes.
# Requires uv and the Python CLI `watchmedo` (from watchdog). No project Python module needed.

if ! command -v uv &>/dev/null; then
  echo "uv is required (https://docs.astral.sh/uv)." >&2
  exit 1
fi

CMD='uv run ruff format . && uv run ruff check . && uv run mypy src && uv run pytest -q'

exec uvx watchmedo \
  shell-command \
  --recursive \
  --patterns="*.py;*.toml;*.md;*.rst" \
  --command "$CMD" \
  src tests

