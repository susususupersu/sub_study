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


## 2026-12-09 M3 실제 데이터 적재 승인 게이트 보강
- [x] 실제 적재 시 catalog의 `approved_for_analysis` 및 `usage_rights` 승인 상태 강제
- [x] canonical dataset ID, KOSIS 원문 URL의 orgId/tblId, 분야·모집단·조사방식·기간·차원·단위 필수 검증
- [x] 후보 JSON 증빙에 원본/매핑/출력 SHA256, 프로젝트 상대경로, 행 수, dataset ID 기록 및 검증
- [x] 프로젝트 외부 경로의 원본·매핑, 증빙 해시 불일치, 표명/URL 불일치 적재 차단
- [x] CI 전용 합성 데이터 예외를 명시적으로 격리하고 실제 CLI에는 노출하지 않음
- [x] Linux/Windows 초기 검증 및 PostgreSQL 16 적재·중복·충돌 롤백·가로형 조회 CI 통과: PR #27
- [ ] 실제 KOSIS 개별 표 메타데이터·이용조건 검수 및 실제 원본 수집
- [ ] 5인 로컬 환경에서 승인 게이트 재현
- [ ] 공동 DB 개설·쓰기 권한·복원 검증 (별도 승인 전 미실시)

- [x] 137개 KOSIS catalog 읽기 전용 완전성/승인 준비도 감사 CLI 및 strict CI 검사 추가 (`scripts/audit_catalog.py`, `src/collection/catalog_audit.py`). 공란/ID/URL/연도/권리 상태를 보고하며 catalog 자동 변경·자동 승인은 하지 않음.
