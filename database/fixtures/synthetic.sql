-- [주의] 아래 값은 DB/쿼리 연습용 합성 데이터입니다. 공식 중견기업 통계로 인용하지 마세요.
-- meta.source_table에 출처 식별자를 먼저 등록한 뒤 core.observation이 외래키로 참조합니다.
INSERT INTO meta.source_table VALUES ('TEST_ONLY','Synthetic fixture','https://example.invalid') ON CONFLICT DO NOTHING;
-- ON CONFLICT DO NOTHING은 fixture를 반복 실행해도 기존 테스트 행을 덮어쓰지 않게 합니다.
INSERT INTO core.observation (table_id,year,population_code,classification_version,grain,dimension_key,metric_code,unit,value)
VALUES ('TEST_ONLY',2024,'synthetic','test','industry','A','enterprise_count','count',10)
ON CONFLICT DO NOTHING;

