# PostgreSQL 운영
로컬 PostgreSQL 16 후보를 공식 설치 프로그램으로 설치. DBeaver에서 localhost 연결 후 개인 개발 DB(mid_enterprise_dev)를 생성. 운영체제별 설치/관리자 권한은 사용자 직접 수행.
.env.example을 .env로 복사하고 실제 로컬 DATABASE_URL 입력. 공유 비밀번호 금지. 공동 서버는 무료 관리형 후보(Neon, Supabase, Prisma Postgres) 비교·승인 후 개설.
database/schema/001_init.sql은 최초 개발 스키마(실제 표 조사 후 Migration으로 변경). DBeaver에서 개발 DB에 연결하여 SQL 실행. python scripts/load_database.py는 기본적으로 로컬 개발 DB의 합성 fixture만 적재하고 재실행 중복을 방지한다. 공동 DB는 별도 승인 및 최소 권한 계정으로 운영.
스키마 meta/staging/core/analysis/mart 분리. 개인 개발 로컬, 공동 검수본은 관리자/지정 적재 계정만 변경, 분석자 core 읽기, 담당 analysis 영역 쓰기, 대시보드는 mart 읽기만.
백업: pg_dump -Fc -f <안전한_로컬_파일> <DB명>, 별도 새 DB에 pg_restore로 검증. 실제 공동 DB에 --clean/삭제 금지. 암호는 입력 프롬프트/안전한 로컬 설정 사용. 백업 파일 공개 금지.
공식 문서: https://www.postgresql.org/docs/ 및 https://dbeaver.com/docs/dbeaver/

