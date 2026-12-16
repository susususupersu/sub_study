# GitHub Project #1 초보자 사용 안내

[Project #1 열기](https://github.com/orgs/susususupersu/projects/1)

이 문서는 전체 업무 현황판을 읽고 갱신하는 방법입니다. Project 설정 자체를 변경하는 관리자 설명서는 아닙니다.

## 1. Project 화면 열기

1. GitHub Organization susususupersu에 접속합니다.
2. Projects 메뉴에서 중견기업 종합 분석 프로젝트를 엽니다.
3. 상단 View 탭 중 필요한 화면을 선택합니다.

## 2. 5개 View

| View | 무엇을 보여주나? | 언제 쓰나? |
|---|---|---|
| 전체 업무 | 모든 Issue와 관련 필드 | 업무 검색·담당자·일정 확인 |
| 진행 보드 | Status별 카드 | 현재 어디까지 진행됐는지 확인 |
| 4주 로드맵 | 업무 시작일·목표일 | 일정과 선행 업무 확인 |
| 검수·승인 | Review/Approval 대상 | 결과 검토·최종 결정 대기 |
| 장애 업무 | blocked Label 업무 | 진행을 막는 원인 확인 |

## 3. 카드 하나 관리하기

1. 내 Issue 제목을 검색합니다.
2. 카드를 눌러 Issue 본문과 연결 상태를 확인합니다.
3. Status를 실제 진행 단계로 맞춥니다.
4. 합의된 경우에만 Priority, Area, Start date, Due date를 입력합니다.
5. 장애가 있으면 Blocker에 원인을 적고 Issue에 blocked Label을 붙입니다.
6. 결과가 생기면 Evidence에 Commit·PR·파일 링크를 기록합니다.

## 4. Status 뜻

| Status | 의미 |
|---|---|
| Backlog | 아직 시작하지 않음 |
| Ready | 시작 조건이 준비됨 |
| In Progress | 실제 작업 중 |
| Review | 결과 검토 중 |
| Approval | 최종 결정 대기 |
| Done | 업무 완료 |

Status는 Project 안의 진행 표시입니다. Issue 자체의 Open/Closed와 동일하지 않습니다.

## 5. 필드 입력법

- Review owner: 결과를 확인할 사람. 합의 없이 다른 사람을 지정하지 않습니다.
- Priority: High / Normal / Low. Issue Label과 불일치하면 확인합니다.
- Area: common / structure / management / employment / innovation / market / finance / integration.
- Start date / Due date: 팀에서 합의한 날짜만 입력합니다.
- Effort: 예상 작업량. 단위 기준이 정해지지 않았다면 임의 수치를 입력하지 않습니다.
- Blocker: 작업을 막는 원인과 필요한 조치.
- Evidence: Commit, PR, 분석 결과, 문서 링크.

## 6. 자동화가 처리하는 것

2026-12-11 UI에서 확인한 활성 Project Workflow 4개는 Auto-add to project, Auto-add sub-issues to project, Auto-close issue, Item added to project입니다.

확인된 동작은 열린 Issue 자동 등록, 새 카드의 Backlog 설정, Issue 종료 시 Done 처리 등입니다. 개별 트리거·필터는 변경 전에 관리자에게 확인합니다.

## 7. 팀원이 변경하면 안 되는 것

- Project 자체 삭제 또는 복제
- 기존 View 삭제·이름 변경
- Status 옵션 삭제·이름 변경
- 사용자 정의 필드 삭제·이름 변경
- Project Workflow 비활성화·조건 변경
- 전체 카드의 Status·담당자·날짜 일괄 초기화

팀원은 담당 업무 카드의 값과 증거를 관리합니다. Project 구조 변경은 관리자 검토와 별도 승인을 거칩니다.

## 8. 자주 생기는 혼동

**Issue를 닫았는데 Project는 Done이 아닌 경우**

Project Workflow가 자동으로 바꾸는지 확인하고, 자동 변경되지 않았다면 완료 근거를 확인한 뒤 Status를 갱신합니다.

**Issue Label과 Project Area/Priority가 다른 경우**

두 값이 항상 자동 동기화된다고 가정하지 않습니다. Issue의 공식 영역과 팀 합의값을 확인한 뒤 관리자에게 정정을 요청합니다.

**4주 로드맵에 카드가 보이지 않는 경우**

Start date와 Due date가 입력되어 있는지, Roadmap의 Date fields 설정이 연결되어 있는지 확인합니다.

**카드가 없거나 내 업무를 찾지 못하는 경우**

Issue가 올바른 저장소에 등록되었는지, Project 자동 추가 대상인지, 검색 필터가 남아 있는지 확인합니다.
