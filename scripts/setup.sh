#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
is_supported_python() {
  "$1" -c "import sys; raise SystemExit(sys.version_info[:3] != (3, 13, 8))" >/dev/null 2>&1
}
is_valid_venv() {
  "$1" -c "import sys; raise SystemExit(not (sys.version_info[:3] == (3, 13, 8) and sys.prefix != sys.base_prefix))" >/dev/null 2>&1
}
if [[ -n "${1:-}" ]]; then
  if ! command -v "$1" >/dev/null 2>&1 || ! is_supported_python "$1"; then
    echo "Requested interpreter must be Python 3.13.8; existing files were not changed." >&2
    exit 1
  fi
fi
if [[ -x ".venv/bin/python" ]]; then
  if ! is_valid_venv ".venv/bin/python"; then
    echo "Existing .venv is incomplete or not Python 3.13.8. It has NOT been deleted or modified." >&2
    echo "Preserve or rename it manually before rebuilding. See docs/guides/setup.md." >&2
    exit 1
  fi
elif [[ -e ".venv" ]]; then
  echo "Existing .venv is incomplete. It has NOT been deleted or modified." >&2
  exit 1
else
  PYTHON_BIN="${1:-}"
  if [[ -n "$PYTHON_BIN" ]]; then
    if ! command -v "$PYTHON_BIN" >/dev/null 2>&1 || ! is_supported_python "$PYTHON_BIN"; then
      echo "Requested interpreter must be Python 3.13.8; existing files were not changed." >&2
      exit 1
    fi
  else
    UV_BIN=""
    if command -v uv >/dev/null 2>&1; then
      UV_BIN="$(command -v uv)"
    elif [[ -x "$HOME/.local/bin/uv" ]]; then
      UV_BIN="$HOME/.local/bin/uv"
    fi
    if [[ -n "$UV_BIN" ]]; then
      candidate="$("$UV_BIN" python find 3.13.8 2>/dev/null || true)"
      if [[ -n "$candidate" ]] && is_supported_python "$candidate"; then
        PYTHON_BIN="$candidate"
      fi
    fi
    if [[ -z "$PYTHON_BIN" ]]; then
      candidate="$(command -v python3.13 || true)"
      if [[ -n "$candidate" ]] && is_supported_python "$candidate"; then
        PYTHON_BIN="$candidate"
      fi
    fi
  fi
  if [[ -z "$PYTHON_BIN" ]]; then
    echo "Python 3.13.8 is required; no automatic install or PATH change performed." >&2
    exit 1
  fi
  "$PYTHON_BIN" -m venv .venv
fi
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pip check
.venv/bin/python scripts/check_environment.py
