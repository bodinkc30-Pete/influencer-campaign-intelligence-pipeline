# P03 — Evidence audit, 4 December 2026

## What, why, who, where, when and how

- **What:** Real PostgreSQL integration and stable core table counts.
- **Why:** let technical reviewers verify the data-engineering behavior rather than relying on a skill list.
- **Who:** evidence collected and documented with AI assistance at the repository owner's request. No independent candidate assessment is asserted.
- **Where:** existing GitHub-hosted CI; screenshots captured from a clean browser session on the owner's Windows workstation.
- **When:** source run and timestamps are linked below; evidence collection UTC: 2026-12-03T17:28:32+00:00.
- **How:** opened the original public Actions run page, captured its actual UI, verified run ID and source commit in the page, and selected relevant actual job-log excerpts. No fresh runtime or cloud deployment was triggered by the collection itself.

## Result

Nine public-safe fixture CSVs were loaded into PostgreSQL. The repeated load was skipped, fingerprint matched, core row counts were unchanged, and the temporary database was dropped.

- [Original workflow run 46863043277](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/46863043277)
- [Original job 143397066251](https://github.com/bodinkc30-Pete/influencer-campaign-intelligence-pipeline/actions/runs/46863043277/job/143397066251)
- Tested source commit: 2a1f0b16fbe2bf8ac0f973e76ddd3324a9cc1149.
- Repository HEAD at evidence collection: 2a1f0b16fbe2bf8ac0f973e76ddd3324a9cc1149. A subsequent evidence-only commit is not the source commit of the pictured run.

## Direct screenshot — actual GitHub Actions UI

![Direct GitHub Actions run screenshot](ci-direct.png)

The capture shows the actual public workflow overview, not a reconstructed UI. Workflow success is not proof that every possible production failure was tested.

## Selected execution output — browser log viewer

![Browser capture of selected actual execution output](execution-log-view.png)

[Selected timestamped execution log](selected-execution-log.txt). Only relevant public-safe log excerpts were retained; the complete log remains on the original CI job. P02's long E2E JSON is parsed to selected fields for readability. This is not a direct application or terminal screenshot.

## Scope and remaining evidence gaps

Hosted PostgreSQL integration harness with generated data; not a company database or proof of all possible identity matches.

**Next evidence:** Direct PostgreSQL client schema and query results with fictional identities; detailed entity-resolution and lineage failure evidence.

Existing architecture diagrams and historical evidence remain unchanged. This audit does not certify production readiness or the candidate's independent competence. No private business data, raw customer files, credentials or new cloud resources were used.

## Integrity

| File | SHA-256 |
|---|---|
| ci-direct.png | a194a8e00329137f434bcc1c0323684f7a3f607ba3a6d6aa5ffb69dad94885f3 |
| execution-log-view.png | 567f51e283d6a25a73631d87649cb9d85f9a5cd0db5cd279fee3efbd7968c220 |
| selected-execution-log.txt | e78818b136bbb7efe5ff9ca2cb1894561177d0504bce93cf5ab5b4dd09043006 |
