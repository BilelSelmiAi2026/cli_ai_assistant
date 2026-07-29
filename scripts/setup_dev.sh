#!/usr/bin/env sh

set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT_DIR"

if [ ! -d ".venv" ]; then
  python3 -m venv .venv
fi

. .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -e .

cd frontend
npm install

echo "\nDevelopment environment is ready."
echo "Activate it with: . .venv/bin/activate"
echo "Then run the backend with: python3 -m uvicorn cli_assistant.web:app --reload --host 127.0.0.1 --port 8000"
echo "And run the frontend with: cd frontend && npm run dev"
