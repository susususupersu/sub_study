---
name: sql-database
description: "PostgreSQL 설계·쿼리·권한·복원"
---
# sql-database
## 적용 조건
PostgreSQL 설계·쿼리·권한·복원가 필요한 Issue에만 적용한다. AGENTS.md 및 docs/specification/project.md와 data.md를 먼저 확인한다.
## 입력
Schema, 승인된 DB 대상, 자료 정의, SQL 요구. 없으면 필요한 정보와 미확인 부분을 분리한다.
## 수행 절차
1. 로컬 개발 DB를 기본으로 사용
2. 키·제약조건·단위 확인
3. SELECT/JOIN/CTE/window의 집계 수준 확인
4. 적재는 트랜잭션과 중복 방지
5. 권한 최소화 및 별도 DB 백업 복원 검사
## 산출물
SQL 파일·실행 증빙·데이터 건수·검수. 근거 링크 및 실제 수행 여부를 함께 표시한다.
## 위험 및 중단 기준
공동 DB 쓰기/삭제/DDL은 별도 승인; 비밀정보 기록 금지.
## 최종 검수
- 요구사항과 변경 범위 일치
- 재현 가능한 증빙과 미검증 항목 구분
- 원본/인증정보/타인의 작업 보존
- 담당자 직접 이해·실행 및 동료 검수
