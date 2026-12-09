# Organization Projects 초기 구축 — 실제 프로젝트 검수 중
대상: susususupersu/sub_study, 조직 소유 "중견기업 종합 분석 프로젝트". 기존 저장소 Admin 권한 및 Issues #5~21(열림 16, 종료 1), 8개 Milestone과 라벨 확인. 실제 조직 Project #1: https://github.com/orgs/susususupersu/projects/1 . UI에서 Issue 17개, Status 6종, 추가 필드 8종, 보기 5종 및 검수·장애 보기 필터 저장을 확인했다. 값 입력·로드맵 날짜 연계·상태 정렬·자동화·접근권한·GraphQL 인증 검수는 미완료.
## 준비된 실행 방식
기본은 무변경 dry-run: python scripts/bootstrap_org_project.py
Actions의 Configure organization project (manual) 워크플로는 수동 실행만. apply=false는 인증 없이 구성 계획 출력. apply=true는 별도 승인된 SUB_STUDY_PROJECT_TOKEN 없으면 중단한다. 비밀번호/토큰을 채팅·코드·로그에 입력하지 않는다. 조직 Projects 쓰기와 해당 저장소 읽기/Issues 조회에 필요한 최소 권한의 인증을 조직 관리자가 별도로 승인한다. 장기 조직 자동화는 GitHub App 권장. 기존 일반 Actions 토큰을 조직 권한으로 승격하거나 조직 정책을 바꾸지 않는다.
기존 프로젝트가 같은 이름으로 있으면 생성 중단. 사용자가 실제 번호를 확인해 resume_number로 재개한다. 기존 필드/값과 항목 삭제·덮어쓰기 금지. 재개 과정에서 이미 연결된 업무의 상태/우선순위는 자동 재설정하지 않으므로 누락 값은 UI에서 검수. 오류 발생 시 성공한 변경은 남을 수 있고 다시 생성하지 않는다.
## 설정 목표
Status: Backlog/Ready/In Progress/Review/Approval/Done. 기본 Assignees 및 Milestone 사용. 추가 Review owner(텍스트; Reviewer는 UI 예약어 제한으로 대체), Priority, Area, Start date, Due date, Effort(시간), Blocker, Evidence. 기존 17개 실제 업무 연결. 담당자/일자/시간은 미확정이므로 입력하지 않음. 종료 Issue #21은 Done. 다른 초기 상태는 후보(실제 팀이 검토).
보기: 전체 업무(table), 진행 보드(board), 4주 로드맵(roadmap), 검수·승인(table, Review/Approval), 장애 업무(table, blocked 라벨). 기존 기본 보기는 삭제하지 않음. UI에서 Board 그룹 Status, Roadmap 시작/마감일, 표시 필드 및 업무 필터 확인. Projects Settings > Workflows > Auto-add to project에서 repo:susususupersu/sub_study is:issue 조건을 설정하고 신규 테스트 Issue가 추가되는지 검수. 자동 종료 처리도 팀의 승인 절차와 충돌하지 않도록 검수한다.
## 수동 설정 경로 (토큰 발급 없이)
https://github.com/orgs/susususupersu/projects → New project → Table. 제목/가시성 확인 → 저장소 연결 → Settings fields → 기존 Issue 추가 → 보기 5종 → Workflows. 실제 UI 설정은 권한 있는 브라우저 조작 또는 사용자의 직접 실행으로 수행한다. 이미 생성된 Project #1을 사용하고 새 프로젝트를 중복 생성하지 않는다.
## 공식 문서
https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/automating-projects-using-actions
https://docs.github.com/en/graphql/reference/projects
https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project
실제 Project URL, 필드, 보기, Issue 수, 자동 추가 및 권한을 확인할 때까지 Issue #6 종료하지 않음. 별도 승인 대상(조직 사용자 초대, 토큰 발급, 조직 보안정책, 공동 DB)은 변경하지 않음.

## 실제 값 재조회 검수
별도 인증수단이 승인되어 제공된 환경에서 `python scripts/bootstrap_org_project.py --check`를 실행하면 대상 프로젝트를 조회만 하며, 기존 업무의 상태를 바꾸지 않는다. 기본 필드, 사용자 정의 필드 종류/옵션, 보기 레이아웃/필터, 저장소 연결, Issue 17개 존재 여부와 상태·분야·우선순위 값을 실제 응답으로 검증한다. 새로 등록한 업무는 초기 값 일치도 확인한다. 기존 업무의 유효한 진행 상태는 보존한다. 누락·오류가 있으면 완료로 처리하지 않는다. 현재 인증 기반 실증은 미실시. 공식 규격: https://docs.github.com/en/graphql/reference/projects .
