# GitHub Projects — 현행 단순 운영 기준

> **현재 기준(2026-12-16):** 기간·날짜 중심의 4주 로드맵, 검수·승인 View, 장애 업무 View를 사용하지 않습니다. 팀원용 사용법은 단일 문서 [sub_study 팀 사용 가이드](../team-guide.html)를 기준으로 합니다.
>
> **목표 구성:** Status 3개(Backlog / In Progress / Done), View 3개(전체 업무 / 진척도 보드 / 단계별 로드맵), 사용자 정의 필드 8개(Member / Priority / Area / Work type / KOSIS table ID / Data path / Output link / Note), Milestone M0~M7 대분류. Due date는 사용하지 않습니다.
>
> **중요:** 아래 날짜가 붙은 Project UI 검수·변경 내역은 과거 이력 보존용입니다. 이번 작업에서는 Organization Project #1의 실제 View·Status·Field·Milestone을 수정하지 않았습니다. 새 구성은 저장소 문서와 설정 스크립트에 반영했으며, 실제 UI 적용은 별도 작업입니다.


[4주 로드맵 시각 자료](../visuals/four-week-roadmap.md) · [품질·승인 게이트](../visuals/quality-gates.md)

> **역사적 검수 기록:** 이 문서는 2026-12-14까지의 Project UI 확인·변경 이력을 보존합니다. 2026-12-16 현재 팀원이 따라야 할 Project 사용법은 [Project 보드 사용 안내](project-board-howto.md)와 [팀 사용 설명서](../team-manual.md)입니다. 현재 CI·tests는 제거 결정되었으며 과거 CI 성공·리뷰 필수 기록은 역사 자료입니다. Project #1의 마지막 확인 구성은 카드 19개·View 5개·전체 필드 21개·Workflow 7개(활성 4개)입니다.

Project #1: https://github.com/orgs/susususupersu/projects/1

## 실제 UI 확인 기록 (2026-12-09, 읽기 전용)
- View 탭 5개: 전체 업무, 진행 보드, 4주 로드맵, 검수·승인, 장애 업무.
- Status 6종: Backlog / Ready / In Progress / Review / Approval / Done.
- 사용자 정의 필드 8종: Review owner, Priority, Area, Start date, Due date, Effort, Blocker, Evidence. 기본 필드와 Linked PR/Sub-issues progress를 포함해 화면 컬럼 13개.
- 화면에 Issue #5~#21 및 #23, 총 18개 행 표시. 그 시점의 Status 분포 Backlog 8 / In Progress 7 / Done 3.
- Workflows 4 enabled 표시.
- QA Issue #23에서 신규 Issue 자동 추가, 초기 Backlog, 테스트 Issue Done→closed/completed, 기존 #5~#21 값 보존을 실증.

## 2026-12-11 GitHub Issue·Milestone 실제 반영
- 승인 범위: Issue #7, #8, #9, #11~#20 본문·제목 정비, 신규 Issue #45 생성, Milestone #3~#8 설명 정비 및 #6 제목 변경.
- #7: 6인 Python·VS Code·Git 개발환경.
- #8: 기존 PostgreSQL 실증 이력은 보존하고 현재 업무를 CSV/Python 공통 데이터 파일 환경·백업·복원 검수로 재정의. Issue는 open 상태 유지.
- #9: 기존 KOSIS 137개 통계표 후보 목록·메타데이터 및 6개 직무 분류.
- #11: CSV 규격·Python 처리·품질검수 인프라. 실제 자료 수집·파일 적재·분석은 담당 팀원이 수행.
- #12~#16: ① 경영기획/기업구조, ② 경영관리/경영, ③ 인사/고용·인재, ④ 전략기획/투자·혁신, ⑤ 마케팅/시장·성장.
- #13의 Area Label을 finance에서 management로 정정하고 `area: management` Label을 생성.
- #17: 6개 직무 결과 통합, #18: 통합 1+직무별 6 Dashboard, #19: 통합 보고서·6인 발표, #20: 6인 AI·자동화·포트폴리오 및 최종 검수.
- 신규 #45: ⑥ 재무·회계·총무/재무·회계 분석. `area: finance`, M4(#6), 담당자 미배정.
- M1(#3), M2(#4), M3(#5), M4(#6), M5(#7), M6(#8) 설명을 CSV/Python·6개 직무 기준으로 갱신. M4 제목은 `M4. 직무별 분석`.
- 각 기존 Issue의 과거 본문 원문을 접힌 보존 섹션에 남겼다. 댓글·기존 번호·상태·Milestone 연결은 보존했다. #10, #21, #23 등 미선택 Issue는 변경하지 않았다.
- SQL·PostgreSQL·관계형 DB는 현행 운영에서 전면 제외. 기존 기록은 역사적 증거로만 유지한다.

## Project #1 변경 여부
- 이번 승인 범위에 Organization Project #1의 View·Field·Workflow·카드 수정은 포함되지 않아 변경하지 않았다.
- 2026-12-09 확인한 5개 View·6개 Status·8개 사용자 정의 필드·4개 enabled Workflow는 당시 관측 기록이며, 최신 설정 재검수는 미완료다.
- Project option의 `management` 존재 여부, #13 카드의 Area 값, View별 필터·그룹·정렬, Workflow별 트리거·조건·실행 이력은 읽기 전용 재확인이 필요하다.

## 남은 검수
- 팀원 6명 실제 PC에서 Clone·Python 환경 설치·Python 스크립트 실행·PR 절차 교차 실행.
- 2026-12-14 당시 PR #44 병합·CI 검수 및 동료 승인 정책을 기록한 항목이다. 2026-12-16 이후 현행 정책은 PR 작성자 직접 Merge, 동료 Approve 필수 아님, CI·tests 제거다.
- 계정 초대·담당자 배정·권한 변경·Release·외부 공개는 별도 승인 대상.

## 2026-12-11 최신 Project #1 실사 — 읽기 전용
- 확인 방식: 실제 Organization Project UI를 읽기 전용으로 열어 View, Field, 카드, Workflow 설정을 확인. Project 자체의 값은 수정하지 않았다.
- View 5개: 전체 업무, 진행 보드, 4주 로드맵, 검수·승인, 장애 업무.
- Status 6종: Backlog / Ready / In Progress / Review / Approval / Done.
- 사용자 정의 필드 8종(Review owner, Priority, Area, Start date, Due date, Effort, Blocker, Evidence), 기본 필드 포함 화면 컬럼 13개.
- 현재 카드 19개: Issue #5~#21, #23, #45. 진행 보드 분포: Backlog 9 / Ready 0 / In Progress 7 / Review 0 / Approval 0 / Done 3.
- 활성 Workflow 4개: Auto-add to project, Auto-add sub-issues to project, Auto-close issue, Item added to project. `Sync with issue status`는 Off.
- Auto-add to project는 열린 Issue(`is:issue is:open`)를 자동 추가하도록 설정. Item added to project는 새 항목 Status를 Backlog로 설정. 따라서 신규 Issue #45는 이 자동화에 의해 Project에 추가된 것으로 확인되며, Project를 직접 편집해 추가한 것은 아니다. 이 규칙이 유지되는 한 이후 열린 Issue도 자동 추가된다.
- Project 카드 #13의 Area는 `finance`로 남아 있으나 현재 Issue #13 Label은 `area: management`다. Project 카드와 Issue Label이 불일치한다.
- 신규 #45 카드는 자동 추가되어 Backlog 상태이나 Priority/Area 값이 비어 있는 것으로 표시된다. 자동 추가 Workflow는 Status만 설정하고 Issue Label의 Priority/Area를 Project 필드에 매핑하지 않는다.
- 4주 로드맵은 일정 표시가 준비되지 않았다는 GitHub 안내(날짜 또는 iteration field 필요)를 표시한다. Start date/Due date 필드는 있으나 실제 카드 일정 또는 이 View의 날짜 설정은 확인되지 않았다.
- 검수·승인 View는 일치 항목 0개, 장애 업무 View(`label:blocked`)도 일치 항목 0개.
- Project #1, View, Field, Workflow, 카드, 권한은 변경하지 않았다. Area 옵션에 `management`가 실제 포함되어 있는지는 이번 UI 읽기 전용 확인만으로 확정하지 않았다.
- `.github/workflows/bootstrap-org-project.yml`은 workflow_dispatch 수동 실행이며 기본값은 dry-run. 실제 apply는 main에서 명시적으로 apply를 선택하고 별도 `SUB_STUDY_PROJECT_TOKEN`이 있어야 실행된다. 이번 작업에서는 workflow를 실행하지 않았고 Project #1에 대한 쓰기 작업도 하지 않았다.


## 2026-12-11 최신 Project #1 읽기 전용 재검수
확인 시점: 2026-12-11 13:17 UTC 전후. GitHub 브라우저 UI에서 Project #1을 열어 읽기 전용으로 확인했으며, Project 카드·필드·View·Workflow를 수정하지 않았다.

### 현재 구조
- 카드 19개: Issue #5~#21, #23, #45.
- View 5개: 전체 업무, 진행 보드, 4주 로드맵, 검수·승인, 장애 업무.
- 표시 필드 13개: Title, Assignees, Status, Linked pull requests, Sub-issues progress, Review owner, Blocker, Evidence, Start date, Due date, Effort, Priority, Area.
- Workflow 화면 표시: 4 enabled. Sync with issue status는 Off. Auto-add sub-issues는 On, Item closed는 On이며 이슈 종료 시 Status=Done 설정을 확인했다. 나머지 Workflow의 개별 조건은 이번 세션에서 모두 재검증하지 못했다.

### View 현황
- 진행 보드: Backlog 9, Ready 0, In Progress 7, Review 0, Approval 0, Done 3.
- 검수·승인 View 필터 status:Review,Approval 결과 0개.
- 장애 업무 View 필터 label:blocked 결과 0개.
- 4주 로드맵은 날짜 또는 Iteration 필드 값이 없어 "at least one date or iteration field" 안내가 표시된다. 테이블에는 Start date와 Due date 필드가 보이지만 현재 카드 일정은 채워져 있지 않다.

### 미해결 데이터 정합성
- Issue #13 — 직무 2 경영관리/경영 분석의 Project Area 값이 finance로 표시된다. 기대 영역은 management이나 자동 수정하지 않았다.
- Issue #45 — 직무 6 재무·회계/총무 분석 카드의 Priority와 Area 값이 비어 있다. 자동 입력하지 않았다.
- M1~M6은 모두 due date 없음, 각 milestone 0% / closed 0건. 기존 M7도 별도 Open milestone으로 존재하며 수정하지 않았다.
- 브라우저에는 Make a copy 모달의 로딩 오류 및 "You can't perform that action at this time" 알림이 보였으나, 복사·생성·수정 작업은 실행하지 않았다.

### 판단
Project의 기본 카드·View·필드·Workflow 골격은 존재한다. 다만 4주 로드맵 일정, Issue #13 Area, Issue #45 Priority/Area는 미완성이다. Project #1은 사용자 승인 전까지 읽기 전용으로 유지한다.

## 2026-12-13 C 승인 및 현행화
- Issue #6 제목/본문: 6인 GitHub 운영환경·Projects·Milestones·Labels 정비. Issue #10 제목/본문: 6개 직무별 KOSIS 원본 수집·메타데이터·CSV 실증. 과거 본문 원문은 접힌 섹션에 보존했고 원격 GET으로 본문·상태·Label·Milestone·담당자 불변(제목·본문만 변경)을 확인했다.
- Project #1 재조회는 read:project 권한 부재로 실패했다. 12월 11일의 #13/#45 및 로드맵 기록은 마지막 확인값이며 최신 상태로 단정하지 않는다.
- 별도 승인 제안: #13 Area=management, #45 Area=finance/Priority=Normal, 기존 상태·기여 보존. Start/Due의 날짜 필드 지정 및 필요한 카드만 팀 합의 일정 입력, QA #23은 실제 분석 성과에서 제외한다. 기존 카드·필드·자동화 삭제나 전역 상태 초기화는 금지.
- 2026-12-14 시작 예정의 유연 4주 참고 범위(미확정): 12/14~20 환경·분담, 12/21~27 원문·정의·후보, 12/28~1/3 직무 분석, 1/4~10 통합·발표·포트폴리오. 실제 날짜를 새로 확정하거나 Project/Milestone에 기입한 것이 아니다.

## 2026-12-13 최초 통합 완료 및 조회 복구 절차
- main 96df3f684cfc476630310e74037f5dd9cce99c6d, [PR #44](https://github.com/susususupersu/sub_study/pull/44) 병합 완료. Project 카드 Status와 실제 GitHub 검수 결과는 동일한 상태로 간주하지 않는다.
- 최소 읽기 권한 read:project (GitHub 공식 API 안내). 별도 승인 후 관리자 본인이 gh auth refresh --hostname github.com --scopes read:project로 인증을 갱신하고 브라우저에서 인증을 확인한다. 이후 GraphQL query로 Organization Project #1의 필드·옵션·카드만 조회한다. token 원문을 출력하거나 공유하지 않는다. 기존 로그인 세션을 재확인한다.
- 공식 안내: https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects ; https://cli.github.com/manual/gh_auth_refresh . 이 단계는 권한 조사이며 실제 인증 갱신, Project 수정 또는 일정 확정은 수행하지 않았다.

## 2026-12-14 P1~P4 실제 정비 결과 — 현행 기준
- 관리자 인증 read:project 및 project는 각각 사용자 승인과 본인 인증으로 갱신했다. 인증 권한 자체는 개별 변경 대상에 한정되지 않으므로 추가 변경은 별도 승인. 토큰 원문 기록 금지.
- Project #1 실제 조회: 카드 19, 전체 필드 21(사용자 정의 8), View 5, Workflow 7(활성 4). Status는 Backlog 9/In Progress 7/Done 3, Ready/Review/Approval 0. 실제 팀원 분석 실적이 아니다.
- P1 Area 기존 7개 옵션의 ID·이름·색·설명 및 카드 값 보존, management 추가(8개). #13 management, #45 finance/Normal.
- P2 검수·승인 View는 Review owner, Evidence, Priority, Due date 추가(9개 표시). 장애 업무 View는 Blocker, Evidence, Review owner, Priority, Due date 추가(10개 표시). 기존 필터·그룹·정렬 유지.
- P3 M4 Milestone #6 설명에서 Notebook만 제거. 번호·제목·기한·상태 및 연결 Issue 수 보존.
- P4 승인된 16개 열린 카드 일정: #6~8 2026-12-14~20, #9~11 12-21~27, #12~16 및 #45 12-28~2027-01-03, #17~20 2027-01-04~10. Start date/Due date 32개 값 전수 확인. 종료 카드 #5/#21/#23 불변. Milestone due date는 변경 범위 밖으로 유지.
- 변경 전후 카드/Issue 상태·담당자·기존 Workflow·Area 외 20개 필드·View의 다른 설정·main 96df3f6·Ruleset 29011117 일치 검증.
- 미완료: [4주 로드맵](https://github.com/orgs/susususupersu/projects/1/views/3) Date fields에서 Start date=Start date, Target date=Due date 연결 및 저장 후 실제 화면 확인. 공개 GraphQL의 조회된 View configuration에는 표시 필드만 지원되어 날짜 연결을 API로 변경하지 않았다. [공식 설정 안내](https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-roadmap-layout).
- 실제 팀원 PC·계정 배정·동료 리뷰·관측 자료 수집은 별도. 기존 자동화의 개별 조건 및 실행 이력 전수 확인은 미실시. 날짜별 위 역사 기록은 당시 상태이며 이 현행 기준보다 우선하지 않는다.

## 2026-12-14 로드맵 UI 최종 일정 검수 — 최신
- 사용자 Date fields 설정 완료 후 연결된 실제 로드맵에서 16개 열린 업무의 날짜 범위 표시 확인: #6~8 12/14~20, #9~11 12/21~27, #12~16/#45 12/28~1/3, #17~20 1/4~10. 날짜 연결 안내 및 날짜 필드 미설정 표시 없음. 기존 API의 날짜 32개와 일치.
- 단, 연결된 브라우저에는 계정/세션 갱신 경고 및 오류 알림이 남고 일정 막대의 접근성 상태 라벨은 일부 서버 값과 다름. 독립 CLI 재조회: Done 3, In Progress 7, Backlog 9로 기존 값과 일치. 상태를 임의 변경하지 않았으며 날짜 표시 검수 완료와 브라우저 상태 표시 검수 잔여를 구분한다.
- 기존 날짜 연결 미완료 기록은 과거 이력. 현재는 날짜 표시 확인 완료, 세션 정상화 및 상태 표시 재확인만 남음. 실제 팀원 검수, 일반 PR 승인/병합, 사용자 최종 승인 별도.
