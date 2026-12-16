#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHON_BIN="${1:-python3.13}"
if [[ ! -x ".venv/bin/python" ]]; then
  if [[ -e ".venv" ]]; then
    echo "Existing .venv is incomplete. It was not deleted or overwritten." >&2
    exit 1
  fi
  if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    echo "Python 3.13.8 was not found. Install it first." >&2
    exit 1
  fi
  "$PYTHON_BIN" -c "import sys; raise SystemExit(sys.version_info[:3] != (3, 13, 8))" || {
    echo "Python 3.13.8 is required. No files were changed." >&2
    exit 1
  }
  "$PYTHON_BIN" -m venv .venv
fi

.venv/bin/python -c "import sys; raise SystemExit(sys.version_info[:3] != (3, 13, 8))" || {
  echo "Existing .venv is not Python 3.13.8. It was not modified." >&2
  exit 1
}
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/check_environment.py
echo "Setup complete. Select .venv in VS Code."
