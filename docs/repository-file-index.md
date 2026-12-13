# 저장소 전체 파일 색인

[팀원 통합 설명서](team-manual.md) 참조. Actual tracked paths plus newly added documentation at this checkpoint. Test names are extracted from source. Historical notebooks are not active. Local data, .work and .venv are excluded.

Tracked file inventory: 270. Recheck git ls-files after subsequent changes.

## (root) (11)

| Path | Role |
|---|---|
| `.editorconfig` | Editor formatting configuration |
| `.env.example` | Example environment keys, not secrets |
| `.gitattributes` | Git line-ending rules |
| `.gitignore` | Local data, environment and output exclusions |
| `.python-version` | Default Python version |
| `AGENTS.md` | Shared AI, data, approval and collaboration contract |
| `CONTRIBUTING.md` | Issue, branch, PR and review workflow |
| `README.md` | Project entry point / start links |
| `pyproject.toml` | Tool and test configuration |
| `requirements.in` | Dependency source list |
| `requirements.txt` | Dependency requirements |

## .github (25)

| Path | Role |
|---|---|
| `.github/ISSUE_TEMPLATE/analysis.md` | analysis / .github/ISSUE_TEMPLATE |
| `.github/ISSUE_TEMPLATE/bug.md` | bug / .github/ISSUE_TEMPLATE |
| `.github/ISSUE_TEMPLATE/data.md` | data / .github/ISSUE_TEMPLATE |
| `.github/ISSUE_TEMPLATE/task.md` | task / .github/ISSUE_TEMPLATE |
| `.github/PULL_REQUEST_TEMPLATE.md` | PULL_REQUEST_TEMPLATE / .github |
| `.github/copilot-instructions.md` | copilot-instructions / .github |
| `.github/skills/01_project_management/automation-engineering/SKILL.md` | Skill: 반복 업무 자동화·성과 측정 |
| `.github/skills/01_project_management/git-collaboration/SKILL.md` | Skill: Git 협업·리뷰·충돌 복구 |
| `.github/skills/01_project_management/project-planning/SKILL.md` | Skill: 분석 기획·범위·업무 분담 및 완료 기준 설계 |
| `.github/skills/01_project_management/project-qa/SKILL.md` | Skill: 독립 검수·실행·오류 재현 |
| `.github/skills/02_data_engineering/data-engineering/SKILL.md` | Skill: 데이터 수집·정제·표준화·병합 |
| `.github/skills/02_data_engineering/python-development/SKILL.md` | Skill: Python 개발 및 오류 해결 |
| `.github/skills/02_data_engineering/source-research/SKILL.md` | Skill: KOSIS 원문·메타데이터 검증 |
| `.github/skills/03_data_analysis/business-analysis/SKILL.md` | Skill: 경영 시사점과 의사결정 연결 |
| `.github/skills/03_data_analysis/data-visualization/SKILL.md` | Skill: 그래프 및 시각화 검수 |
| `.github/skills/03_data_analysis/eda-analysis/SKILL.md` | Skill: 데이터 탐색 및 분석질문 검증 |
| `.github/skills/03_data_analysis/statistical-analysis/SKILL.md` | Skill: 검정·상관·회귀의 적합성 평가 |
| `.github/skills/04_delivery/career-portfolio/SKILL.md` | Skill: 개인별 기여 및 취업 포트폴리오 |
| `.github/skills/04_delivery/dashboard-development/SKILL.md` | Skill: Streamlit·Plotly 분석 전달 |
| `.github/skills/04_delivery/documentation/SKILL.md` | Skill: 보고서·발표 및 재현 안내 |
| `.github/skills/05_learning/learning-coach/SKILL.md` | Skill: 팀원의 코드 이해 및 역량 실습 |
| `.github/workflows/bootstrap-org-project.yml` | Workflow: Configure organization project (manual) |
| `.github/workflows/bootstrap-tracking.yml` | Workflow: Initialize issue tracking |
| `.github/workflows/snapshot.yml` | Workflow: Starter source snapshot |
| `.github/workflows/validate.yml` | Workflow: Initial validation |

## .vscode (2)

| Path | Role |
|---|---|
| `.vscode/extensions.json` | VS Code extension recommendations |
| `.vscode/settings.json` | VS Code workspace settings |

## ai (9)

| Path | Role |
|---|---|
| `ai/examples/README.md` | AI 사례 |
| `ai/examples/source-research-web-inventory.md` | 실제 AI 지원 사례 — KOSIS 1차 조사 교차검토 |
| `ai/examples/verified-case-template.md` | AI 활용 사례 기록 |
| `ai/prompts/analysis.md` | 분석 요청문 |
| `ai/prompts/dashboard.md` | 승인 데이터만 조회, 합성 예시 표시 |
| `ai/prompts/data-preparation.md` | 원본 해시, 매핑, 단위, 결측 및 승인 확인 |
| `ai/review_checklists/ai-quality-cycle.md` | 재현 → 수정 → 테스트 → 명세 대조 |
| `ai/review_checklists/analysis.md` | 검수 |
| `ai/skill-index.md` | 프로젝트 스킬 선택표 |

## analysis (21)

| Path | Role |
|---|---|
| `analysis/00_data_setup.py` | Maintained Python starter / role or member workspace |
| `analysis/00_environment.py` | Maintained Python starter / role or member workspace |
| `analysis/01_structure/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/02_management/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/03_employment/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/04_innovation/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/05_market/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/06_finance/analysis.py` | Maintained Python starter / role or member workspace |
| `analysis/99_integration/integration.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_01/README.md` | member_01 - 경영기획 |
| `analysis/members/member_01/practice.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_02/README.md` | member_02 - 경영관리 |
| `analysis/members/member_02/practice.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_03/README.md` | member_03 - 인사 |
| `analysis/members/member_03/practice.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_04/README.md` | member_04 - 전략기획 |
| `analysis/members/member_04/practice.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_05/README.md` | member_05 - 마케팅 |
| `analysis/members/member_05/practice.py` | Maintained Python starter / role or member workspace |
| `analysis/members/member_06/README.md` | member_06 - 재무·회계·총무 |
| `analysis/members/member_06/practice.py` | Maintained Python starter / role or member workspace |

## config (4)

| Path | Role |
|---|---|
| `config/data_schema.yaml` | Observation schema and merge contract |
| `config/plot_style.yaml` | Plot configuration |
| `config/project.yaml` | Project and supported Python settings |
| `config/team.json` | Six-member role/path contract |

## dashboard (12)

| Path | Role |
|---|---|
| `dashboard/app.py` | Integrated Streamlit entry point |
| `dashboard/assets/README.md` | Assets |
| `dashboard/components/README.md` | Common components |
| `dashboard/components/__init__.py` | Python module: __init__ |
| `dashboard/components/common.py` | Shared read-only display helpers; only reviewed local CSV data may be shown. |
| `dashboard/components/overview.py` | Read-only project catalogue summary using the canonical analysis approval gate. |
| `dashboard/pages/1_structure.py` | Role-specific Streamlit page: 1_structure |
| `dashboard/pages/2_management.py` | Role-specific Streamlit page: 2_management |
| `dashboard/pages/3_employment.py` | Role-specific Streamlit page: 3_employment |
| `dashboard/pages/4_innovation.py` | Role-specific Streamlit page: 4_innovation |
| `dashboard/pages/5_market.py` | Role-specific Streamlit page: 5_market |
| `dashboard/pages/6_finance.py` | Role-specific Streamlit page: 6_finance |

## data (36)

| Path | Role |
|---|---|
| `data/metadata/README.md` | 메타데이터 관리 |
| `data/metadata/catalog.csv` | Canonical catalogue and approval metadata |
| `data/metadata/dictionary.csv` | Field and metric definitions |
| `data/metadata/domain_assignment_candidates.csv` | Provisional six-role assignment |
| `data/metadata/kosis_acquisition_register.csv` | Per-table intake and currentness register |
| `data/metadata/kosis_basic_metadata_review.csv` | Historical KOSIS metadata evidence: kosis_basic_metadata_review |
| `data/metadata/kosis_domain_review_register.csv` | Detailed table review register |
| `data/metadata/kosis_pilot_table_info.csv` | Historical KOSIS metadata evidence: kosis_pilot_table_info |
| `data/metadata/kosis_remaining_metadata_review.csv` | Historical KOSIS metadata evidence: kosis_remaining_metadata_review |
| `data/metadata/kosis_web_category_coverage.csv` | Historical KOSIS metadata evidence: kosis_web_category_coverage |
| `data/metadata/kosis_web_inventory_full.csv` | Historical KOSIS metadata evidence: kosis_web_inventory_full |
| `data/metadata/kosis_web_inventory_partial.csv` | Historical KOSIS metadata evidence: kosis_web_inventory_partial |
| `data/metadata/manifest.csv` | Approved file paths and hashes |
| `data/metadata/merge_registry.csv` | Human-approved merge rules |
| `data/original/01_structure/README.md` | 01_structure |
| `data/original/02_management/README.md` | 02_management |
| `data/original/03_employment/README.md` | 03_employment |
| `data/original/04_innovation/README.md` | 04_innovation |
| `data/original/05_market/README.md` | 05_market |
| `data/original/06_finance/README.md` | 06_finance |
| `data/original/README.md` | Raw KOSIS source data |
| `data/processed/01_structure/README.md` | 01_structure |
| `data/processed/02_management/README.md` | 02_management |
| `data/processed/03_employment/README.md` | 03_employment |
| `data/processed/04_innovation/README.md` | 04_innovation |
| `data/processed/05_market/README.md` | 05_market |
| `data/processed/06_finance/README.md` | 06_finance |
| `data/processed/README.md` | processed |
| `data/reference/01_structure/README.md` | 01_structure — 경영기획 매핑 |
| `data/reference/02_management/README.md` | 02_management — 경영관리 매핑 |
| `data/reference/03_employment/README.md` | 03_employment — 인사 매핑 |
| `data/reference/04_innovation/README.md` | 04_innovation — 전략기획 매핑 |
| `data/reference/05_market/README.md` | 05_market — 마케팅 매핑 |
| `data/reference/06_finance/README.md` | 06_finance — 재무·회계·총무 매핑 |
| `data/reference/README.md` | reference |
| `data/reference/mapping.template.yaml` | Unfilled mapping template |

## docs (34)

| Path | Role |
|---|---|
| `docs/code-reading-guide.md` | 초보자용 코드 읽기 순서 |
| `docs/decisions/2026-12-11-clean-start-v3.4.md` | Clean Start v3.4 — 2026-12-11 |
| `docs/decisions/2026-12-11-csv-python-scope.md` | CSV/Python 중심 운영 전환 결정 |
| `docs/decisions/archive/README.md` | 역사 기록 색인 |
| `docs/guides/ai.md` | AI 활용 |
| `docs/guides/backup-restore.md` | CSV/Python 데이터 백업·복원 운영 가이드 |
| `docs/guides/clean-start-checklist.md` | Administrator cutover and cleanup |
| `docs/guides/dashboard.md` | Dashboard 운영 |
| `docs/guides/data-acquisition.md` | KOSIS 데이터 착수 및 승인 |
| `docs/guides/data-processing.md` | 데이터 처리 및 승인 흐름 |
| `docs/guides/data-rights.md` | KOSIS 통계 활용 및 공개 기준 |
| `docs/guides/data-workspace.md` | 6개 직무 단일 PC 데이터 셋업 운영 가이드 |
| `docs/guides/first-meeting.md` | 첫 회의 및 6인 온보딩 |
| `docs/guides/git-workflow.md` | GitHub 6인 공동개발 워크플로 |
| `docs/guides/github-admin.md` | GitHub 관리 및 조직 Project 운영 기준 |
| `docs/guides/kosis-domain-classification.md` | KOSIS 137개 통계표 — 6개 직무 분류 후보 |
| `docs/guides/kosis-domain-review-register.md` | KOSIS 137개 통계표 — 6개 직무 분류 및 원문 메타데이터 검토 대장 |
| `docs/guides/local-release.md` | 로컬 통합 검수 및 원격 반영 준비 |
| `docs/guides/project-board.md` | GitHub Projects 운영 및 검수 상태 |
| `docs/guides/setup.md` | 공통 실행 환경 |
| `docs/guides/single-pc-six-member-validation.md` | 단일 Windows PC 6인 협업 검증 가이드 |
| `docs/guides/six-member-operation.md` | 6인 공동개발 운영설명서 |
| `docs/qa.md` | 팀 검수 대장 |
| `docs/repository-file-index.md` | Complete tracked-file inventory |
| `docs/repository-map.md` | sub_study 저장소 구조 안내 (6인 팀 소스) |
| `docs/specification/data.md` | 데이터 처리 규격 |
| `docs/specification/domain-proposal.md` | 6인 회사 직무 및 분석영역 매핑 |
| `docs/specification/field-contract.md` | 직무별 분석 및 통합 계약 (실제 데이터 조사 후 확정) |
| `docs/specification/project.md` | 현행 6인 운영 명세 (2026-12-11) |
| `docs/start-here.md` | 첫날 시작 |
| `docs/team-manual.md` | Integrated team manual |
| `docs/templates/presentation.md` | 최종 발표 구성안 (템플릿) |
| `docs/templates/report.md` | 대한민국 중견기업 종합 분석 보고서 (템플릿) |
| `docs/workplan.md` | 4주 업무 계획 |

## notebooks (21)

| Path | Role |
|---|---|
| `notebooks/00_data_setup.ipynb` | Historical only; not executed |
| `notebooks/00_environment.ipynb` | Historical only; not executed |
| `notebooks/01_structure/analysis.ipynb` | Historical only; not executed |
| `notebooks/02_management/analysis.ipynb` | Historical only; not executed |
| `notebooks/03_employment/analysis.ipynb` | Historical only; not executed |
| `notebooks/04_innovation/analysis.ipynb` | Historical only; not executed |
| `notebooks/05_market/analysis.ipynb` | Historical only; not executed |
| `notebooks/06_finance/analysis.ipynb` | Historical only; not executed |
| `notebooks/99_integration/integration.ipynb` | Historical only; not executed |
| `notebooks/members/member_01/README.md` | Historical only; not executed |
| `notebooks/members/member_01/practice.ipynb` | Historical only; not executed |
| `notebooks/members/member_02/README.md` | Historical only; not executed |
| `notebooks/members/member_02/practice.ipynb` | Historical only; not executed |
| `notebooks/members/member_03/README.md` | Historical only; not executed |
| `notebooks/members/member_03/practice.ipynb` | Historical only; not executed |
| `notebooks/members/member_04/README.md` | Historical only; not executed |
| `notebooks/members/member_04/practice.ipynb` | Historical only; not executed |
| `notebooks/members/member_05/README.md` | Historical only; not executed |
| `notebooks/members/member_05/practice.ipynb` | Historical only; not executed |
| `notebooks/members/member_06/README.md` | Historical only; not executed |
| `notebooks/members/member_06/practice.ipynb` | Historical only; not executed |

## outputs (22)

| Path | Role |
|---|---|
| `outputs/01_structure/figures/README.md` | 01_structure / figures |
| `outputs/01_structure/reports/README.md` | 01_structure / reports |
| `outputs/01_structure/tables/README.md` | 01_structure / tables |
| `outputs/02_management/figures/README.md` | 02_management / figures |
| `outputs/02_management/reports/README.md` | 02_management / reports |
| `outputs/02_management/tables/README.md` | 02_management / tables |
| `outputs/03_employment/figures/README.md` | 03_employment / figures |
| `outputs/03_employment/reports/README.md` | 03_employment / reports |
| `outputs/03_employment/tables/README.md` | 03_employment / tables |
| `outputs/04_innovation/figures/README.md` | 04_innovation / figures |
| `outputs/04_innovation/reports/README.md` | 04_innovation / reports |
| `outputs/04_innovation/tables/README.md` | 04_innovation / tables |
| `outputs/05_market/figures/README.md` | 05_market / figures |
| `outputs/05_market/reports/README.md` | 05_market / reports |
| `outputs/05_market/tables/README.md` | 05_market / tables |
| `outputs/06_finance/figures/README.md` | 06_finance / figures |
| `outputs/06_finance/reports/README.md` | 06_finance / reports |
| `outputs/06_finance/tables/README.md` | 06_finance / tables |
| `outputs/99_integration/figures/README.md` | 99_integration / figures |
| `outputs/99_integration/reports/README.md` | 99_integration / reports |
| `outputs/99_integration/tables/README.md` | 99_integration / tables |
| `outputs/README.md` | 직무별 결과물 |

## portfolio (8)

| Path | Role |
|---|---|
| `portfolio/member_01/README.md` | 개인 기여 기록 |
| `portfolio/member_02/README.md` | 개인 기여 기록 |
| `portfolio/member_03/README.md` | 개인 기여 기록 |
| `portfolio/member_04/README.md` | 개인 기여 기록 |
| `portfolio/member_05/README.md` | 개인 기여 기록 |
| `portfolio/member_06/README.md` | 개인 기여 기록 |
| `portfolio/team/project-showcase.md` | 팀 성과 |
| `portfolio/template.md` | 개인 기여 |

## scripts (22)

| Path | Role |
|---|---|
| `scripts/README.md` | 실행 스크립트 안내 |
| `scripts/audit_catalog_completeness.py` | Report catalog metadata completeness without changing source records. |
| `scripts/backup_restore_csv.py` | Command-line interface for the reviewed CSV backup/restore workflow. |
| `scripts/bootstrap_org_project.py` | Manual, scoped Organization Projects setup. No token needed for dry-run. |
| `scripts/bootstrap_tracking.py` | Idempotent repository-only setup; never deletes or changes existing definitions. |
| `scripts/build_domain_candidates.py` | Build a review-only six-role assignment candidate file from the KOSIS web inventory. |
| `scripts/build_kosis_domain_review_register.py` | Join KOSIS detail metadata to six-role candidates without approving anything. |
| `scripts/check_environment.py` | Python module: find_missing_modules, main |
| `scripts/ci_validate.py` | CI entry point. Synthetic inputs exist only in a temporary ignored directory. |
| `scripts/collect_catalog.py` | Run only with a confirmed target subtree ID and personal KOSIS key. |
| `scripts/discover_kosis_scope.py` | Discover exact approved subtree using a personal KOSIS API key. |
| `scripts/import_candidate.py` | Python module: import_candidate |
| `scripts/prepare_data.py` | Create a mapped candidate only; never overwrite source or existing candidate. |
| `scripts/run_all.py` | Execute maintained Python starters, not personal drafts or historical notebooks. |
| `scripts/run_dashboard.bat` | run dashboard configuration / launcher |
| `scripts/run_dashboard.sh` | run dashboard configuration / launcher |
| `scripts/setup.bat` | setup configuration / launcher |
| `scripts/setup.sh` | setup configuration / launcher |
| `scripts/setup_data_workspace.py` | Initialize and inspect the local six-role KOSIS CSV data workspace. |
| `scripts/simulate_six_member_pc.py` | Local-only six-member collaboration simulation on one Windows PC. |
| `scripts/team_plan.py` | Local-only six-member plan; no GitHub calls. |
| `scripts/verify_snapshot.py` | Starter source snapshot creation and verification |

## src (10)

| Path | Role |
|---|---|
| `src/__init__.py` | Python module: __init__ |
| `src/backup_restore.py` | Safe local backup/restore for approved CSV data and project metadata. |
| `src/collection.py` | API credentials stay local. Verify endpoint and table parameters against KOSIS guide. |
| `src/config.py` | Python module: config |
| `src/data.py` | Explicitly mapped flat CSV only; KOSIS multi-header layouts require a reviewed adapter. |
| `src/data_workspace.py` | Single-PC, six-role CSV data workspace and KOSIS intake register. |
| `src/domain_assignment.py` | Evidence-traceable six-role classification candidates for the 137 KOSIS tables. |
| `src/repository.py` | Review-gated CSV publication and read-only lookup. |
| `src/team.py` | Canonical six-member role and analysis-domain registry. |
| `src/visualization.py` | Python module: configure |

## tests (33)

| Path | Role |
|---|---|
| `tests/test_backup_restore.py` | Regression: default backup contains metadata and only manifest approved processed data; backup can include raw and private candidates only when explicit; +12 more |
| `tests/test_catalog.py` | Regression: catalog header |
| `tests/test_catalog_audit.py` | Regression: audit reports pending catalog without mutating; audit counts eligible and approved rows; +2 more |
| `tests/test_catalog_completeness.py` | Regression: summary counts unresolved metadata without treating pending as verified; summary detects duplicate and blank table ids; +2 more |
| `tests/test_dashboard.py` | Regression: pages start and block unapproved data; unapproved local view |
| `tests/test_dashboard_overview_ui.py` | Regression: overview search and status |
| `tests/test_data_setup_notebook.py` | Regression: data setup script is read only |
| `tests/test_data_workspace.py` | Regression: build register joins three sources and keeps assignment provisional; build register rejects source or assignment mismatch; +14 more |
| `tests/test_domain_assignment.py` | Regression: category and cross cutting assignment rules; unknown category or unmapped other title fails closed; +5 more |
| `tests/test_e2e_pipeline.py` | Regression: csv to dashboard with review gate |
| `tests/test_environment_contract.py` | Regression: python support and ci test step are explicit |
| `tests/test_execution_preflight.py` | Regression: environment checker reports missing modules; no ai or notebook dependency; +1 more |
| `tests/test_full_web_inventory.py` | Regression: full web inventory matches prior and catalog |
| `tests/test_governance.py` | Regression: agent policy and references; no synthetic demo in user facing paths; +4 more |
| `tests/test_integration.py` | Regression: separate tables and duplicate detection |
| `tests/test_inventory.py` | Regression: recursive catalog deduplication; fail closed; +1 more |
| `tests/test_kosis_domain_review_register.py` | Regression: register joins both evidence sources and keeps all review gates pending; register rejects candidate detail id mismatch; +3 more |
| `tests/test_kosis_metadata_evidence.py` | Regression: kosis detail evidence covers catalog exactly once; kosis detail evidence matches catalog identity and period; +1 more |
| `tests/test_local_import.py` | Regression: candidate hash and guard |
| `tests/test_mixed_metric_units.py` | Regression: flat rows keep metric specific units; annual adapter rejects multiple metrics in same year |
| `tests/test_notebook_templates.py` | Regression: python templates |
| `tests/test_org_project_plan.py` | Regression: plan only scoped existing issues; issue defaults preserve actual closed state; +3 more |
| `tests/test_overview_gate.py` | Regression: overview matches current catalog; empty approval state never counts observations |
| `tests/test_repository_publish.py` | Regression: publish and lookup; query rechecks live approval; +1 more |
| `tests/test_reviewed_query.py` | Regression: approval and series |
| `tests/test_single_pc_validation.py` | Regression: simulation branches follow six member prefixes; simulated git identities cannot be confused with real accounts; +8 more |
| `tests/test_six_member.py` | Regression: six member contract; independent python workspaces; +5 more |
| `tests/test_skill_contract.py` | Regression: skill contract |
| `tests/test_standardize.py` | Regression: zero missing decimal and original; unknown token rejected; +1 more |
| `tests/test_team_roles.py` | Regression: six company job functions are canonical and ordered; job function display does not change machine domain codes; +2 more |
| `tests/test_validation.py` | Regression: approved join and unmatched; merge requires approval record and unambiguous keys; +1 more |
| `tests/test_web_inventory.py` | Regression: partial web inventory |
| `tests/test_wide.py` | Regression: multiline headers to annual; reject ambiguous source |
