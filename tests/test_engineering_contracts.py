import pytest

from src.build_deterministic_identity_clusters import build_clusters, cluster_id
from src.promote_golden_master import build_master
from src.warehouse_contract import (
    blank_primary_keys,
    duplicate_primary_keys,
    foreign_key_violations,
    table_fingerprint,
    validate_required_columns,
)
from test_golden_master_promotion import accepted_row
from test_warehouse_contract import synthetic_tables


def test_golden_ids_stable_across_input_order():
    rows = [
        accepted_row("Demo_A", "a.xlsx"),
        accepted_row("demo_a", "b.xlsx"),
        accepted_row("demo_b", "c.xlsx"),
    ]
    first, _, stats = build_master(rows, [])
    second, _, replay_stats = build_master(list(reversed(rows)), [])
    assert first == second
    assert stats == replay_stats
    assert len(first) == 2
    assert sum(r["observation_count"] for r in first) == 3


def test_platform_namespace_separates_cluster_ids():
    assert cluster_id("tiktok", "Demo_A") == cluster_id("TIKTOK", "demo_a")
    assert cluster_id("tiktok", "demo_a") != cluster_id("instagram", "demo_a")


def test_blank_identity_rejected():
    with pytest.raises(ValueError, match="missing canonical_handle_candidate"):
        build_clusters([{"canonical_handle_candidate": "  "}])


def test_missing_review_provenance_rejected():
    with pytest.raises(ValueError, match="no review provenance"):
        build_master([], [accepted_row("demo_unreviewed")])


def test_blank_composite_key_detected():
    rows = synthetic_tables()["influencer_identity_alias"]
    rows[0]["source_row_hash"] = " "
    assert blank_primary_keys("influencer_identity_alias", rows)


def test_duplicate_key_normalizes_whitespace():
    rows = synthetic_tables()["dim_campaign"]
    duplicate = dict(rows[0], campaign_id=" " + rows[0]["campaign_id"] + " ")
    assert duplicate_primary_keys("dim_campaign", rows + [duplicate])


def test_required_column_missing_and_empty_input():
    rows = synthetic_tables()["dim_influencer"]
    del rows[0]["canonical_handle"]
    assert "dim_influencer:MISSING_COLUMN:canonical_handle" in validate_required_columns(
        "dim_influencer", rows
    )
    assert validate_required_columns("dim_influencer", []) == ["dim_influencer:EMPTY_INPUT"]


def test_orphan_brand_detected():
    tables = synthetic_tables()
    tables["dim_campaign"][0]["brand_id"] = "brd_missing"
    assert any(v["parent_table"] == "dim_brand" for v in foreign_key_violations(tables))


def test_key_fingerprint_order_invariant_and_key_sensitive():
    rows = [{"id": "demo_a"}, {"id": "demo_b"}]
    fingerprint = table_fingerprint(rows, ("id",))
    assert fingerprint == table_fingerprint(rows[::-1], ("id",))
    assert fingerprint != table_fingerprint([{"id": "demo_c"}, rows[1]], ("id",))
