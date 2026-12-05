# P03 — Fresh native SQL evidence, 4 December 2026

## Result and scope

Fresh PostgreSQL 18.6 isolated localhost cluster using nine public-safe fictional CSVs from the existing integration fixture. First warehouse run SUCCESS, replay SKIPPED, fingerprints equal and all nine core table counts unchanged at one row per table. Actual psql displays the synthetic canonical handle and exact alias match, and nine core table names. The first cluster startup wrapper blocked on inherited stdout handles; that isolated cluster was stopped and the retry used redirected file handles. The successful temporary cluster was stopped. No existing PostgreSQL server or database was used. The identity match is a seeded integration example, not a comprehensive entity-resolution benchmark.

Runtime: isolated local synthetic lab, Windows, Python SQLite CLI or actual PostgreSQL psql. Captured the dedicated native console window itself; no reconstructed log viewer. AI-assisted execution and collection at the repository owner's request; not an independently completed candidate test.

Source commit: 32db3253f6e80d31260db7fb05524a569ad40387. No raw company data, private database or secret keys published. No new paid cloud resource.

## Reproduce

Use tests/integration/generate_postgres_integration_fixture.py to create fictional load-ready CSVs. Run the existing src.run_postgres_warehouse module twice against a disposable PostgreSQL database, then compare core table counts and batch fingerprints. tests/integration/run_postgres_integration.py provides the full automated equivalent. Do not use the company database.

[Machine-readable run result](result.json)

## Actual psql: canonical influencer and alias

![Actual psql: canonical influencer and alias](P03_MASTER.png)

## Actual psql: nine core tables

![Actual psql: nine core tables](P03_SCHEMA.png)

## Integrity

| File | SHA-256 |
|---|---|
| P03_MASTER.png | 2a7aef79803046b857bd4e6e629744455de1bb08f51f68399719bb7bafb02741 |
| P03_SCHEMA.png | be1b4d859347b57226ab258d19a97f21df2f03c2e5420954664c99bf5fa86229 |
| result.json | 494caf202b3918d7a29663c3ae7d0b9e4e27194a77c9389943e10bde51cea708 |
