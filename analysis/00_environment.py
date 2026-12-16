from pathlib import Path
import sys

# analysis/의 상위 폴더가 저장소 루트입니다. pyproject.toml은 현재 저장소에 없습니다.
ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.check_environment import main  # noqa: E402

if __name__ == "__main__":
    main()
