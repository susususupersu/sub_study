from pathlib import Path
# 이 파일(src/common/paths.py)에서 두 단계 위가 저장소 루트입니다.
# 실행 위치가 달라도 데이터·설정 파일 경로를 일관되게 찾도록 합니다.
ROOT = Path(__file__).resolve().parents[2]

