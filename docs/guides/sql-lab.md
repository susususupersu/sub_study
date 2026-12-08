# PostgreSQL·DBeaver 실습
실제 중견기업 자료가 아닌 TEST_ONLY 합성 fixture를 사용한다.
1. 로컬 mid_enterprise_dev DB를 생성하고 .env에 로컬 DATABASE_URL을 설정.
2. 가상환경에서 python scripts/load_database.py 실행. 두 번 실행하고 중복 여부 비교.
3. DBeaver에서 database/queries/practice/01_sql_lab.sql 열고 각 SELECT 실행.
4. JOIN의 키 관계, GROUP BY의 집계 단위, CTE와 LAG, 0분모와 연도 누락 방지를 설명한다. 한 해뿐인 fixture의 성장률 NULL은 정상이다.
5. 각자 담당 분야의 검수된 실제 자료에서 필요한 SQL 파일을 작성하고 Python DataFrame과 결과를 대조한다.
공동 서버에서 실습 DDL 또는 임의 수정 금지. 암호/접속 URL은 공개하지 않는다.
