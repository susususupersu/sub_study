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


## 2026-12-09 Organization Project UI 읽기 전용 확인
- [x] 조직 Project #1 화면 접근 및 프로젝트명 확인: https://github.com/orgs/susususupersu/projects/1/views/1
- [x] 전체 업무 / 진행 보드 / 4주 로드맵 / 검수·승인 / 장애 업무 — 5개 View 이름 확인
- [x] 전체 업무 표에서 Issue #5~#21 및 #23, 총 18개 확인 (Backlog 8 / In Progress 7 / Done 3)
- [x] Title, Assignees, Status, Linked PRs, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area 필드 표시 확인
- [x] Workflows 4 enabled 표시 확인
- [ ] 각 Workflow의 실제 규칙·트리거·실행 이력 및 신규 Issue 자동 추가 테스트
- [ ] 5개 View별 레이아웃·필터·그룹 설정 상세 확인
- [ ] 5인 조직 역할 및 Repository Write/Admin 권한 분리 검수
- [ ] Discussions 카테고리 및 팀원 접근 검수

**검수 한계:** GitHub Projects 화면을 읽기 전용으로 확인. API/GraphQL 설정 조회, UI 변경, 권한 변경, Workflow 실행, 새 Issue 생성은 하지 않았다. 4개 Workflow는 개수만 확인했고 동작을 검증하지 않았다.

- [x] Project 신규 Issue 자동 추가·Backlog 초기 상태·Done 시 자동 종료 동작: QA Issue #23에서 실증 및 기존 #5~#21의 Status/Priority/Area 보존 확인 (https://github.com/susususupersu/sub_study/issues/23)
- [ ] Workflow 4개의 개별 이름·트리거·필터·실행 이력 직접 조회


## 2026-12-09 재확인 — UI 세션 장애 및 미검증 범위
- [x] 전체 업무 화면 재확인: #5~#21 및 #23 총 18개, Backlog 8 / In Progress 7 / Done 3.
- [x] 5개 View 탭명과 13개 필드 헤더 재확인.
- [!] 현재 화면에서 Make a copy / Copy as template 모달이 열린 상태이며 Owner 로딩 실패, `You can’t perform that action at this time`, 다른 탭에서 로그인 상태 변경 알림이 표시됨.
- [ ] 세션 새로고침/재인증 후 각 View의 필터·그룹·정렬 확인.
- [ ] Project Workflow 4개의 개별 규칙과 실행 이력 확인.
- [ ] Project UI에서 실제 변경 작업이 가능한 정상 세션 확보.

**안전조치:** 이번 회차는 읽기 전용 관찰만 수행. Project 복사·템플릿 생성·필드/뷰/Workflow 변경은 하지 않음. UI 세션 상태가 복구되기 전 설정 검수를 완료 처리하지 않음.


## 2026-12-09 08:35 KST Project UI 재확인
- [x] 전체 업무 화면의 페이지 제목 및 5개 View 탭 이름 확인.
- [x] 현재 표시 행 #5~#21 및 #23 총 18개 확인. #22는 미표시이며 삭제/종료 여부는 추론하지 않음.
- [x] 13개 컬럼 헤더 확인: Title, Assignees, Status, Linked pull requests, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area.
- [x] Workflows 링크에 4 enabled 표시 확인.
- [!] breadcrumb의 `@yunsuseol's untitled project`와 페이지 제목의 프로젝트명이 달라 메타데이터 일관성 추가 확인 필요.
- [!] Make a copy / Copy as template 모달의 Owner 로딩 실패, 세션 경고, 새 항목 입력부 액션 오류가 계속 노출됨.
- [ ] 각 View 상세 필터·그룹·정렬 및 Project Workflow 4개 규칙/실행기록 열람.
- [ ] 정상 UI 세션에서 Project 상세 설정 검수.

**범위:** 읽기 전용 관찰만 수행. 생성·복사·수정·삭제·권한 변경·Workflow 실행 없음. 기존 문서의 “UI 접근 불가”는 “표면 정보는 읽히나 상세 설정 검수는 차단”으로 정밀화함.
