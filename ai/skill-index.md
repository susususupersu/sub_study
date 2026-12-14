# 프로젝트 스킬 선택표

[시각적 업무 흐름](../docs/visuals/quality-gates.md) · [AI 운영 규칙](../docs/guides/ai.md) · [품질 검수표](review_checklists/ai-quality-cycle.md)

기획 → 출처 조사 → 데이터 엔지니어링 → EDA/통계 → 시각화/Dashboard → 문서·포트폴리오 → 독립 검수 순서로 필요한 스킬만 선택합니다. 모든 스킬을 매 작업에 일괄 적용하지 않습니다.

| 스킬 | 적용 상황 | 주요 산출물 |
|---|---|---|
| [project-planning](../.github/skills/01_project_management/project-planning/SKILL.md) | 분석 기획·범위·업무 분담 및 완료 기준 설계 | 분석 질문·근거·범위·Issue 초안 |
| [source-research](../.github/skills/02_data_engineering/source-research/SKILL.md) | KOSIS 원문·메타데이터 검증 | catalog/dictionary 후보와 출처 증빙 |
| [data-engineering](../.github/skills/02_data_engineering/data-engineering/SKILL.md) | 데이터 수집·정제·표준화·병합 | 재현 가능한 변환 코드, 품질 검사, 병합 증빙 |
| [python-development](../.github/skills/02_data_engineering/python-development/SKILL.md) | Python 개발 및 오류 해결 | 변경 코드·테스트·실행 결과·복구법 |
| [eda-analysis](../.github/skills/03_data_analysis/eda-analysis/SKILL.md) | 데이터 탐색 및 분석질문 검증 | EDA Python 스크립트·표·그래프·관찰 및 한계 |
| [statistical-analysis](../.github/skills/03_data_analysis/statistical-analysis/SKILL.md) | 검정·상관·회귀의 적합성 평가 | 방법 선택 근거·코드·결과·한계 |
| [data-visualization](../.github/skills/03_data_analysis/data-visualization/SKILL.md) | 그래프 및 시각화 검수 | 재현 코드·그래프·수치 대조 |
| [dashboard-development](../.github/skills/04_delivery/dashboard-development/SKILL.md) | Streamlit·Plotly 분석 전달 | 페이지·공통 컴포넌트·실행 테스트 |
| [git-collaboration](../.github/skills/01_project_management/git-collaboration/SKILL.md) | Git 협업·리뷰·충돌 복구 | Issue/PR 링크·충돌 해결 기록 |
| [automation-engineering](../.github/skills/01_project_management/automation-engineering/SKILL.md) | 반복 업무 자동화·성과 측정 | 스크립트·사용법·테스트·실측 결과 |
| [business-analysis](../.github/skills/03_data_analysis/business-analysis/SKILL.md) | 경영 시사점과 의사결정 연결 | 근거 기반 시사점·한계·후속 질문 |
| [documentation](../.github/skills/04_delivery/documentation/SKILL.md) | 보고서·발표 및 재현 안내 | 보고서/발표 초안·검수 체크리스트 |
| [learning-coach](../.github/skills/05_learning/learning-coach/SKILL.md) | 팀원의 코드 이해 및 역량 실습 | 연습·설명·검증 과제 |
| [career-portfolio](../.github/skills/04_delivery/career-portfolio/SKILL.md) | 개인별 기여 및 취업 포트폴리오 | 개인 기여 문서·면접 설명 초안 |
| [project-qa](../.github/skills/01_project_management/project-qa/SKILL.md) | 독립 검수·실행·오류 재현 | 검수 대장·재현 로그·통과/실패 근거 |

자동 호출 여부는 AI 제품·버전별로 다름. 파일 등록만으로 자동 호출 성공을 주장하지 않는다.

6인 공동작업: 각자 실제 호출한 스킬, 입력, 결과, 오류, 동료 검수 및 PR을 본인 portfolio/member_XX에 기록한다. 전원 개인 분석 질문과 재사용 모듈 기여가 필요하다. 분야는 6개.
