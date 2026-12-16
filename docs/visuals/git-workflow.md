# GitHub 협업 흐름 — 6인 고정 브랜치

## 실제 협업 흐름

\`\`\`mermaid
flowchart TD
  A["main · 보호 브랜치"] --> B["담당 Issue·완료 기준 확인"]
  B --> C["본인 work/member-XX 고정 브랜치"]
  C --> D["Fetch/Pull · 최신 main 반영"]
  D --> E["Python·CSV·문서 작업"]
  E --> F["직접 실행 · 결과 확인 · diff 확인"]
  F --> G["본인 고정 브랜치 Push"]
  G --> H["PR: base main"]
  H --> I["작성자 변경 내용 확인"]
  I --> J["작성자 직접 Merge"]
  J --> K["Issue·Project·Portfolio 갱신"]
\`\`\`

## 팀 정책

- 본인 고정 브랜치 work/member-01~work/member-06만 사용합니다.
- main 직접 Push는 금지하고 PR로 통합합니다.
- PR 작성자가 자기 PR을 직접 Merge할 수 있습니다.
- 동료 Approve는 필수 조건이 아닙니다. 동료 검토는 선택적으로 활용합니다.
- 2026-12-16 결정으로 CI와 tests/를 제거했습니다. PR의 자동 CI 결과가 없는 것이 정상입니다.
- Force Push, 공유 이력 재작성, 타인 브랜치 변경·삭제는 금지합니다.
- 고정 브랜치는 PR Merge 후에도 삭제하지 않습니다.

## PR 본문에 반드시 기록할 내용

1. 변경 목적과 연결 Issue
2. 수정한 파일과 주요 변경점
3. 실제 실행한 Python 파일 또는 Dashboard
4. 확인한 데이터 구조·결과·출력
5. 한계·미검증 사항·다음 작업
6. 원본 데이터·개인정보·비밀정보 보호 확인

## Merge 후 할 일

- PR이 main에 반영되었는지 확인합니다.
- Issue를 실제 완료 여부에 맞게 닫습니다.
- Project Status와 Evidence를 갱신합니다.
- 개인 포트폴리오에 Issue·Commit·PR과 결과물 링크를 기록합니다.
- 다음 작업 전에 최신 main을 본인 고정 브랜치에 반영합니다.

## 충돌이 생기면

현재 브랜치·HEAD·미커밋 파일을 먼저 확인합니다. git reset --hard, Force Push, Rebase로 공유 이력을 덮어쓰지 않습니다. 타인 브랜치는 수정하지 말고 관리자에게 오류 화면과 상태를 공유합니다.
