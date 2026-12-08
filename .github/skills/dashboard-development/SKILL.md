---
name: dashboard-development
description: "Streamlit·Plotly 분석 전달"
---
# dashboard-development
## 적용 조건
Streamlit·Plotly 분석 전달가 필요한 Issue에만 적용한다. AGENTS.md 및 docs/specification/project.md와 data.md를 먼저 확인한다.
## 입력
검수된 mart/결과 테이블, 공통 화면, Issue. 없으면 필요한 정보와 미확인 부분을 분리한다.
## 수행 절차
1. 읽기 전용 조회 또는 검수 CSV 연결
2. 분야 페이지와 공통 필터 사용
3. 출처·단위·기간 표시
4. 빈/오류/결측 상태 처리
5. 페이지 실행과 필터 결과 및 수치 대조
## 산출물
페이지·공통 컴포넌트·실행 테스트. 근거 링크 및 실제 수행 여부를 함께 표시한다.
## 위험 및 중단 기준
합성 데이터 명시; 실제 DB 비밀정보 금지; 외부 배포 별도 승인.
## 최종 검수
- 요구사항과 변경 범위 일치
- 재현 가능한 증빙과 미검증 항목 구분
- 원본/인증정보/타인의 작업 보존
- 담당자 직접 이해·실행 및 동료 검수
