-- [템플릿] 실제 통계표 ID와 지표 코드를 확인한 뒤 조건을 구체화하세요.
-- TEST_ONLY 합성 자료는 제외하며, 연도·차원별 관측값을 조회합니다.
SELECT year, dimension_key, metric_code, unit, value
FROM core.observation
WHERE table_id <> 'TEST_ONLY'
ORDER BY year, dimension_key, metric_code;

