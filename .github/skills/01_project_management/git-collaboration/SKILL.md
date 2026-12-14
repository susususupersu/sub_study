---
name: git-collaboration
description: "Git 협업·리뷰·충돌 복구"
---
# git-collaboration
## 적용 조건
Git 협업·리뷰·충돌 복구가 필요한 Issue에만 적용한다. AGENTS.md 및 docs/specification/project.md와 data.md를 먼저 확인한다.
## 입력
Issue, 현재 branch/status, 관련 파일. 없으면 필요한 정보와 미확인 부분을 분리한다.
## 수행 절차
1. 최신 main을 Fetch/Pull하고 본인 work/member-01~06 고정 브랜치를 사용한다. Issue별 신규 브랜치나 하위 브랜치를 만들지 않는다.
2. 변경 범위 최소화
3. 커밋 전 diff·비밀정보·CSV 산출물·출처 증거를 확인하고, 과거 notebooks/는 신규 작업에 포함하거나 실행하지 않는다.
4. PR에 검수 증빙
5. 동료 리뷰 1명 이상과 CI 4개 통과 후 승인 권한자가 병합한다. 고정 브랜치는 삭제하지 않는다.
6. 충돌은 양쪽 의미 확인 후 재실행
## 산출물
Issue/PR 링크·충돌 해결 기록. 근거 링크 및 실제 수행 여부를 함께 표시한다.
## 위험 및 중단 기준
force push/reset --hard/임의 데이터 삭제 금지; 직접 main 수정 금지.
## 최종 검수
- 요구사항과 변경 범위 일치
- 재현 가능한 증빙과 미검증 항목 구분
- 원본/인증정보/타인의 작업 보존
- 담당자 직접 이해·실행 및 동료 검수
