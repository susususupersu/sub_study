-- [실습 전 준비] python scripts/load_database.py를 실행해 개인 PC의 mid_enterprise_dev에 fixture를 넣으세요.
-- 모든 결과는 합성 예시이며 실제 KOSIS 통계가 아닙니다.
-- 1. SELECT / WHERE
SELECT table_id, year, dimension_key, value
FROM core.observation WHERE table_id = 'TEST_ONLY';
-- 2. JOIN: 표 ID를 기준으로 관측값(core)과 표 메타정보(meta)를 연결합니다.
-- 한 통계표에 여러 연도/차원 관측값이 연결되는 1:N 구조입니다.
SELECT o.year, o.value, s.table_name
FROM core.observation o JOIN meta.source_table s USING (table_id)
WHERE o.table_id = 'TEST_ONLY';
-- 3. GROUP BY: 같은 연도·지표·단위·집계수준끼리 묶어 행 수를 계산합니다.
-- 단위나 grain이 다른 데이터를 한 그룹으로 합치지 않습니다.
SELECT year, metric_code, unit, grain, count(*) AS observations
FROM core.observation WHERE table_id = 'TEST_ONLY'
GROUP BY year, metric_code, unit, grain;
-- 4. CTE/윈도 함수: 이전 연도 값을 같은 차원 안에서 찾아 전년 대비율을 계산합니다.
-- 현재 fixture는 연도가 하나뿐이라 이전 값이 없어 성장률은 NULL입니다.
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
