# GitHub 관리 UI 설정 체크리스트
초기 구축 도구는 일부 조직/저장소 설정 쓰기 기능이 없을 수 있음. 실제 상태는 설정 화면에서 확인 후 docs/qa.md에 기록.
- Organization People: 참여 동의 및 4명 ID 확인 후 초대, Teams: data-analysis-team, Repository Write, 관리자만 Admin.
- Repository Settings > General: Issues/Projects/Discussions 활성, Wiki 초기 비활성, squash merge 및 head branch 자동삭제 권장.
- Rulesets: main force push 및 삭제 방지 권장. Q34에 따라 PR/리뷰/CI는 운영 규칙, 강제 승인/상태검사는 초기 미사용. 전역 정책 변경은 별도 승인.
- Actions: 읽기 권한 우선. 외부 PR에 비밀정보 전달 금지.
- Labels: type: task/data/analysis/bug/review/research/docs/ai; area: common/structure/finance/employment/innovation/market/integration; priority: high/normal/low; blocked.
- Milestones: M0 기획, M1 환경, M2 데이터 수집, M3 데이터 표준화, M4 분야별 분석, M5 통합, M6 결과물, M7 최종 검수. 날짜는 시작일 합의 후 입력.
- Organization Projects: 중견기업 종합 분석 프로젝트. Status Backlog/Ready/In Progress/Review/Approval/Done. 필드 Assignee, Review owner(텍스트), Priority, Area, Milestone(기본), Start/Due date, Effort, Blocker, Evidence. 표/보드/로드맵/검수/장애 보기. 저장소 Issue 자동 추가, 완료 상태 자동화 검토.
- Discussions 카테고리: 공지, Q&A, 데이터/통계, 아이디어, AI/자동화, 학습 기록.
- Releases: v0.1.0 환경, v0.2.0 데이터, v0.3.0 분야, v0.4.0 통합, v1.0.0 검수. 실제 검수 전 Release 완료 표시 금지.
기존 라벨 STAR/TIL/회고 등은 보존. 공식 가이드 https://docs.github.com/en/issues/planning-and-tracking-with-projects


[Organization Projects 전용 초기화 및 검수 가이드](organization-project.md): Project #1 생성 확인; 권한 및 나머지 설정 검수 전까지 전체 미완료. GraphQL 인증 없이 초기화 프로그램의 계획과 단위 테스트만 검수 가능.
