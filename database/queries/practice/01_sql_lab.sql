-- Synthetic only; run after python scripts/load_database.py on local mid_enterprise_dev.
-- 1. SELECT / WHERE
SELECT table_id, year, dimension_key, value
FROM core.observation WHERE table_id = 'TEST_ONLY';
-- 2. JOIN: verified source key, many observations to one source.
SELECT o.year, o.value, s.table_name
FROM core.observation o JOIN meta.source_table s USING (table_id)
WHERE o.table_id = 'TEST_ONLY';
-- 3. GROUP BY: preserve measurement unit and grain.
SELECT year, metric_code, unit, grain, count(*) AS observations
FROM core.observation WHERE table_id = 'TEST_ONLY'
GROUP BY year, metric_code, unit, grain;
-- 4. CTE and window: template; one-year fixture yields NULL growth.
WITH series AS (
  SELECT year, dimension_key, value
  FROM core.observation WHERE table_id = 'TEST_ONLY' AND metric_code = 'enterprise_count'
), previous AS (
  SELECT *, lag(year) OVER (PARTITION BY dimension_key ORDER BY year) AS prev_year,
         lag(value) OVER (PARTITION BY dimension_key ORDER BY year) AS prev_value
  FROM series
)
SELECT *, CASE WHEN year - prev_year = 1 THEN (value - prev_value) * 100 / NULLIF(prev_value, 0) END AS growth_pct
FROM previous;
