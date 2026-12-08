-- Synthetic only. Do not use as official statistics.
INSERT INTO meta.source_table VALUES ('TEST_ONLY','Synthetic fixture','https://example.invalid') ON CONFLICT DO NOTHING;
INSERT INTO core.observation (table_id,year,population_code,classification_version,grain,dimension_key,metric_code,unit,value)
VALUES ('TEST_ONLY',2024,'synthetic','test','industry','A','enterprise_count','count',10)
ON CONFLICT DO NOTHING;

