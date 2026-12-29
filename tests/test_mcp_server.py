"""scripts/mcp_server.py のテスト. 道具の関数は本物のデータで、読み直しは仮のフォルダで確かめる.

SDK（mcp）が入っていれば、サーバーを組み立てて MCP の呼び出しでも確かめる。
"""
from __future__ import annotations

import asyncio
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import mcp_server as ms  # noqa: E402
import mtlib  # noqa: E402


def test_overview_counts_match_files():
    ov = ms.mt_overview()
    claims, errors = mtlib.load_claims(ROOT)
    assert ov["claims"] == len(claims)
    assert ov["unreadable_files"] == len(errors)
    assert sum(b["claims"] for b in ov["buckets"]) == len(claims)
    assert "care-robot" in ov["seed_examples"]


def test_search_filters_sort_and_limit():
    res = ms.mt_search(bucket="2050-2059", limit=5)
    assert res["shown"] == min(5, res["total"])
    assert all(c["bucket"] == "2050-2059" for c in res["claims"])
    whole = ms.mt_search(bucket="2040-2100", limit=100)
    assert whole["total"] > res["total"]
    years = [c["target_year"] for c in whole["claims"]]
    assert years == sorted(years)
    japan = ms.mt_search(region="日本", certainty="モデル予測", limit=100)
    assert all(c["region"] == "日本" and c["certainty"] == "モデル予測" for c in japan["claims"])
    ranged = ms.mt_search(year_from=2060, year_to=2069, limit=100)
    assert all(2060 <= c["target_year"] <= 2069 for c in ranged["claims"])


def test_search_query_and_unknown_bucket():
    res = ms.mt_search(query="人口", limit=3)
    assert res["total"] > 0 and len(res["claims"]) <= 3
    assert ms.mt_search(query="人口 存在しない語の組み合わせ")["total"] == 0
    with pytest.raises(ValueError, match="年代が見つかりません"):
        ms.mt_search(bucket="1999-2000")


def test_get_claim_full_text_and_near_ids():
    cid = ms.mt_search(limit=1)["claims"][0]["id"]
    text = ms.mt_get_claim(cid)
    assert f"id: {cid}" in text and "## 見通し" in text
    with pytest.raises(ValueError, match="見つかりません"):
        ms.mt_get_claim(cid + "-x")


def test_match_needs_input_and_finds_claims():
    with pytest.raises(ValueError):
        ms.mt_match()
    res = ms.mt_match(text="介護の人手不足を補う見守りロボット", top=5)
    assert res["total"] > 0 and res["functions_used"]
    scores = [c["score"] for c in res["claims"]]
    assert scores == sorted(scores, reverse=True)
    narrowed = ms.mt_match(text="介護の人手不足を補う見守りロボット", bucket="2040-2049", top=50)
    assert all(c["bucket"] == "2040-2049" for c in narrowed["claims"])
    odd = ms.mt_match(functions=["no-such-function"], ipc=["B25J"])
    assert odd["unknown_keys"]["functions"] == ["no-such-function"]


def test_forecast_from_example_and_seed():
    md = ms.mt_forecast(example="care-robot", top=3)
    assert md.startswith("#") and "介護" in md
    fn = next(iter(mtlib.load_vocab(ROOT)["functions"]))
    md2 = ms.mt_forecast(seed={"name": "仮のシーズ", "functions": [fn]}, top=2)
    assert "仮のシーズ" in md2
    assert len(ms.mt_forecast(example="heat-adaptation", top=20)) <= ms.MAX_CHARS + 200
    with pytest.raises(ValueError, match="シーズの例が見つかりません"):
        ms.mt_forecast(example="no-such-seed")
    with pytest.raises(ValueError):
        ms.mt_forecast()


def test_cdm_filters():
    res = ms.mt_cdm(label="分岐", limit=100)
    assert res["total"] > 0
    assert all(r["label"].startswith("分岐") for r in res["rows"])
    strict = ms.mt_cdm(label="分岐", include_within_source=False, limit=100)
    assert strict["total"] < res["total"]
    assert all("†" not in r["label"] for r in strict["rows"])
    tk = res["rows"][0]["trend_key"]
    one = ms.mt_cdm(trend_key=tk)
    assert one["statement"] and all(r["trend_key"] == tk for r in one["rows"])
    assert "claims" in one["rows"][0]
    period = ms.mt_cdm(trend_key=tk, level="period", bucket="2050-2059")
    assert all(r["bucket"] == "2040-2100" for r in period["rows"])
    with pytest.raises(ValueError):
        ms.mt_cdm(level="decade")
    with pytest.raises(ValueError, match="流れの見出しが見つかりません"):
        ms.mt_cdm(trend_key="no-such-trend")


def test_vocab_and_timing():
    v = ms.mt_vocab("functions")
    assert set(v) == {"functions"} and v["functions"]
    assert {"trend_keys", "functions", "buckets", "certainty", "tech_domains"} <= set(ms.mt_vocab())
    with pytest.raises(ValueError):
        ms.mt_vocab("nothing")
    timing = ms.mt_timing_dissent()
    assert all(r["spread_years"] >= 20 for r in timing["rows"])


def test_reload_when_files_change(tmp_path, monkeypatch):
    shutil.copytree(ROOT / "vocab", tmp_path / "vocab")
    shutil.copytree(ROOT / "sources", tmp_path / "sources")
    (tmp_path / "examples" / "seeds").mkdir(parents=True)
    paths = mtlib.claim_paths(ROOT)[:3]

    def put(p: Path) -> None:
        dst = tmp_path / "claims" / p.parent.name / p.name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(p, dst)

    for p in paths[:2]:
        put(p)
    monkeypatch.setattr(ms, "ROOT", tmp_path)
    assert ms.mt_overview()["claims"] == 2
    put(paths[2])
    assert ms.mt_overview()["claims"] == 3


def test_version_mismatch_asks_to_reconnect(tmp_path, monkeypatch):
    """git pull でデータの版が変わったら、古い道具で読まずに再接続を求める."""
    shutil.copytree(ROOT / "vocab", tmp_path / "vocab")
    shutil.copytree(ROOT / "sources", tmp_path / "sources")
    (tmp_path / "examples" / "seeds").mkdir(parents=True)
    monkeypatch.setattr(ms, "ROOT", tmp_path)
    assert ms.mt_overview()["data_version"] == mtlib.DATA_VERSION
    (tmp_path / "datapackage.json").write_text('{"version": "99.0.0"}', encoding="utf-8")
    with pytest.raises(ms.InputError, match="再接続"):
        ms.mt_overview()
    (tmp_path / "datapackage.json").write_text(f'{{"version": "{mtlib.DATA_VERSION}"}}', encoding="utf-8")
    assert ms.mt_overview()["claims"] == 0


def test_server_over_mcp():
    pytest.importorskip("mcp")
    from mcp import Client

    async def run():
        async with Client(ms.build_server()) as client:
            listed = await client.list_tools()
            names = {t.name for t in listed.tools}
            res = await client.call_tool("mt_search", {"bucket": "2050-2059", "limit": 2})
            bad = await client.call_tool("mt_get_claim", {"claim_id": "no-such-claim"})
            return names, res, bad

    names, res, bad = asyncio.run(run())
    assert {fn.__name__ for fn in ms.TOOLS} <= names
    assert not res.is_error
    assert res.structured_content["shown"] == 2
    assert bad.is_error


def test_tree_lists_mains_parts_and_gaps():
    vocab = mtlib.load_vocab(ROOT)
    ov = ms.mt_overview()
    assert len(ov["main_trends"]) == len(mtlib.main_keys(vocab))
    assert any("mt_tree" in s for s in ov["next_steps"])
    tree = ms.mt_tree()
    first = tree["main_trends"][0]
    detail = ms.mt_tree(first["key"])
    assert detail["key_level"] == "main"
    assert [p["key"] for p in detail["parts"]] == first["parts"]
    sub = ms.mt_tree(first["parts"][0])
    assert sub["key_level"] == "sub"
    assert any(m["main"] == first["key"] and m["role"] == "構成" for m in sub["main_trends"])
    gaps = ms.mt_tree(gaps_only=True)
    assert gaps["total"] == len(gaps["gaps"]) and all(g["reasons"] for g in gaps["gaps"])
    with pytest.raises(ValueError):
        ms.mt_tree("no-such-key")
    cdm = ms.mt_cdm(trend_key=first["parts"][0])
    assert cdm["key_level"] == "sub" and cdm["main_trends"]
    match = ms.mt_match(text="介護 見守り ロボット")
    assert match["main_trends"] and "main_trends" in match["claims"][0]


def test_sources_and_claim_with_source():
    """出典の一覧・1 つの出典の詳細・見通しの全文に添える出典."""
    out = ms.mt_sources(query="NGFS")
    assert out["total"] >= 1
    sid = out["sources"][0]["id"]
    one = ms.mt_sources(source_id=sid)
    assert one["id"] == sid and one["scenarios"] and all(x["view"] in mtlib.VIEWS for x in one["scenarios"])
    cid = next(cid for x in one["scenarios"] for cid in x["claims"])
    text = ms.mt_get_claim(cid)
    assert f"source_id: {sid}" in text and f"<!-- 出典 sources/{sid}.yaml" in text
    goals = ms.mt_sources(view="目標", limit=100)
    assert goals["total"] > 0 and all(any(x["view"] == "目標" for x in r["scenarios"]) for r in goals["sources"])
    with pytest.raises(ms.InputError):
        ms.mt_sources(source_id="no-such-source")
    with pytest.raises(ms.InputError):
        ms.mt_sources(view="予想")


def test_cdm_views_box_and_goal_gap():
    gap = ms.mt_cdm(level="period", goal_gap_only=True, limit=100)
    assert gap["total"] > 0 and all(r["goal_gap"] and r["goal_support"] for r in gap["rows"])
    est = ms.mt_cdm(level="period", box="確立", limit=100)
    assert all(r["box"] == "確立" and r["agreement"] == "高い" for r in est["rows"])
    one = ms.mt_cdm(trend_key="carbon-neutrality", level="period")
    assert one["rule_version"] == mtlib.RULE_VERSION and "votes" in one["rows"][0]
    with pytest.raises(ms.InputError):
        ms.mt_cdm(box="強い")
    hits = ms.mt_search(view="目標", limit=5)
    assert hits["total"] > 0 and all(r["view"] == "目標" for r in hits["claims"])
