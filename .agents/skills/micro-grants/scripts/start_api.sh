#!/usr/bin/env bash
# Helper script to launch the CivicGraph Advisor FastAPI server for Front-End integration testing.

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../../.." && pwd)"

export PYTHONPATH="${REPO_ROOT}:${PYTHONPATH}"

PORT="${PORT:-8000}"
HOST="${HOST:-0.0.0.0}"

echo "🌐 Starting CivicGraph Advisor API on http://${HOST}:${PORT}..."
echo "Press Ctrl+C to stop."

python3 -m uvicorn agent.api:app --host "${HOST}" --port "${PORT}" --reload
