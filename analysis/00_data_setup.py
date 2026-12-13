from pathlib import Path
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file())
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.data_workspace import workspace_status  # noqa: E402

if __name__ == "__main__":
    status = workspace_status(ROOT)
    for area in status["areas"]:
        print(area["proposed_area"], area["table_candidates"])
    for key in ("total_candidates", "raw_files_received", "approved_datasets"):
        print(key, status[key])
