-- [개요] 초기 PostgreSQL 구조입니다. 운영 DB용으로 승인된 최종 스키마가 아닙니다.
-- meta: 통계표 출처 메타데이터 / staging: 원시 적재 후보 / core: 표준 관측값
-- analysis: 분석 중간 계층 / mart: 조회 화면용 계층
CREATE SCHEMA IF NOT EXISTS meta;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS analysis;
CREATE SCHEMA IF NOT EXISTS mart;
CREATE TABLE IF NOT EXISTS meta.source_table (
  table_id text PRIMARY KEY, table_name text NOT NULL, source_url text NOT NULL
);
-- 한 행은 특정 표·연도·모집단·분류·집계수준·차원·지표·단위의 관측값입니다.
-- PRIMARY KEY가 모든 식별 차원을 묶어 같은 관측값이 중복 저장되는 것을 막습니다.
CREATE TABLE IF NOT EXISTS core.observation (
  table_id text REFERENCES meta.source_table(table_id),
  year integer NOT NULL, population_code text NOT NULL,
  classification_version text NOT NULL, grain text NOT NULL,
  dimension_key text NOT NULL, metric_code text NOT NULL, unit text NOT NULL,
  value numeric, missing_reason text,
  PRIMARY KEY (table_id, year, population_code, classification_version, grain, dimension_key, metric_code, unit),
  -- 숫자값이 없으면 왜 없는지 사유를 반드시 기록합니다.
  CHECK (value IS NOT NULL OR missing_reason IS NOT NULL)
);
-- 화면/분석은 core 테이블 대신 mart 뷰를 조회하도록 분리합니다.
CREATE OR REPLACE VIEW mart.observation AS SELECT * FROM core.observation;

