# P03 engineering upgrade — 5 December 2026

Baseline: 2a1f0b1. Isolated worktree and synthetic fixtures only. No company database, credentials or private workbooks accessed.

| Gate | Before | After |
|---|---|---|
| Regression tests | 161 passed | 170 passed |
| Ruff E7/E9/F | 50 findings | Pass with 10 legacy findings covered by documented per-file exceptions |
| Dependency lock | None | uv.lock, Python 3.14 |
| Formatting | Baseline | 66 Python files pass |
| AST parity | Baseline | 65/65 prior to intentional provenance fix |
| New contract suite | 8 passed, 1 failed | 9 passed |

The new regression exposed acceptance of a reviewed observation with missing review ID. The promotion function now rejects blank review provenance. Original tests still pass. New tests cover stable golden IDs under input reversal, platform-specific cluster ID namespace, blank identities, missing provenance, blank composite key, whitespace duplicate, missing required column, orphan brand and key fingerprint stability. Key fingerprint is not a full-content digest; platform namespace test concerns cluster_id only.

PostgreSQL 18 native integration on a separate temporary loopback instance: nine synthetic CSVs, first SUCCESS, second SKIPPED, same batch fingerprint and unchanged counts in nine tables. Test database dropped and isolated server stopped. No Docker daemon needed locally; existing CI Compose validation and PostgreSQL job retained. No new engine or measured performance improvement. AST parity log precedes intentional fix. Screenshots are browser captures of actual logs, not native terminal UI. AI-assisted lab, not production certification.

## Reproduce

    uv sync --locked --python 3.14
    uv run --locked ruff check src tests
    uv run --locked ruff format --check src tests
    uv run --locked pytest -q

Use the existing integration harness against a disposable PostgreSQL instance only. Rollback: revert the upgrade commit; no database migration.

## Evidence

![Before](before-log-view.png)
![After](after-log-view.png)
![PostgreSQL replay](postgres-log-view.png)

[Before tests](before-tests.txt) | [New contract failure](contract-failure.txt) | [Final tests](final-tests.txt) | [AST before fix](ast-parity.txt) | [PostgreSQL](postgres-replay.txt)

## SHA-256
- after-lint.txt: 82b3e6a6c090a57601d22943bd23fca9218d1031dbe5a7b754092f9a156b4f18
- after-log-view.png: 71cae671a15f7c7d7fc12996331a028f96508488f34aef23c544f27a61b3a33c
- after-tests.txt: 311a6db65f65d88fb23d67483dfd58238aff03e093040b0d8b459223e01e47d8
- ast-parity.txt: 6956f21b00b120c2de0555e4d5f8fbd62f68e9b489cd1f4e6faa080b87b1d69f
- before-lint.txt: 0f5900560480ae634c148c5902e4fc7a37448a2872d29d4566740e7c3c7d9f62
- before-log-view.png: 12c7bdad14f620252b3de23554cea4058b9382f001051b812c5f343c9d9a6d72
- before-tests.txt: 61335b622b2f05b0807874a67a2b49ef6f4222431efccca8eda0e93b896dbbcd
- contract-failure.txt: acaf2eb94f8cbbac630b51330f0d19f3316bd5566b2d4352074400ec30a31608
- final-tests.txt: 87aee308cce35c6cca5a3ca59c9b8ef5920339f9b3065f5f3fa39dfede3b2ff0
- postgres-log-view.png: 353ef068b55b9076d7aa1ddccc7ccd77033ba45aef45cc53b729f4850d8719ee
- postgres-replay.txt: 120f8d45a55cf4cd05d1f09e23ca3d966c0c548d152bfedb27426c713c273487
