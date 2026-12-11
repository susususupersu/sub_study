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
- 원격 Label 조회(2026-12-11)에서는 `area: management`가 아직 없었다. clean-start PR 이후 Issue #13을 `management`로 정정할 때 Label 생성도 함께 반영한다. Project Area option은 별도 확인 후 수정한다.
- Milestones: M0 기획, M1 환경, M2 데이터 목록/검수, M3 Python 표준화, M4 6개 직무별 분석, M5 통합, M6 결과물, M7 최종 검수. 날짜는 팀 합의 후 입력.

## Organization Project #1

- [중견기업 종합 분석 프로젝트](https://github.com/orgs/susususupersu/projects/1)
- 2026-12-09 UI 읽기 전용 증거: 5개 View, 6개 Status, 8개 사용자 정의 필드, 표에 표시된 13개 컬럼, 18개 항목(#5~#21 및 #23), Workflows 4 enabled.
- QA Issue #23은 2026-12-09 자동 추가·Backlog·완료 동작을 확인한 뒤 closed/completed 처리된 검수 기록이다. 실제 분석 업무가 아니며 이력은 보존한다. Project 카드가 남아 있다면 카드만 제거하고 Issue 이력은 유지한다.
- 미검증: 각 View의 실제 필터/그룹/정렬, 4개 Workflow의 개별 규칙·실행 이력, 조직 구성원별 권한, Discussions 접근. 화면에 표시된 4 enabled는 개별 규칙 검증을 뜻하지 않는다.
- 기존 필드·옵션·상태·업무를 삭제하거나 덮어쓰지 않는다. Project 동기화는 별도 승인 후 읽기 전용 점검부터 한다.

## 원격 이슈 정합성

- 기존 Issue #12~#16은 6인 체제의 직무 01~05에 대응한다. #13은 현재 `area: finance`로 잘못 분류되어 있으며 `management`가 맞다. 직무 06 재무·회계·총무 전용 Issue는 새로 생성해야 한다.
- #7, #12~#20의 본문·제목을 6인·회사 직무 기준으로 정비한다. #8 PostgreSQL은 역사적 제외 항목으로 보존하고, #10 실제 수집은 팀원 수행, #11은 Python/CSV 처리 인프라로 수정한다.
- finance 전용 Issue는 신규 후보로 별도 제안하며, 번호·담당자는 원격 승인 후 정한다.
- Issue/Label 변경은 clean-start PR과 별도로 정합성 계획을 적용한다. Project option·Workflow 및 구성원 권한은 읽기 전용 재검수 후 별도 작업으로 관리한다.
