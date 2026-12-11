# 대한민국 중견기업 종합 데이터 분석 | sub_study

5명이 4주 동안 KOSIS 중견기업기본통계(중견기업, 2015년 이후)를 분석하는 공동 프로젝트입니다.

**현재 상태: 초기 환경 v0.1.1 프리릴리스 배포 완료.** [검수된 초기 환경](https://github.com/susususupersu/sub_study/releases/tag/v0.1.1) · [KOSIS 전수 목록 137개](data/metadata/kosis_web_inventory_full.csv) · [분야 배분 후보](docs/specification/domain-proposal.md). 개별 데이터 정의·원본 검수, 분야 확정, 팀원 환경 검사, 공동 DB 및 실제 분석은 진행 전입니다. 샘플은 합성 테스트 데이터이며 공식 통계가 아닙니다.

## 처음 참여하는 사람
[AI 스킬 선택표](ai/skill-index.md) · [Git 실습](docs/guides/git-lab.md) · [SQL 실습](docs/guides/sql-lab.md) · [보고서 틀](docs/templates/report.md) · [발표 틀](docs/templates/presentation.md)

[공통 전처리·대시보드 실습](docs/guides/data-processing.md) · [분야별 통합 계약](docs/specification/field-contract.md)

[첫 회의 진행표](docs/guides/first-meeting.md) · [KOSIS 전수 목록 수집 가이드](docs/guides/kosis-catalog.md)

[업무별 바로가기 및 첫날 순서](docs/start-here.md) · [공동 DB 후보 비교](docs/guides/cloud-db-comparison.md)

1. [Issues](https://github.com/susususupersu/sub_study/issues)에서 업무를 확인합니다.
2. GitHub Desktop에서 이 저장소를 Clone하고 VS Code로 엽니다.
3. [환경 설치 가이드](docs/guides/setup.md)에 따라 Python, PostgreSQL, DBeaver를 준비합니다.
4. Windows는 저장소 루트에서 `scripts\setup.bat` 실행, macOS/Linux는 `bash scripts/setup.sh` 실행. VS Code에서 .venv 커널 선택.
5. `notebooks/00_environment.ipynb`를 Restart & Run All합니다.
6. [데이터 규격](docs/specification/data.md), [Git 협업](docs/guides/git.md), [AI 활용](docs/guides/ai.md)을 읽습니다.
7. Issue별 Branch에서 작업 → 로컬 검사 → Push → PR → 동료 리뷰 → 테스트 통과 후 병합.

## 4주 진행 순서
| 주 | 핵심 | 통과 조건 |
|---|---|---|
| 1 | 환경·전체 통계표 목록·분야 합의 | 5인 실행, 담당자 배정 |
| 2 | 수집·전처리·PostgreSQL 적재 | 원본 해시, 데이터 정의, SQL 조회 |
| 3 | 분야별 분석·공통 모듈·교차 검수 | 5개 분석 결과 재현 |
| 4 | 종합 분석·대시보드·PDF·발표·포트폴리오 | 전체 재현, 최종 Release |

[전체 명세](docs/specification/project.md) · [운영 보드 및 마일스톤 계획](docs/guides/github-admin.md) · [업무 대장](docs/workplan.md) · [DB 안내](docs/guides/database.md) · [최종 검수표](docs/qa.md)

## 개발·분석 참고자료
[문서 허브 — 저장소 구조·데이터 흐름·개발·분석·결과물·워크플로](docs/README.md)

## 폴더
- data/: 원본/메타데이터/생성 데이터
- database/: PostgreSQL 스키마·마이그레이션·SQL
- src/: 공통 및 분야별 Python 모듈
- notebooks/: 독립 분석 5개 + 종합
- dashboard/: Streamlit/Plotly 공통 틀
- ai/ 및 .github/skills/: 팀 공통 AI 지침
- portfolio/: 개인별 기여 증빙
- scripts/ 및 tests/: 설치·실행·검수

## 실행 (가상환경에서)
```bash
python scripts/check_environment.py
python -m pytest
python scripts/run_all.py
streamlit run dashboard/app.py
```
run_all은 초기 테스트와 환경·합성 실습·분야별·종합 노트북 실행을 검사합니다. 실제 분석 완료를 의미하지 않습니다.
공개 저장소: 비밀번호/API 키/개인정보/재배포 미확인 원본 업로드 금지. 코드 MIT 적용은 5인 동의 후; 데이터는 원출처 이용조건 별도.

