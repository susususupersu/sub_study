# Windows Python 탐색 보완 및 AI 적용 기록
2026-12-08. 초기 구축 후속 지시. Windows 실제 PC의 읽기 전용 점검에서 python 명령의 정상 버전 출력 미확인, py 명령 PATH 미인식 확인. 정확한 설치 유무/경로는 미확정. 개인 장치 정보 및 로컬 파일 경로 공개 금지.
기존 py 또는 python만 사용하는 방식 → 검증된 기존 venv 재사용, 명시적 경로/Launcher/일반 설치 경로/PATH 후보 검증 및 WindowsApps 별칭 제외. 기존 venv 불일치 시 중단. 실제 PC의 설치·PATH·파일 변경 없음. Windows CI 재검수 전 통과로 처리하지 않는다.
AI 명시적 스킬 적용 사례를 ai/examples에 등록. 자동 호출 및 독립 AI 미검증.
