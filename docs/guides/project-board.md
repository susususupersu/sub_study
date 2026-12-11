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
- Area option에 `management`가 존재하는지 확인. 원격 Issue #13의 현재 label은 finance이므로 동기화 전 수정안 검토가 필요.
- Project option·View 필터·Workflow 상세는 최신 UI를 다시 읽기 전용 확인한 뒤 정합성 수정안을 적용한다. 구성원 권한 변경은 실제 6명 계정과 역할이 확인되기 전까지 금지한다.

## 로컬 계획
`python scripts/bootstrap_org_project.py`는 계획 출력, `python scripts/bootstrap_tracking.py --dry-run`은 Milestone/Label/6인 신규 Issue 후보를 출력한다. 기존 원격 상태와 예상 Area가 불일치하면 동기화 전에 중단하도록 검증한다. QA Issue #23은 닫힌 검수 이력으로 유지하고 Project 카드만 필요 시 제거한다.
