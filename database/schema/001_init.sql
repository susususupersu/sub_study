-- Provisional schema; no production credentials.
CREATE SCHEMA IF NOT EXISTS meta;
CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS core;
CREATE SCHEMA IF NOT EXISTS analysis;
CREATE SCHEMA IF NOT EXISTS mart;
CREATE TABLE IF NOT EXISTS meta.source_table (
  table_id text PRIMARY KEY, table_name text NOT NULL, source_url text NOT NULL
);
CREATE TABLE IF NOT EXISTS core.observation (
  table_id text REFERENCES meta.source_table(table_id),
  year integer NOT NULL, population_code text NOT NULL,
  classification_version text NOT NULL, grain text NOT NULL,
  dimension_key text NOT NULL, metric_code text NOT NULL, unit text NOT NULL,
  value numeric, missing_reason text,
  PRIMARY KEY (table_id, year, population_code, classification_version, grain, dimension_key, metric_code, unit),
  CHECK (value IS NOT NULL OR missing_reason IS NOT NULL)
);
CREATE OR REPLACE VIEW mart.observation AS SELECT * FROM core.observation;

