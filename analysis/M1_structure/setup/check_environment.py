"""M1 분석에 필요한 Python 버전과 라이브러리 설치 여부를 확인한다."""
from importlib.util import find_spec
from pathlib import Path
import sys

# 공용 버전 기준을 읽기 위해 저장소 루트를 모듈 검색 경로에 추가한다.
ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.check_environment import SUPPORTED_PYTHON  # noqa: E402

M1_MODULES = ("numpy", "pandas", "matplotlib", "streamlit")


def main():
    """요구 버전과 현재 환경을 비교하고, 누락된 라이브러리가 있으면 종료한다."""
    expected = ".".join(map(str, SUPPORTED_PYTHON))
    if sys.version_info[:3] != SUPPORTED_PYTHON:
        raise SystemExit(f"M1에는 Python {expected}이 필요합니다. 현재: {sys.version.split()[0]}")

    # 모듈을 실행하지 않고 설치 여부만 확인한다.
    missing = [module for module in M1_MODULES if find_spec(module) is None]
    if missing:
        raise SystemExit(f"M1 필수 라이브러리 누락: {', '.join(missing)}")

    print(f"M1 환경 확인 완료 · Python {expected} · {', '.join(M1_MODULES)}")


if __name__ == "__main__":
    main()
