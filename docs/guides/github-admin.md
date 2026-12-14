# GitHub 관리 및 조직 Project 운영 기준

[Project 일정 시각 자료](../visuals/four-week-roadmap.md) · [GitHub 협업 흐름](../visuals/git-workflow.md)

> **현행 기준(2026-12-14):** main `e46190ec`; PR #44와 PR #46 병합 완료. 최신 main CI [4/4 성공](https://github.com/susususupersu/sub_study/actions/runs/49131124315). 현재 원격 고정 브랜치는 `work/member-01`~`work/member-06`입니다. 아래 날짜별 기록은 당시 관측·변경 이력이며 현재 기준과 충돌하면 이 요약과 최신 Project/QA 기록을 우선합니다.

## 현재 운영 요약

- **main 보호:** PR 필수, 동료 승인 1명 이상, stale 승인 무효화, Windows/Ubuntu × Python 3.12/3.13 CI 4개 필수. 관리자 우회 예외 없음.
- **팀 브랜치:** `work/member-01`~`work/member-06` 고정 사용. Issue별 단기 브랜치 생성 금지, 병합 후 고정 브랜치 보존.
- **Organization Project #1:** 카드 19개, View 5개, 전체 필드 21개(사용자 정의 8개), Workflow 7개(활성 4개). Status는 Backlog 9 / In Progress 7 / Done 3.
- **Project 정비:** Area/Priority, 검수·장애 View 및 16개 열린 업무의 시작·마감일 32개 입력과 로드맵 16/16 일정 표시 확인 완료.
- **복구 refs:** recovery/member-02~04는 2026-12-14 exact bundle·ZIP 및 복원 검증 후 원격에서 삭제됨. 36 refs가 든 history.bundle과 복원 저장소는 관리자 PC의 별도 백업에 보존하며 공개 Git에 올리지 않음. [백업·복원 가이드](backup-restore.md) 참조.
- **남은 실제 운영 확인:** 팀원 6명의 실제 계정·담당자 배정, 6대 PC 검수, 사람의 동료 리뷰, 실제 원본 수집·분석.
- **브라우저 잔여:** 연결 세션 경고와 일부 상태 접근성 라벨 차이는 서버 Status와 구분해 재확인합니다.

## 저장소·권한
- 대상 저장소: `susususupersu/sub_study` (Public), 기본 브랜치 `main`.
- 팀은 6인 체제다. 실제 GitHub 계정과 참여 동의가 확인되기 전에는 초대·담당자·권한을 변경하지 않는다.
- PR 작성은 팀원 모두 가능하도록 운영하되, 실제 Merge/Admin 권한은 조직 설정을 읽기 전용으로 확인한 뒤 결정한다. Owner 권한을 임의로 부여하지 않는다.
- 2026-12-13 B 승인 이후 main 보호 Ruleset 29011117에 기존 삭제·non-fast-forward 방지와 PR 필수, 승인 리뷰 1명 이상, stale 승인 무효화, GitHub Actions CI 4개 및 최신 base 요구가 적용됐다. 우회 예외는 없다.
- Actions 외부 PR에 비밀정보를 전달하지 않는다. 조직 보안정책 변경은 별도 승인.

## Labels 및 Milestones
- Issue type: task/data/analysis/bug/review/research/docs/ai.
- Area 내부 코드: common/structure/management/employment/innovation/market/finance/integration.
- `area: management` Label을 2026-12-11 생성하고 Issue #13에 적용했다. 직무 02 경영관리의 올바른 분류다.
- M0~M7 Milestone 번호는 기존 번호를 유지한다. M1~M6 설명은 CSV/Python 중심 6인 체계로 갱신했으며 M4 제목은 `M4. 직무별 분석`으로 변경했다.
- SQL·PostgreSQL·관계형 DB 운영·학습·적재·접속·백업은 현행 프로젝트 범위에서 전면 제외한다. 파일 기반 CSV와 Python으로 운영한다.

## Organization Project #1
- [중견기업 종합 분석 프로젝트](https://github.com/orgs/susususupersu/projects/1)
- 2026-12-09 UI 읽기 전용 증거: 5개 View, 6개 Status, 8개 사용자 정의 필드, 표에 표시된 13개 컬럼, 18개 항목(#5~#21 및 #23), Workflows 4 enabled.
- QA Issue #23은 2026-12-09 자동 추가·Backlog·완료 동작을 확인한 뒤 closed/completed 처리된 검수 기록이다. 실제 분석 업무가 아니며 이력은 보존한다.
- 미검증: 각 View의 실제 필터/그룹/정렬, 4개 Workflow의 개별 규칙·실행 이력, 조직 구성원별 권한, Discussions 접근. 화면에 표시된 4 enabled는 개별 규칙 검증을 뜻하지 않는다.
- 기존 필드·옵션·상태·업무는 변경하지 않았다. Project option 및 #13 카드의 Area 값은 별도 읽기 전용 확인이 필요하다. 이번 승인 범위에 Project 수정은 포함되지 않았다.

## 2026-12-11 승인된 Issue·Milestone 정비 결과
- 기존 Issue #7, #8, #9, #11~#20을 6인 회사 직무 및 CSV/Python 운영 기준으로 갱신했다. #10 및 #21, #23 등 미선택 Issue는 변경하지 않았다.
- Issue #8은 과거 PostgreSQL 실증 이력을 보존하면서 현재 업무를 CSV/Python 공통 파일 환경·백업·복원 검수로 재정의했다. 닫거나 삭제하지 않았다.
- Issue #13은 `area: finance`에서 `area: management`로 정정했다.
- 신규 Issue #45 `직무 6 — 재무·회계·총무 / 재무·회계 분석`을 생성하고 `area: finance`, M4(#6)에 연결했다. 담당자는 미배정이다.
- M1(#3), M2(#4), M3(#5), M4(#6), M5(#7), M6(#8)의 설명을 CSV/Python 및 6개 직무 기준으로 갱신했다. M4 제목은 직무별 분석으로 변경했다.
- 기존 Issue 본문은 현행 기준을 위에 두고, 이전 본문 원문을 접힌 보존 섹션으로 유지했다. 댓글·상태·기존 Issue 번호·기존 Milestone 번호는 보존했다.
- SQL·PostgreSQL 관련 기존 기록은 과거 이력 섹션에만 남아 있으며 현행 작업 요구사항에서는 제외한다.

## 남은 작업
- Project #1의 승인된 Area/Priority·View·업무 일정 정비와 인증 복구를 완료했다. 로드맵 날짜 필드 연결 후 16개 업무의 일정 표시를 연결된 UI에서 확인했다. 추가 권한·Project 변경은 별도 승인 대상이다.
- 팀원 6명 실제 계정과 참여 동의가 확인된 후 계정·담당자 배정을 별도 승인으로 진행한다.
- 최초 PR #44는 사용자 예외 승인으로 병합 및 검수 완료. 실제 팀원 PC 교차 테스트·일반 동료 리뷰는 별도 검수 대상이며 이후 main 병합에는 복원된 보호 규칙을 적용한다.

## 2026-12-13 원격 보호·브랜치 정합성 (당시 읽기 전용 이력)
- Ruleset 29011117은 main의 삭제 및 non-fast-forward를 금지한다. 조회한 branch 요약의 required status checks는 off다. 상세 branch-protection API는 연결 권한 제한(403)으로 조회하지 못했다. 따라서 PR 필수·동료 리뷰·CI 필수·일반 직접 push 금지가 서버에서 강제된다고 주장하지 않는다.
- 당시 원격 work/member-03 ref(ba7211068c49206afeac24886fe3dda7cd8ffef5)는 work/member-03/<issue>-<topic> 생성과 충돌했다. recovery/member-03(c55a6667073eeddb1f3ef93ef6f31745984e1209)와 main은 공통 조상이 없었다. 이 비교는 당시 이력이며 현재 복구 refs는 2026-12-14 백업·복원 검증 후 원격에서 삭제되었다.
- 2026-12-13 A 승인: 6인 branch_prefix를 `tasks/member-01`~`tasks/member-06`으로 변경한다. 기존 `work/member-03` 및 recovery 참조는 변경하지 않는다.
- 2026-12-13 기준 GitHub 원격 브랜치·권한·Ruleset·Project는 수정하지 않았다. 단일 PC의 local bare origin 보호 훅은 실제 GitHub 권한 검수와 구분한다.

## 2026-12-13 A~G 승인 이후 실제 관리자 조회 (당시 이력)
- 로컬 인증 CLI의 GET 조회: 조직 Owner 6명, 저장소 Admin 6명. 기존 동등 권한은 유지하고 실제 계정/Owner 변경은 실행하지 않는다. 개인 계정명은 여기 공개하지 않는다.
- effective rules API 응답: deletion, non_fast_forward 두 규칙만 존재(Ruleset 29011117); classic branch protection 조회는 HTTP 404 Branch not protected. 따라서 PR·동료 승인·CI 기술적 강제는 미적용으로 확인했다.
- B 승인 범위는 강화 명세 및 확인이다. 추천 규칙: main 대상으로 PR 필수, 작성자 외 승인 1명 이상, 새로운 코드 변경 후 stale 승인 무효화, required status checks 네 조합(현재 실제 이름 validate (ubuntu-latest, 3.12), validate (ubuntu-latest, 3.13), validate (windows-latest, 3.12), validate (windows-latest, 3.13)), 최신 base 검수, deletion/non_fast_forward 유지. 실제 적용 전 정확한 상태검사 이름 및 GitHub App, 관리자 bypass/긴급 복구 절차를 확인한다. 모든 Owner가 ruleset을 변경할 수 있다는 운영상 한계도 별도 합의한다.
- Project read-only GraphQL 조회는 기존 인증의 read:project scope 부족으로 차단. 기존 UI 기록과 신규 Issue 본문 정비를 구분한다. 권한 갱신·토큰 발급을 자동 실행하지 않는다.
- 실제 main 기준 Actions 목록은 7개 active(이전 DB/Release 3개 포함). 통합 작업 브랜치의 4개 현행 workflow와 구분하며 main 병합 전 구형 수동 workflow를 실행하지 않는다.

## 2026-12-13 B 실제 적용 및 검수 (당시 이력)
- 사용자 B 승인 후 기존 Ruleset 29011117에 PR 및 required_status_checks를 추가했다. main 대상, active, bypass_actors=[], deletion/non_fast_forward 기존 규칙 유지.
- 승인 리뷰 1명 이상, dismiss_stale_reviews_on_push=true, strict_required_status_checks_policy=true. GitHub Actions App ID 15368의 validate (ubuntu-latest, 3.12), validate (ubuntu-latest, 3.13), validate (windows-latest, 3.12), validate (windows-latest, 3.13) 네 실제 check-run 이름을 사용한다. 세 병합 방식은 기존 허용 상태 유지. 서버 기본값 require_extra_approval_for_unattributed_changes=true는 사람 협업자가 없는 Copilot PR의 추가 승인에만 적용된다.
- PUT 이후 ruleset GET 및 effective main rules GET 모두 일치. main SHA 불변. 실제 직접 push/리뷰 시도 및 계정 변경은 수행하지 않았다. 기존 6인 Owner/Admin 유지. 적용 전후 JSON 및 payload는 별도 로컬 복구 기록에 보존.
- 공식 규격: https://docs.github.com/en/rest/repos/rules . 당시 PR #44는 Draft였으며 2026-12-13 main에 병합되었다. 아래 내용은 해당 시점의 역사 기록이다.

## 최초 운영 전환 완료 — 2026-12-13
- 사용자 예외 승인에 따라 PR #44만 동료 승인 1→0으로 일시 변경해 Merge commit 병합, 직후 1명으로 복원 검증. 실제 동료 승인 0건. 다른 보호 규칙 및 우회 예외 없음 유지. 이후 일반 PR에는 예외를 적용하지 않는다.
- main 96df3f684cfc476630310e74037f5dd9cce99c6d, CI 4/4 및 자동 snapshot 성공. 현행 workflow 파일은 validate, snapshot, bootstrap-org-project, bootstrap-tracking 네 개. 이전 실행 기록의 존재와 현행 파일을 구분한다.
- 구형 PR 9개 및 작업 브랜치 10개 정리, 통합 head 자동 삭제 포함 원격 11개·열린 PR 6개(정리 직후). 기존 팀원/recovery, 태그, 백업 보존.
- Project 인증: 읽기 전용에 필요한 최소 OAuth scope는 read:project. gh auth refresh --hostname github.com --scopes read:project는 인증 범위 변경이므로 사용자 별도 승인 후 수행한다. project 쓰기 scope는 이번 범위에서 요청하지 않는다. https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects 및 https://cli.github.com/manual/gh_auth_refresh 참조. 실제 인증 갱신 및 Project 수정 미실행.

## 2026-12-14 Project 후속 정비 완료 범위
- 사용자 P1~P4 및 project 쓰기 인증 별도 승인에 따라 Area 8개, #13 management, #45 finance/Normal, 검수·장애 View 표시 필드 및 16개 카드 날짜 32개 값을 정비했다. M4 설명의 Notebook 제거 완료.
- 원격 변경 전후 전수 대조에서 기존 19개 카드/Issue 상태, 담당자, 7개 Workflow, Area 외 20개 필드, View 필터·그룹·정렬 및 main 보호 규칙 불변.
- 로드맵 Date fields 연결 후 실제 UI 일정 표시 16/16 확인. 세션 경고 및 일부 상태 표시 차이는 남아 있어 서버 Status를 기준으로 대조한다. 상세 현행 상태와 공식 안내는 [Project 운영](project-board.md) 참조. 실제 팀원 PC/계정/담당자 합의 및 일반 PR 리뷰는 별도.
- 인증 scope 확대 자체와 개별 변경 승인을 구분한다. 현행 project 인증의 추가 사용 또는 권한 제거, 추가 main 병합, 기존 PR 종료·브랜치 삭제는 별도 승인 대상.

## 2026-12-14 고정 브랜치 운영 기준 — 최신
사용자 정정에 따라 work/member-01~06 고정 브랜치로 운영한다. 기존 tasks 이름공간 기록은 과거 이력이다. 현재 원격 work/member-03 HEAD는 `e46190ec`이며, 과거 독립 커밋 `2d591ef2` 및 관련 이력은 관리자 PC의 검증된 history.bundle에 보존한다. recovery/member-02~04 원격 refs는 2026-12-14 별도 승인 후 exact bundle·ZIP 백업 및 복원 검증을 마치고 삭제했다. 현재 원격 활성 브랜치가 아니며 관리자 PC의 로컬 백업에서만 복구할 수 있다. 최초 배포 정비의 일시적 리뷰 예외는 종료되었으며 일반 PR은 동료 승인 1명과 CI 4개를 요구한다. 실제 팀원 계정·PC·분석 자료 확인은 별도다.
