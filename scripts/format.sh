#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --no-sync ruff format .
uv run --no-sync ruff check --fix .
npx --no-install prettier --write "**/*.md"
