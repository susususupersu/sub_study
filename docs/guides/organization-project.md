# Organization Projects 초기 구축 — 실행 대기
대상: susususupersu/sub_study, 조직 소유 "중견기업 종합 분석 프로젝트". 기존 저장소 Admin 권한 및 Issues #5~21(열림 16, 종료 1), 8개 Milestone과 라벨 확인. 조직 Project 실제 생성 여부는 현재 연결 도구로 조회 불가.
## 준비된 실행 방식
기본은 무변경 dry-run: python scripts/bootstrap_org_project.py
Actions의 Configure organization project (manual) 워크플로는 수동 실행만. apply=false는 인증 없이 구성 계획 출력. apply=true는 별도 승인된 SUB_STUDY_PROJECT_TOKEN 없으면 중단한다. 비밀번호/토큰을 채팅·코드·로그에 입력하지 않는다. 조직 Projects 쓰기와 해당 저장소 읽기/Issues 조회에 필요한 최소 권한의 인증을 조직 관리자가 별도로 승인한다. 장기 조직 자동화는 GitHub App 권장. 기존 일반 Actions 토큰을 조직 권한으로 승격하거나 조직 정책을 바꾸지 않는다.
기존 프로젝트가 같은 이름으로 있으면 생성 중단. 사용자가 실제 번호를 확인해 resume_number로 재개한다. 기존 필드/값과 항목 삭제·덮어쓰기 금지. 재개 과정에서 이미 연결된 업무의 상태/우선순위는 자동 재설정하지 않으므로 누락 값은 UI에서 검수. 오류 발생 시 성공한 변경은 남을 수 있고 다시 생성하지 않는다.
## 설정 목표
Status: Backlog/Ready/In Progress/Review/Approval/Done. 기본 Assignees 및 Milestone 사용. 추가 Reviewer, Priority, Area, Start date, Due date, Effort(시간), Blocker, Evidence. 기존 17개 실제 업무 연결. 담당자/일자/시간은 미확정이므로 입력하지 않음. 종료 Issue #21은 Done. 다른 초기 상태는 후보(실제 팀이 검토).
보기: 전체 업무(table), 진행 보드(board), 4주 로드맵(roadmap), 검수·승인(table, Review/Approval), 장애 업무(table, blocked 라벨). 기존 기본 보기는 삭제하지 않음. UI에서 Board 그룹 Status, Roadmap 시작/마감일, 표시 필드 및 업무 필터 확인. Projects Settings > Workflows > Auto-add to project에서 repo:susususupersu/sub_study is:issue 조건을 설정하고 신규 테스트 Issue가 추가되는지 검수. 자동 종료 처리도 팀의 승인 절차와 충돌하지 않도록 검수한다.
## 수동 설정 경로 (토큰 발급 없이)
https://github.com/orgs/susususupersu/projects → New project → Table. 제목/가시성 확인 → 저장소 연결 → Settings fields → 기존 Issue 추가 → 보기 5종 → Workflows. 현재 Chat에서 브라우저는 읽기만 가능하며 실제 UI 설정은 권한 있는 브라우저 조작 또는 사용자의 직접 실행 필요.
## 공식 문서
https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/automating-projects-using-actions
https://docs.github.com/en/graphql/reference/projects
https://docs.github.com/en/issues/planning-and-tracking-with-projects/creating-projects/creating-a-project
실제 Project URL, 필드, 보기, Issue 수, 자동 추가 및 권한을 확인할 때까지 Issue #6 종료하지 않음. 별도 승인 대상(조직 사용자 초대, 토큰 발급, 조직 보안정책, 공동 DB)은 변경하지 않음.

## 실제 값 재조회 검수
별도 인증수단이 승인되어 제공된 환경에서 `python scripts/bootstrap_org_project.py --check`를 실행하면 대상 프로젝트를 조회만 하며, 기존 업무의 상태를 바꾸지 않는다. 기본 필드, 사용자 정의 필드 종류/옵션, 보기 레이아웃/필터, 저장소 연결, Issue 17개 존재 여부와 상태·분야·우선순위 값을 실제 응답으로 검증한다. 새로 등록한 업무는 초기 값 일치도 확인한다. 기존 업무의 유효한 진행 상태는 보존한다. 누락·오류가 있으면 완료로 처리하지 않는다. 현재 인증 기반 실증은 미실시. 공식 규격: https://docs.github.com/en/graphql/reference/projects .


## 2026-12-09 실제 UI 읽기 전용 확인
브라우저에 열린 조직 Project #1의 `전체 업무` 화면을 읽기 전용으로 확인했다. 이번 확인은 UI에 표시된 항목을 기록한 것이며, GraphQL/API 설정값을 조회하거나 변경한 것은 아니다.

**확인된 화면 구성**
- Project: [중견기업 종합 분석 프로젝트](https://github.com/orgs/susususupersu/projects/1/views/1)
- View 이름 5개: `전체 업무`, `진행 보드`, `4주 로드맵`, `검수·승인`, `장애 업무`
- 현재 전체 업무 표에 Issue 18개 표시: #5~#21 및 #23. 기존 17개에서 #23이 추가되어 있음.
- 현재 표에 표시된 상태: Backlog 8, In Progress 7, Done 3. 이 수치는 현재 화면의 18개 항목 표시 기준이며, 다른 View의 필터 결과나 미연결 Issue 전체 수를 뜻하지 않는다.
- 표시된 기본/사용자 정의 필드: Title, Assignees, Status, Linked pull requests, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area.
- 화면 상단에 `Workflows (4 enabled)` 표시.

**추가 실증 근거 — QA Issue #23**
- [QA Issue #23](https://github.com/susususupersu/sub_study/issues/23)에서 신규 Issue가 수동 추가 없이 Project #1에 들어오는 동작 확인.
- 신규 Issue의 초기 Status가 Backlog로 설정되는 동작 확인.
- 테스트 Issue의 Status를 Done으로 바꾼 뒤 GitHub API에서 `state=closed`, `state_reason=completed` 확인.
- 기존 실제 업무 #5~#21의 Status, Priority, Area가 유지됨을 확인.
- 위 결과는 동작 실증이며 Workflow 4개의 개별 이름·트리거·필터·실행 이력 전체를 직접 조회한 것은 아니다.

**아직 확인되지 않은 항목**
- 4개 Workflow의 이름·트리거·필터·실행 이력 및 저장소 Issue 자동 추가의 정확한 query 조건
- 각 View의 실제 레이아웃/필터/그룹 설정 (이름만 확인)
- 조직 5인 권한의 현재 구성과 팀별 Write/Admin 분리
- Discussions 카테고리 구성 및 팀원 실제 접근

따라서 신규 Issue 자동 추가·Backlog 초기 상태·Done 시 자동 종료 동작은 QA #23 근거로 확인 처리한다. Workflow 내부 규칙, 권한·Discussion·각 View 설정 검수는 미완료로 유지한다. 이번 UI 읽기 확인 중 프로젝트 데이터나 권한은 변경하지 않았다.


## 2026-12-09 추가 UI 재확인 — 현재 화면 상태와 검수 제한
브라우저에서 Project #1의 `전체 업무` 화면을 다시 읽기 전용으로 확인했다.

- 현재 표에 Issue #5~#21 및 #23, 총 18개 항목이 표시된다.
- 현재 표시 Status는 Backlog 8 / In Progress 7 / Done 3.
- #5~#21 및 #23 항목이 화면에 나타나는 것을 확인했으며, #22는 현재 화면에 표시되지 않는다. 이것만으로 #22의 삭제·종료 여부를 추론하지 않는다.
- 5개 View 탭 이름과 13개 필드 헤더는 이전 기록과 동일하게 보인다.
- 화면에는 `Make a copy` / `Copy as template` 대화상자가 열려 있고, Owner 선택 로딩 실패 및 `You can’t perform that action at this time` 오류 문구가 노출된다. 또한 다른 탭에서 로그인 상태가 변경되었다는 세션 알림이 보인다.

**판단 및 조치:** 대화상자·프로젝트 설정·행 데이터는 조작하지 않았다. 현재 UI 세션은 정상 조작/설정 검수 상태라고 보기 어렵다. 페이지 새로고침 또는 재인증 후 다시 확인해야 하므로, 각 View 필터·그룹·정렬 및 Project Workflow 개별 규칙은 미검증으로 유지한다. 화면에서 보이는 4 enabled는 활성 개수 표시일 뿐 규칙별 실행 성공 증거가 아니다.


## 2026-12-09 08:35 KST 추가 읽기 전용 재확인
브라우저에서 Project #1 전체 업무 화면을 다시 읽기 전용으로 확인했다.

- 페이지 제목은 `전체 업무 · 중견기업 종합 분석 프로젝트`로 표시된다. 상단 breadcrumb에는 `@yunsuseol's untitled project` 문구도 함께 노출되어 프로젝트 소유/표시명 메타데이터가 일관적인지 추가 확인이 필요하다. 이 문구만으로 소유자나 프로젝트 이름이 변경되었다고 단정하지 않는다.
- View 탭 5개: 전체 업무, 진행 보드, 4주 로드맵, 검수·승인, 장애 업무.
- 전체 업무 표에는 #5~#21 및 #23, 총 18개 행이 표시된다. #5 Done, #6~#11 In Progress, #12~#17 Backlog, #18 In Progress, #19~#20 Backlog, #21 Done, #23 Done으로 읽힌다.
- 컬럼 헤더 13개: Title, Assignees, Status, Linked pull requests, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area.
- Workflows 링크는 4개, 텍스트는 `Workflows (4 enabled)`로 표시된다.
- Make a copy 및 Copy as template 모달이 동시에 열린 상태이며, 두 모달 모두 Owner 로딩 실패와 reload 안내가 표시된다. 로그인 상태가 다른 탭에서 바뀌었다는 경고도 남아 있다.
- 화면 하단의 새 항목 입력부와 `You can’t perform that action at this time` 오류도 표시된다.

**판단:** 실제 표의 업무 행·상태·컬럼·View 탭을 읽을 수 있으므로 이전의 “UI 전체 접근 불가” 표현은 과도했다. 정확히는 읽기 전용 표면 정보는 확인 가능하지만, 모달의 Owner 로딩과 세션/액션 오류 때문에 상세 설정 열람 및 변경 동작은 검증하지 못한 상태다. 이번 재확인에서도 프로젝트, 이슈, 뷰, 권한, 워크플로를 변경하지 않았다.
