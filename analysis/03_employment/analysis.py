"""Shared analysis entry point for the employment job domain."""
from pathlib import Path
import sys

# Add the repository root so direct execution can import the shared src package.
ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.analysis import preview_domain  # noqa: E402


if __name__ == "__main__":
    preview_domain("employment")
