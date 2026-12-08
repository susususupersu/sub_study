# 실제 AI 지원 사례 — KOSIS 1차 조사 교차검토
2026-12-08 / Issue #9. 실제 읽은 프로젝트 지침: AGENTS.md, docs/specification/project.md, docs/specification/data.md, .github/skills/source-research/SKILL.md, .github/skills/project-qa/SKILL.md. 이 채팅의 AI가 명시적으로 파일을 읽고 적용했다. 별도 AI 제품 자동 호출 또는 독립 모델 교차검수는 아님.
- 공식 KOSIS 화면의 2015년 이후 계층, 11개 분류 중 열린 6개에서 81개 표의 이름·기간을 기록했다. 5개 접힌 분류는 미확인. 11개 시계열 단절 표 표시 확인.
- 실제 공식 ID와 모집단, 단위, 개별 원문 링크 및 이용조건은 미확인. WEB 번호는 공식 ID가 아님. 전수 목록이라고 보고하지 않으며 실제 통계값 생성/재배포하지 않는다.
- 공식 UI 계층과 기존 API 후보 탐색 계층의 차이를 확인해 기본 경로를 수정했다. 실제 API 인증 실증은 별도.
- 증빙: https://github.com/susususupersu/sub_study/blob/main/data/metadata/kosis_web_inventory_partial.csv ; https://github.com/susususupersu/sub_study/actions/runs/48029730539
- 사람/동료 확인: 대기. 자동 호출 및 시간 절감 실측: 미실시. 이 사례는 AI 지원 기록이며 팀원의 개인 실적으로 간주하지 않는다.
