# NEO QA integration candidate

Central reusable workflow and gate source pinned to b2e22066be52edfd3610a0cce9703a9dfca82e26. Existing CI jobs unchanged; final gate evaluates GitHub needs results for fast-quality, postgres-integration, locked-engineering. PostgreSQL integration uses the existing disposable CI service, not a production database.

This is a CI aggregation check only, not security certification, provenance, runtime certification or deployment approval. No required status check configured. Review before merge.
