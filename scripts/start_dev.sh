#!/usr/bin/env sh
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

if [ ! -d ".venv" ]; then
  echo "No virtual environment found. Run scripts/setup_dev.sh first."
  exit 1
fi

. .venv/bin/activate

cd frontend
npm run dev &
FRONTEND_PID=$!

cleanup() {
  echo "\nShutting down frontend..."
  kill "$FRONTEND_PID" 2>/dev/null || true
}
trap cleanup EXIT INT TERM

cd "$ROOT_DIR"
python3 -m uvicorn cli_assistant.web:app --reload --host 127.0.0.1 --port 8000
