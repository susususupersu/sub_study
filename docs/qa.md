# 검수 대장 (2026-12-08)
초기 구축본; 실제 통계 분석 결과 없음.
- [x] 초기 main 반영 및 Issues #5~#20 등록
- [x] 20종 신규 Labels, 8종 Milestones, 16건 Issue 연결: https://github.com/susususupersu/sub_study/actions/runs/48024466653
- [x] Linux 초기 환경 및 KOSIS 목록 합성 테스트: https://github.com/susususupersu/sub_study/actions/runs/48024927132
- [x] Linux 표준 전처리·관측값 통합·Streamlit 6개 페이지 합성 실증: https://github.com/susususupersu/sub_study/actions/runs/48026089743 (Linux job만 성공)
- [x] 임시 PostgreSQL 16 중복 적재, 별도 DB 백업·복원 및 건수 검증: https://github.com/susususupersu/sub_study/actions/runs/48026089816
- [x] Windows/Linux .venv 설치·pip check 및 재검수: https://github.com/susususupersu/sub_study/actions/runs/48026890569 ; Bug #21 종료
- [x] 16종 스킬 구조 및 8개 초기 노트북 실행: https://github.com/susususupersu/sub_study/actions/runs/48026890569
- [x] 후보 CSV의 로컬 PostgreSQL 적재·중복·충돌 롤백: https://github.com/susususupersu/sub_study/actions/runs/48027389699
- [x] 연도 가로형/복합 헤더 합성 처리 및 로컬 통계 조회 UI: https://github.com/susususupersu/sub_study/actions/runs/48028047912
- [ ] 5인 운영체제/Python/커널/한글폰트/설치 재현
- [ ] 조직 Projects/Discussion/권한 설정 및 실제 PR 실습
- [x] KOSIS 공개 웹 전수 목록 137개 및 공식 분류/표 ID 확보; 기존 81개 화면 대조 일치
- [ ] 개별 통계표 이용조건·모집단·단위·정의 및 인증 API 대조
- [ ] 실제 원본 해시, 스키마, 병합 적합성 및 API 실증
- [ ] 5인 로컬 DB 실증, 공동 DB 선택/승인/접속/권한/복원
- [ ] 5개 실제 분석, 교차 실행, 통계 판단 및 종합 분석
- [ ] 16종 스킬 실제 AI 지원환경 적용 및 사람 검수
- [ ] 5인 모듈/AI/리뷰/발표/기여
- [ ] 실제 대시보드 6페이지, 최종 보고서, Release

- [x] 가로형 합성 CSV → 검수 후보 → 임시 PostgreSQL → 동일 계열 조회: https://github.com/susususupersu/sub_study/actions/runs/48028461706
- [x] 소스 ZIP 및 별도 경로 복원: https://github.com/susususupersu/sub_study/actions/runs/48028461741 (169개 파일, 22개 테스트, 8개 노트북)
- [x] 초기 v0.1.0 프리릴리스 및 ZIP/manifest 실제 등록: https://github.com/susususupersu/sub_study/releases/tag/v0.1.0
- [x] KOSIS 화면 6개 열린 분류 81개 명칭/수록기간 관찰 (후속 전수 확보 완료)
- [x] KOSIS 1차 목록 구조 및 수정 경로 합성 CI 재검수: https://github.com/susususupersu/sub_study/actions/runs/48029730539
- [x] 동일 변경의 PostgreSQL 통합 재검수: https://github.com/susususupersu/sub_study/actions/runs/48029730429
- [x] Windows Python 자동 탐색 개선 및 잘못된 경로 거부/기존 venv 보존: https://github.com/susususupersu/sub_study/actions/runs/48030712675
- [x] 최신 PostgreSQL 통합 재검수: https://github.com/susususupersu/sub_study/actions/runs/48030712706
- [x] 최신 소스 178개, 23개 테스트, 8개 초기 노트북 복원: https://github.com/susususupersu/sub_study/actions/runs/48030712716
- [x] KOSIS 공식 국내 통계 일반 이용조건 확인 (개별 표 예외 검수 미완료)
- [x] v0.1.1 개선 환경 Release 및 ZIP/manifest 실제 등록: https://github.com/susususupersu/sub_study/releases/tag/v0.1.1
- [x] KOSIS 목록받기 > 기업경영 공식 UI 확인 (실제 목록 파일 확보 및 전수 검증은 미완료)

- [x] 대표 2개 표 상세정보: 가중치 적용 표본조사 주석 확인 (실제 자료 및 단위 미확인)
- [ ] 전수 목록 변경 자동검수 및 팀원 교차 검토

- [ ] Organization Projects 실제 생성/연결/17개 업무/필드·뷰/자동 추가 검수: 별도 승인된 조직 Projects 인증 또는 브라우저 조작 필요. 수동 초기화 프로그램 및 무변경 계획 테스트 추가.


## 2026-12-09 문서화·코드 주석·실습 예제 PR #33 후속

PR: https://github.com/susususupersu/sub_study/pull/33
- [x] 한국어 주석·Docstring 보강: `src/`, `scripts/`, `dashboard/`, `database/`, `config/`, Notebook 8개
- [x] 초보자용 코드 읽기 안내: `docs/code-reading-guide.md`
- [x] 실제 테스트 fixture를 활용한 함수별 입력·처리·출력 예제: `docs/code-examples.md`
- [x] Flat CSV 표준화 기대값을 `tests/test_standardize.py`와 대조
- [x] 2행 헤더 wide→long 변환 기대값을 `tests/test_wide.py`와 대조
- [x] 1:1 병합의 unmatched 처리 및 승인 게이트를 `tests/test_validation.py`와 대조
- [x] 분야 결과의 행 방향 결합 및 중복 키 차단을 `tests/test_integration.py`와 대조
- [x] DB 적재·조회는 로컬 DB 및 승인 게이트 설명만 추가, 실제 DB 접속/쓰기 미실시
- [x] 문서 허브·코드 읽기 안내·Repository Map에 코드 예제 문서 링크 추가
- [x] 새 코드 예제 문서 추가 후 PR #33 검수 완료: Initial validation Ubuntu/Windows success (https://github.com/susususupersu/sub_study/actions/runs/48245934541), PostgreSQL fixture validation success (https://github.com/susususupersu/sub_study/actions/runs/48245934490)
- [ ] 팀원 동료 리뷰 및 사용자 최종 승인

**검수 한계:** 코드 예제의 입력·출력 표는 저장소의 합성 fixture와 자동 테스트의 assertion을 근거로 한 기대 결과입니다. 이 작업 세션에서 실제 KOSIS 원자료, 공동 DB, 팀원 5인 PC를 실행한 결과가 아닙니다. `TEST_ONLY` 및 `synthetic` 표식은 유지합니다.

- [x] 코드 예제 문서 포함 최신 PR 커밋 `202cf91b4d044189021132d13f342ffb2fde03a7` CI 재검수 완료: Ubuntu 28 tests passed + Notebook 8개 실행, Windows starter tests + Notebook 8개 실행, PostgreSQL fixture validation success.
- [ ] Windows Notebook 실행 로그에서 pyzmq/tornado Proactor 관련 RuntimeWarning이 반복 관찰되었으나 workflow job은 success로 종료됨. 최신 실행에서 기능 실패나 Connection reset은 확인되지 않았으며, Windows 커널 실행 안정성 관찰 대상으로 남김.

- [x] 문서 허브·시작 안내 갱신 후 최신 head `f4f3ea84cf69a358f903d86e27f4306c9cd1fa27` 재검수: Initial validation Ubuntu/Windows success (https://github.com/susususupersu/sub_study/actions/runs/48246337412), PostgreSQL fixture validation success (https://github.com/susususupersu/sub_study/actions/runs/48246337533). Linux/Windows 각각 28 tests 및 Notebook 8개 실행.
