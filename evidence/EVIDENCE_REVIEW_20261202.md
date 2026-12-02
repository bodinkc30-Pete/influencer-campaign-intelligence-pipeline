# P03 Evidence Review — 2 December 2026

## Scope and provenance
AI-assisted operation at repository owner's request, 2 December 2026 Bangkok time. Source commit 9373c5e562011c6d3af3c9841ebe2e18b790d2f3. Executed from a git archive of the public repository, isolated from original working files and employer data. Python 3.12.10, pytest 9.1.1, local PostgreSQL 18.6. Synthetic integration fixture only. The two PNGs are browser captures of selected actual logs, not direct terminal or database-client screenshots. Original logs and archive remain private. No independent candidate skill certification.

## Execution and results
- Full suite: 161 passed in 0.98 seconds, exit 0.
- Focused identity decision, corroboration, PII, semantic and temporal tests: 31 passed in 0.16 seconds. These are a subset of the 161, not additional unique tests.
- Initialized separate PostgreSQL cluster; bound only to localhost on a separate port. First harness attempt encountered a required PGPASSWORD environment precondition. Supplied a lab-only placeholder in the temporary process, not a company credential; no source change. Re-ran harness.
- Harness created a disposable database and nine synthetic CSV fixtures; first run SUCCESS, nine source rows. Nine core tables each contained one row. Same-batch rerun SKIPPED, identical fingerprint, unchanged row counts. Harness PASS, exit 0, disposable database dropped and isolated server stopped.
- Historical CI cache incident is documented in the existing RCA. It describes initial setup failure before tests, correction of cache-dependency-path to requirements-dev.txt, and recovery. It is distinct from today's environment precondition; no fresh CI failure intentionally introduced.
- No private workbook ingestion, production database connection, external alert delivery, live human review or large-scale benchmark performed.

## Evidence register
| Claim | Evidence | Type |
|---|---|---|
| Regression, ambiguous identity blocked, PII and temporal controls | [Log capture](2026-12-02/governance-regression-log-view.png), [selected actual log](2026-12-02/governance-results.txt) | Fresh automated tests |
| PostgreSQL integration and idempotency | [Log capture](2026-12-02/postgres-integration-log-view.png), [actual harness output](2026-12-02/integration-results.txt) | Fresh synthetic DB runtime |
| Source-to-master-to-score lineage | [Lineage example](semantic/lineage_example.md) | Existing synthetic explanatory example |
| Ambiguous identity not promoted | [Identity example](semantic/synthetic_identity_resolution_example.csv) | Existing synthetic example, exercised by semantic tests |
| Historical setup incident | [RCA](../docs/reliability/ci_cache_incident_v1.md) | Historical CI document |
| Existing hosted CI | [Run 35121155984](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/35121155984) | Baseline hosted CI |

## Interview mapping
HR: business objective, actual personal contribution, privacy and lab scope.
DE: deterministic identity resolution, canonical IDs, source-row hash, incremental UPSERT and batch fingerprint.
DA: matching explanations, metric grain, target-campaign exclusion to prevent leakage.
QA/DQ: unresolved identity cannot be promoted without evidence; test PII and invalid watermarks; verify expected failure/recovery.
Governance: source provenance, review decisions, human approval, distinction between ownership policy and actual enforcement.
Operations: diagnose environment failures, reproduce minimally, retest and retain evidence.

## Gaps / next actions
Formal data owner/steward assignment and RACI, executable approval/RBAC controls, DQ scorecard, direct SQL client screenshots, end-to-end controlled warehouse failure/recovery and larger synthetic-volume testing remain outstanding. Existing historical aggregate master/alias/core counts are not results of today's nine-row fixture. Do not claim production ownership or actual employer data stewardship. Candidate should reproduce the lab independently.