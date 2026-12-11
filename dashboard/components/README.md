# Shared dashboard components

- `overview.py`: validates and summarizes the KOSIS catalogue and merge-review registry for the integrated home dashboard. It is read-only.
- `common.py`: shared rendering for the five independent domain pages, synthetic UI practice, and read-only local PostgreSQL preview.

Do not place synthetic fixture values in the integrated KPI area. Do not merge or aggregate different populations, units, grains, denominators, or classification versions without a reviewed merge-registry entry.
