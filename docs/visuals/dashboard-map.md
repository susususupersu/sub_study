# Dashboard Map — 통합 1 + 직무별 6 화면

## 페이지 구조

```mermaid
flowchart TB
    H["통합 홈 · dashboard/app.py"]
    H --> O["전체 후보·배정·승인·병합 상태"]
    H --> I["KOSIS 수집 작업대·검색·원문 링크"]
    H --> P1["경영기획 · 1_structure.py"]
    H --> P2["경영관리 · 2_management.py"]
    H --> P3["인사 · 3_employment.py"]
    H --> P4["전략기획 · 4_innovation.py"]
    H --> P5["마케팅 · 5_market.py"]
    H --> P6["재무·회계·총무 · 6_finance.py"]
    O --> G["승인 게이트 · manifest·권리·해시"]
    G --> V["승인 데이터 조회"]
    G --> X["미승인 자료 차단"]
```

## 사용 순서

1. 환경 설치 및 테스트 통과
2. Dashboard 실행
3. 통합 홈에서 전체 후보·준비 상태 확인
4. 본인 직무 페이지에서 승인된 자료만 조회
5. 데이터가 없거나 승인되지 않은 경우 빈 상태와 대기 상태를 그대로 기록
6. 오류 시 조회를 중단하고 검수 로그를 확인

## 실제 데이터 상태 원칙

- 137개는 통계표 후보입니다.
- 승인 전 KPI·실제 관측값을 만들거나 예시 수치를 표시하지 않습니다.
- 페이지 수 7개는 UI 구성 수이지 실제 분석 완료 수가 아닙니다.

[Dashboard 운영 가이드](../guides/dashboard.md)
