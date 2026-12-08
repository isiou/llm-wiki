#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
uv run --no-sync ruff format --check .
uv run --no-sync ruff check .
npm run format:check
uv run --no-sync python -m unittest discover -s tests -v
uv run --no-sync llm-wiki lint
