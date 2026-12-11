# Streamlit dashboard architecture

## Application structure

- `app.py`: one integrated home dashboard for catalogue readiness, five workstreams, merge-review readiness, and navigation.
- `pages/1_structure.py` to `pages/5_market.py`: five independent domain-analysis pages.
- `components/common.py`: shared domain-page components and read-only local PostgreSQL preview.
- `components/overview.py`: read-only catalogue and merge-registry validation and summary functions.

Run from the repository root:

```bash
streamlit run dashboard/app.py
```

## Data contract and safety gates

The integrated home page reads only `data/metadata/catalog.csv` and `data/metadata/merge_registry.csv` for project readiness. It does not synthesize official statistics, aggregate values across tables, or write to the database.

A table is counted as available for analysis only when its catalogue status is exactly `approved_for_analysis`. A merge pair is counted as approved only when its registry status is `approved` and a reviewer is recorded.

Before a cross-domain comparison is published, reviewers must verify population, survey design, grain, classification version, unit, denominator, time coverage, and join cardinality. Incompatible series remain separate.

The five current domain labels and allocations are provisional until the study team confirms them. Do not infer final ownership from page names.

## Current limitations

- The catalogue is an inventory, not proof that every table has been downloaded or fully defined.
- The dashboard does not display actual KOSIS measures until the corresponding metadata and observations pass review.
- Cross-domain KPI cards and charts remain intentionally unavailable while no approved merge pair and reviewed output exist.
- Online deployment is not included; it requires separate approval.
