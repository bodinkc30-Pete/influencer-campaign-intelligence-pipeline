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
- after-lint.txt: a4443afdcfb6d7363adb285762515ccf7cf50473b1a05c20c1a50f6bed4d26b0
- after-log-view.png: 71cae671a15f7c7d7fc12996331a028f96508488f34aef23c544f27a61b3a33c
- after-tests.txt: a4c253c5abd9a23ac4bdf412ab872d6a304ea12157232014e4ed232825cf7d03
- ast-parity.txt: f70e5a702d3d3f654ade32a4800cef9a2390e325b87d56ab10bad69345233860
- before-lint.txt: 1b6e4c9f7d2ff7c293cceb392d57ffd7f96a4dc20c703887f3e8600746393d8b
- before-log-view.png: 12c7bdad14f620252b3de23554cea4058b9382f001051b812c5f343c9d9a6d72
- before-tests.txt: ebabc5c3d59e26c0460aac5582b4d92a59868a5406f930b8520ffdf41c1d811e
- contract-failure.txt: 96a3cb45cc6cd6d9adfd016d30e5e9288f0a7639c06d89c94a1d8bcc13ef142f
- final-tests.txt: 7544d18bd28bce1e3172c6594370f5cc80b3dc4f75bfe431a0d8759d82c212b1
- postgres-log-view.png: 353ef068b55b9076d7aa1ddccc7ccd77033ba45aef45cc53b729f4850d8719ee
- postgres-replay.txt: c065153d7c919463e566938535e7cc5ce3e789b9ebd9cc6ee7d4eadfb6ceb92e
