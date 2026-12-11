# GitHub Projects 운영 및 검수 상태

Project #1: https://github.com/orgs/susususupersu/projects/1

## 실제 UI 확인 기록 (2026-12-09, 읽기 전용)
- View 탭 5개: 전체 업무, 진행 보드, 4주 로드맵, 검수·승인, 장애 업무.
- Status 6종: Backlog / Ready / In Progress / Review / Approval / Done.
- 사용자 정의 필드 8종: Review owner, Priority, Area, Start date, Due date, Effort, Blocker, Evidence. 기본 필드와 Linked PR/Sub-issues progress를 포함해 화면 컬럼 13개.
- 화면에 Issue #5~#21 및 #23, 총 18개 행 표시. 그 시점의 Status 분포 Backlog 8 / In Progress 7 / Done 3.
- Workflows 4 enabled 표시.
- QA Issue #23에서 신규 Issue 자동 추가, 초기 Backlog, 테스트 Issue Done→closed/completed, 기존 #5~#21 값 보존을 실증.

## 남은 검수
- View별 필터·그룹·정렬 설정 상세, Workflow 4개의 이름·트리거·필터·실행 이력.
- 실제 팀원 6명 권한과 Repository Write/Admin 분리.
- Area option에 management가 존재하는지 확인. 원격 Issue #13의 현재 label은 finance이므로 동기화 전 수정안 검토가 필요.
- Project option·View 필터·Workflow 상세는 최신 UI를 다시 읽기 전용 확인한 뒤 정합성 수정안을 적용한다. 구성원 권한 변경은 실제 6명 계정과 역할이 확인되기 전까지 금지한다.

## 로컬 계획
python scripts/bootstrap_org_project.py는 계획 출력, python scripts/bootstrap_tracking.py --dry-run은 Milestone/Label/6인 신규 Issue 후보를 출력한다. 기존 원격 상태와 예상 Area가 불일치하면 동기화 전에 중단하도록 검증한다. QA Issue #23은 닫힌 검수 이력으로 유지하고 Project 카드만 필요 시 제거한다.

## 6인 전환 점검 (2026-12-11, 읽기 전용)

### 확정된 직무·분석영역
- 01 경영기획 / 기업구조 (structure)
- 02 경영관리 / 경영 (management)
- 03 인사 / 고용·인재 (employment)
- 04 전략기획 / 투자·혁신 (innovation)
- 05 마케팅 / 시장·성장 (market)
- 06 재무·회계·총무 / 재무·회계 (finance)
- 계정 배정은 팀 회의 전까지 하지 않는다.

### 기존 GitHub 업무 데이터 불일치
- Issue #13의 현재 라벨은 area: finance이나 승인된 역할과 로컬 기준은 area: management다. #13을 경영관리로 분류하고, 신규 여섯 번째 재무 분석 Issue에만 area: finance를 사용해야 한다.
- Issue #7, #9, #12~#20에는 5인·5개 분야 또는 SQL/PostgreSQL·DB 중심의 과거 작업 문구가 남아 있다. 날짜가 있는 과거 검수 기록은 이력으로 보존하고, 현재 상단의 목표·체크리스트만 6인·CSV 기반으로 갱신한다.
- Issue #8은 PostgreSQL 로컬 실증 업무다. 현행 프로젝트 명세에서 SQL/PostgreSQL 운영을 제외했으므로, 과거 실증 기록을 보존한 채 not planned로 종료하는 안을 검토한다.
- Issue #11은 PostgreSQL 적재가 아니라 공통 CSV 규격·데이터 품질검수 업무로 전환하는 안을 검토한다.
- 기존 Issue #12~#16은 5개 직무 분석 업무로 재사용하고, #13의 경영관리 분류를 바로잡는다. 여섯 번째 재무·회계 분석 Issue는 신규 1건으로 추가하는 안을 권고한다.
- 기존 #7 공통 환경검수와 #20 최종 기여증빙에 개인별 체크리스트를 두면 된다. 현재 로컬 24개 Issue 후보는 기존 업무와 중복될 수 있으므로 일괄 생성하지 않는다.

### Milestone 및 Project 처리 원칙
- 현재 GitHub Milestone 번호는 M0=#2, M1=#3, M2=#4, M3=#5, M4=#6, M5=#7, M6=#8, M7=#9다. 숫자는 저장소의 실제 번호이며 M1/M4 같은 논리 키와 혼동하지 않는다.
- M1 설명은 6인 Python·VS Code·Git 실행환경, M3 설명은 공통 CSV 규격·품질검수, M4 설명은 6개 직무별 분석·동료 리뷰, M5 설명은 6개 직무 간 교차 분석으로 정합성을 맞추는 안을 검토한다.
- Project #1의 기존 View·필드·Workflow 및 항목 이력은 보존한다. Area 옵션 management 존재 여부와 #13 카드의 실제 Area 값은 권한이 있는 읽기 전용 재조회 후 판단한다.
- 현행 연결 인증으로 Organization Project 세부정보를 읽을 수 없어 최신 View·Workflow·필드 값을 재검증하지 못했다. Project 권한이 확보되기 전까지 Project 변경을 시도하지 않는다.
- 이 절의 Issue·Milestone·Project 변경은 제안 및 검수 결과이며, 원격 반영은 별도 승인 전까지 수행하지 않는다.
