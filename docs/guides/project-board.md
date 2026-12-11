# GitHub Projects 운영 및 검수 상태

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
- 팀원 6명 실제 PC에서 Clone·설치·Notebook·PR 절차 교차 실행.
- Draft PR #44 동료 리뷰 및 CI 재확인. main 병합은 별도 승인 전까지 하지 않는다.
- 계정 초대·담당자 배정·권한 변경·Release·외부 공개는 별도 승인 대상.
