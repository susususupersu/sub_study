-- Template only. Replace with verified table/metric identifiers.
SELECT year, dimension_key, metric_code, unit, value
FROM core.observation
WHERE table_id <> 'TEST_ONLY'
ORDER BY year, dimension_key, metric_code;

