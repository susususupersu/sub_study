# 03. Development Guide — 개발·실행·테스트

## 1. 개발 환경 구성

현재 저장소는 Python 3.12를 초기 실행 후보로 지정합니다. 팀원 5명의 실제 OS·Python 패치 버전·Jupyter 커널 검수가 완료되었다는 의미는 아닙니다.

필요 도구: GitHub Desktop, Git, VS Code, Python, VS Code Python/Jupyter 확장, PostgreSQL(로컬 실습), DBeaver.

공식 설치 안내:
- Python: https://www.python.org/downloads/
- VS Code: https://code.visualstudio.com/
- GitHub Desktop: https://desktop.github.com/
- PostgreSQL: https://www.postgresql.org/download/
- DBeaver: https://dbeaver.io/download/

## 2. 최초 설치와 실행

### Windows

저장소 루트에서:

```bat
scripts\setup.bat
.venv\Scripts\python.exe scripts\check_environment.py
.venv\Scripts\python.exe -m pytest
.venv\Scripts\python.exe scripts\run_all.py --mode starter
```

### macOS / Linux

```bash
bash scripts/setup.sh
.venv/bin/python scripts/check_environment.py
.venv/bin/python -m pytest
.venv/bin/python scripts/run_all.py --mode starter
```

VS Code에서 프로젝트의 `.venv` 인터프리터와 Jupyter 커널을 선택합니다. Notebook은 Kernel Restart 후 Run All을 실행합니다. 기존 Python을 삭제하거나 전역 PATH를 임의 변경하지 않습니다. 기존 .venv가 손상/버전 불일치 상태면 스크립트가 보존을 위해 중단할 수 있습니다.

## 3. 자주 사용하는 명령

| 목적 | 명령 | 설명·제한 |
|---|---|---|
| 환경 확인 | `python scripts/check_environment.py` | Python 3.12 및 필수 라이브러리 import 확인. DB 연결 검사는 아님 |
| 전체 테스트 | `python -m pytest` | 단위·통합·UI 등 저장소 테스트 |
| 스타터 실행 | `python scripts/run_all.py --mode starter` | pytest와 Notebook 8개 실행. 실제 분석 데이터 검증은 아님 |
| 대시보드 | `scripts/run_dashboard.bat` 또는 `bash scripts/run_dashboard.sh` | 로컬 Streamlit 앱 실행 |
| SQL 실습 | DBeaver에서 `database/queries/practice/01_sql_lab.sql` | 개인 로컬 DB에서 실습 |
| 합성 전처리 | `python scripts/prepare_data.py --input tests/fixtures/synthetic_flat.csv --mapping tests/fixtures/synthetic_mapping.yaml --output-name synthetic_demo_v1.csv` | 새 interim 후보와 증빙 생성 |
| 합성 가로형 | `python scripts/prepare_data.py --input tests/fixtures/synthetic_wide.csv --mapping tests/fixtures/synthetic_wide_mapping.yaml --output-name synthetic_wide_demo_v1.csv` | 연도 열 변환 실습 |
| 로컬 합성 DB | `python scripts/load_database.py` | localhost의 mid_enterprise_dev만 허용 |

명령은 실행 전에 `docs/guides/setup.md`, `docs/guides/data-processing.md`, `docs/guides/database.md`를 확인합니다.

## 4. Python 코드 구조

| 패키지 | 책임 | 새 코드 작성 예 |
|---|---|---|
| `src/collection` | KOSIS 목록/API 수집 | 목록 계층·응답 검증 |
| `src/common` | 경로·DB·후보 적재·승인 조회 | 공통 기능만 |
| `src/preprocessing` | 원본 변환·표준화·검증 | 명시적 mapping adapter |
| `src/analysis` | 향후 재사용 분석 함수 | 분야 공통 분석 로직 |
| `src/integration` | 분야 결과 통합 | 호환성 검수된 결과 결합 |
| `src/visualization` | 시각화 공통 설정 | 폰트·기본 스타일 |

Notebook 셀에만 반복 구현하지 말고 다른 분야에서 재사용 가능한 기능은 src에 함수로 만들고, 테스트를 추가합니다. 분야 전용 분석 질문은 해당 Notebook/분야 모듈에 둡니다.

## 5. Notebook 작성 규칙

| Notebook | 목적 |
|---|---|
| `00_environment.ipynb` | 환경 재현 |
| `00_synthetic_practice.ipynb` | 합성 fixture 실습 |
| `01_structure/analysis.ipynb` | 기업 구조 |
| `02_finance/analysis.ipynb` | 경영·재무 |
| `03_employment/analysis.ipynb` | 고용·인재 |
| `04_innovation/analysis.ipynb` | 투자·혁신 |
| `05_market/analysis.ipynb` | 시장·성장전략 |
| `99_integration/integration.ipynb` | 분야 결과 종합 |

권장 셀 순서:
1. 분석 개요·목적·질문·가설
2. 데이터 출처·표 ID·기간·모집단·단위·이용조건
3. 실행환경·라이브러리
4. 데이터 불러오기(원본 보존, 사본 `copy()`)
5. 품질 확인·전처리
6. 기술통계·EDA
7. 분석 방법 및 가정 검토
8. 그래프·표
9. 결과 해석(관찰 사실/해석 구분)
10. 한계·재현 방법·출처

Notebook 출력은 민감정보와 대용량 데이터를 포함하지 않게 정리합니다. 실행 순서에 의존하는 숨은 변수, 로컬 절대경로, API 키, 임의 셀 상태를 제거합니다.

## 6. SQL 및 PostgreSQL

- SQL 파일은 `database/queries/<domain>/` 또는 `practice/`에 목적별로 보관합니다.
- 스키마 변경은 `database/schema/` 및 순차 `database/migrations/`에서 검토합니다.
- 로컬 연결은 `.env`의 DATABASE_URL로 설정하고 Git에 추가하지 않습니다.
- 현재 `load_database.py`는 localhost의 `mid_enterprise_dev`에서 합성 fixture만 적재하도록 제한합니다.
- `import_candidate.py`는 명시적 `--reviewed-local-only` 플래그와 로컬 DB 제한을 적용합니다.
- 공동 DB 접속, 계정·권한 변경, 실제 KOSIS 데이터 적재는 별도 승인 전 수행하지 않습니다.

## 7. Streamlit 구조

현재는 **단일 앱**입니다.

- 진입점: `dashboard/app.py`
- 공통 화면/데이터 조회: `dashboard/components/common.py`
- 페이지: `dashboard/pages/1_structure.py` ~ `5_market.py`
- 실행: `streamlit run dashboard/app.py`

각 분야 페이지는 공통 `domain_page()`를 호출하는 구조입니다. 합성 데이터는 체크박스를 통해서만 노출되며 합성 예시임을 표시합니다. 실제 KOSIS 통계는 연결되지 않았습니다. 검수된 로컬 catalog 및 로컬 PostgreSQL 조회 경로가 준비되어 있으나, 실제 표의 승인·적재가 완료된 상태는 아닙니다.

## 8. 테스트 계층

| 테스트 | 대상 |
|---|---|
| 단위 테스트 | ID·메타데이터·표준화·결측·wide 변환 |
| 데이터 검증 | 원본 해시·키 중복·병합 규칙 |
| DB 테스트 | 로컬/격리 fixture 적재·중복·충돌 롤백 |
| 조회 테스트 | 승인 catalog만 읽기·read-only |
| UI 테스트 | 5개 페이지 실행 및 빈/합성 상태 |
| Notebook 테스트 | 셀 실행 및 템플릿 구조 |
| CI | Linux/Windows, PostgreSQL fixture 등 YAML에 정의된 환경 |

테스트 통과는 테스트가 실행된 환경과 입력의 범위 안에서만 유효합니다. 실제 KOSIS 원문, 팀원 PC 5대, 공동 DB를 대신 검증하지 않습니다.

## 9. 문제 발생 시

1. 정확한 명령, OS, Python 버전, 오류 전문을 기록합니다.
2. 원본·기존 .venv·DB를 삭제하지 않습니다.
3. 변경한 파일과 Git diff를 확인합니다.
4. 관련 Issue에서 기존 장애와 해결 이력을 찾습니다.
5. 작은 수정으로 재현 테스트를 만들고, Linux/Windows 및 영향 범위 테스트를 다시 실행합니다.
6. PR에 실행 명령, 테스트 결과, 미검증 환경을 구분해 기록합니다.

## 10. 관련 공식 문서 및 내부 안내

- [설치 가이드](guides/setup.md)
- [Git 협업](guides/git.md)
- [SQL 실습](guides/sql-lab.md)
- [데이터 전처리](guides/data-processing.md)
- [DB 운영](guides/database.md)
- [복원](guides/restore.md)
- [GitHub Actions 문서](https://docs.github.com/actions)
- [Streamlit 문서](https://docs.streamlit.io/)
- [Python 문서](https://docs.python.org/3/)
