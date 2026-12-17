"""Show current data-folder status without downloading or altering source data."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.setup_data_workspace import print_status, workspace_status  # noqa: E402


if __name__ == "__main__":
    print_status(workspace_status())
