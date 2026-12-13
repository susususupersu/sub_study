# 공통 실행 환경

## 지원 버전과 설치

- 기본 Python: 3.12. 추가 지원: 3.13. 저장소 기본값은 .python-version의 3.12이다.
- Windows: scripts/setup.bat
- Linux/macOS: bash scripts/setup.sh
- 설치 스크립트는 저장소 안의 .venv에 requirements.txt를 설치하고 pip check를 실행한다.
- Python 설치·전역 PATH 변경·기존 .venv 삭제를 자동 수행하지 않는다. 기존 .venv가 잘못되었으면 오류를 표시하고 그대로 보존한다.
- VS Code에서는 저장소 .venv Python 인터프리터만 선택한다.

## 권장 검수 순서

저장소 루트의 활성 가상환경에서:

    python scripts/check_environment.py
    python -m ruff check src scripts dashboard analysis tests
    python -m pytest -q
    python scripts/run_all.py --mode starter
    python -m streamlit run dashboard/app.py

run_all.py --mode starter는 유지관리 대상 Starter Python 스크립트 15개를 실행한다. pytest는 별도 실행한다. 실제 KOSIS 통계의 정의·모집단 적합성이나 팀원의 실제 분석 결과를 검증하는 도구가 아니다.

## 2026-12-11 이전 Notebook 기반 환경의 역사적 검증 증거

아래 결과는 2026-12-12 Python-only 전환 이전의 검수 이력이다. 현재 환경의 설치·실행 요구사항으로 사용하지 않는다. 기존 notebooks/ 파일은 이전 Git 이력 및 검증된 백업에만 보존하며, 신규 작업은 analysis/ 아래 Python 스크립트로 수행한다.

최신 기능 구현 커밋 f930b8f 기준으로 Windows 단일 PC에서 검증했다.

- Python 3.12.16: 전체 CI pytest 99 passed, Starter Notebook 14/14 PASS, 종료 코드 0.
- Python 3.13.8: 별도 clean Clone에서 전체 CI pytest 99 passed, Starter Notebook 14/14 PASS, 종료 코드 0.
- Python 3.13 검증 Clone의 .venv는 같은 버전의 공통 로컬 가상환경에 Junction 연결했다. 여러 Clone을 동시에 돌리는 검증 구성이지 독립된 6대 PC 또는 6개 OS 사용자 환경 검증은 아니다.
- 두 버전 모두 Ruff, compileall, pip check 및 환경 검사를 통과했다.
- Notebook 실행 중 Windows Proactor/ZMQ RuntimeWarning이 출력되었지만 14개 Notebook과 전체 CI는 성공했다.
- Streamlit 서버는 127.0.0.1:8502에서 시작해 health endpoint HTTP 200 / ok를 반환했다. 실제 브라우저에서 통합 Dashboard와 직무별 6페이지를 각각 열어 페이지 제목·초기 데이터 게이트·오류 표시 여부를 확인한 뒤 서버를 종료했다.
- Dashboard AppTest는 통합 1개와 직무별 6개 페이지의 시작, 미승인 자료 차단, 검색 및 빈 결과 상태를 테스트한다.

## 검증 범위와 한계

- 실제 팀원 6대 PC의 독립 설치·계정별 GitHub 권한·네트워크 환경·사람의 동료 리뷰는 미검증이다.
- 실제 KOSIS 관측값 수집·파일 적재·분석은 수행하지 않았다.
- 브라우저 수동 검수는 7개 페이지의 초기 로딩·콘텐츠 확인이다. 실제 승인 CSV가 연결된 이후의 분석 결과·필터·대규모 데이터 성능 검수는 미실시다.
- 137개 표의 domain/owner는 아직 카탈로그에서 승인되지 않았다. 별도 domain_assignment_candidates.csv는 검토 후보이며 Dashboard의 승인 자료로 사용하지 않는다.
- GitHub Actions run 48807333012 (기능 구현 commit f930b8f), run 48807625384 (분류 후보/검수 기록 commit 5d30fbc), 최신 문서 commit f4b577a의 run 48809664346은 모두 Windows/Linux × Python 3.12/3.13 4개 job 전체 성공했다.

## 복원

검수된 snapshot ZIP은 새 디렉터리에 복원한다. 기존 저장소·원본·개인 작업·가상환경을 덮어쓰지 않는다. 복원 후 setup, check_environment, pytest, Starter Python 스크립트을 재실행하고 snapshot manifest의 SHA256을 비교한다.


## 2026-12-12 최종 실행환경 변경
공통 개발환경은 VS Code + Python 3.12/3.13 + Git + CSV + Streamlit이다. Jupyter, Notebook 실행, 커널 및 Ollama/로컬 AI는 공통·개인 작업공간의 필수 구성에서 제외한다. 기존 notebooks/ 21개 파일은 2026-12-13 E 승인에 따라 활성 트리에서 제외하며, 이전 Git 이력과 검증된 백업에 원본을 보존한다. 신규 작업은 analysis/ 아래 .py 파일로 진행한다. 모든 작업은 AI 없이 실행 가능해야 한다. 무료 AI는 선택 사항이고, 관리자 개인 로컬 AI는 별도 프로젝트로만 사용한다. 외부 AI에 미승인 원본·비밀을 보내지 않는다.
