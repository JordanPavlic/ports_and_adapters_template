param()

$ErrorActionPreference = 'Stop'

function Require-Cmd($name) {
  if (-not (Get-Command $name -ErrorAction SilentlyContinue)) {
    Write-Error "Missing required command: $name"
  }
}

Require-Cmd uv

$cmd = @(
  'uv run ruff format .',
  'uv run ruff check .',
  'uv run mypy src',
  'uv run pytest -q'
) -join ' && '

uvx watchmedo shell-command `
  --recursive `
  --patterns='*.py;*.toml;*.md;*.rst' `
  --command "$cmd" `
  src tests

