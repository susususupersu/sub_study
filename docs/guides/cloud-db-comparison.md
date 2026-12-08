# 공동 PostgreSQL 무료 서비스 예비 비교 (2026-12-08)
공식 문서 확인 기준. 가입 및 실제 서버 개설 미실시. 용량과 접속 실증 후 별도 승인.
| 후보 | 무료 용량 | 주요 확인 사항 |
|---|---|---|
| Neon | 프로젝트당 1 GB | compute 한도, 절전, 개별 SQL 역할 및 접속 |
| Supabase | 프로젝트당 500 MB | 데이터 용량, 접속 방식/IPv4, 프로젝트 휴면 및 권한 |
| Prisma Postgres | 2 GB, 월 200,000 operations | 연결 한도(10 pooled, 10 direct 중 일부 예약), 역할 관리, 사용량 |
Neon 우선 실증 후보: 수집한 집계자료 용량이 1GB 이내이며 권한/연결/비용 조건 충족 시. 확정 아님. Prisma는 용량 대안, Supabase는 500MB 이내 대안. 무료 플랜의 팀 콘솔 계정 수와 SQL 사용자 수는 별개이므로 5인 개별 SQL 역할, TLS, DBeaver/Python, read-only dashboard, dump/restore 및 과금 차단을 실제 시험해야 한다. 원본 수집 후 예상 데이터+인덱스 크기 측정.
공식 출처:
- https://neon.com/blog/neon-free-plan-1-gb-per-project
- https://neon.com/pricing
- https://supabase.com/pricing
- https://www.prisma.io/postgres/free-postgresql-hosting
- https://www.prisma.io/docs/postgres
