"""개발 PC의 Python 버전과 필수 라이브러리 설치 여부를 빠르게 확인합니다."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import importlib
from src.visualization.style import configure

def main():
    """환경 검사를 실행하고 DB/실제 데이터 검증과 구분해 결과를 출력합니다."""
    if sys.version_info[:2] != (3, 12):
        raise SystemExit("Provisional Python 3.12 required; team version pending.")
    # import가 성공하는지 확인하는 단계입니다. DB 서버 접속이나 KOSIS 호출은 하지 않습니다.
    for mod in ("pandas","numpy","scipy","sqlalchemy","psycopg","streamlit","plotly","ipykernel"):
        importlib.import_module(mod)
    print("Python:", sys.version.split()[0], "font:", configure() or "NOT VERIFIED")
    print("Import check passed. DB and real data are separate tests.")

if __name__ == "__main__":
    main()

