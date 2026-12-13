# GitHub 관리 및 조직 Project 운영 기준

## 저장소·권한
- 대상 저장소: `susususupersu/sub_study` (Public), 기본 브랜치 `main`.
- 팀은 6인 체제다. 실제 GitHub 계정과 참여 동의가 확인되기 전에는 초대·담당자·권한을 변경하지 않는다.
- PR 작성은 팀원 모두 가능하도록 운영하되, 실제 Merge/Admin 권한은 조직 설정을 읽기 전용으로 확인한 뒤 결정한다. Owner 권한을 임의로 부여하지 않는다.
- main 삭제 및 non-fast-forward 방지 Ruleset이 원격 조회에서 활성으로 확인됐다. PR/동료 리뷰/CI는 운영 규칙으로 유지한다.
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
- Organization Project #1의 View·Field·Workflow 및 카드 Area 옵션을 읽기 전용으로 재확인한다. Project 권한이 확보되기 전까지 수정하지 않는다.
- 팀원 6명 실제 계정과 참여 동의가 확인된 후 계정·담당자 배정을 별도 승인으로 진행한다.
- Draft PR #44 동료 리뷰, 실제 팀원 PC 교차 테스트, main 병합은 별도 검수·승인 대상이다.

## 2026-12-13 원격 보호·브랜치 정합성 (읽기 전용)
- Ruleset 29011117은 main의 삭제 및 non-fast-forward를 금지한다. 조회한 branch 요약의 required status checks는 off다. 상세 branch-protection API는 연결 권한 제한(403)으로 조회하지 못했다. 따라서 PR 필수·동료 리뷰·CI 필수·일반 직접 push 금지가 서버에서 강제된다고 주장하지 않는다.
- work/member-03 브랜치(ba7211068c49206afeac24886fe3dda7cd8ffef5)는 work/member-03/<issue>-<topic> 생성과 충돌한다. recovery/member-03(c55a6667073eeddb1f3ef93ef6f31745984e1209) 및 main과 공통 조상이 없다는 GitHub 비교 결과를 확인했다. 해당 팀원 작업은 독립 이력으로 보존해야 한다.
- 해결 후보: 기존 브랜치의 원본 이력과 참조를 검증한 뒤 별도 보존 이름으로 이동하거나, 6인 branch_prefix를 새 공통 이름 공간으로 변경. 둘 다 사용자 승인 전 보류한다.
- 2026-12-13 기준 GitHub 원격 브랜치·권한·Ruleset·Project는 수정하지 않았다. 단일 PC의 local bare origin 보호 훅은 실제 GitHub 권한 검수와 구분한다.
