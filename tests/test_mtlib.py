"""mtlib・fix_yaml のテスト. 本物の vocab と、仮の見通しを使う."""
from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import fix_yaml  # noqa: E402
import mtlib  # noqa: E402
import retag  # noqa: E402

V = mtlib.load_vocab(ROOT)


# シナリオの型ごとの、仮のシナリオの id
SCENARIO_IDS = {"中位・基準": "main", "現行政策": "cps", "見立て": "expert", "法則・慣性": "fixed", "シナリオの幅": "range",
                "変種": "variant", "別の未来像": "alt", "ストレス": "stress", "約束の実現": "pledges",
                "目標への道筋": "pathway", "計画・目標": "plan"}


def make_claim(**over):
    """仮の見通し. source は出典の中身（write が sources/ に書く）、scenario_type はシナリオの型."""
    meta = {
        "id": "test-src-2050-example",
        "title": "テストの見通し",
        "kind": "トレンド",
        "certainty": "モデル予測",
        "target_year": 2050,
        "bucket": "2050-2059",
        "scope": "世界",
        "domain": ["社会"],
        "direction": "増加",
        "conditions": "無条件",
        "trend_keys": ["ageing"],
        "stance": "支持",
        "needs": ["介護の担い手の確保"],
        "functions": ["automate-labor", "assist-body"],
        "tech_domains": ["ロボット・自動化"],
        "source": {"title": "報告書", "publisher": "テスト機関（TA）", "publisher_type": "国際機関",
                   "region": "国際", "year": 2024, "url": "https://example.org/", "accessed": "2026-12-10",
                   "language": "en"},
        "verification": "確認済み",
        "collected_by": "intl-a",
        "updated": "2026-12-10",
    }
    src_over = over.pop("source", {})
    meta.update(over)
    if "bucket" not in over:  # 年代は target_year から決める（食い違いを試すときだけ bucket を渡す）
        meta["bucket"] = mtlib.bucket_of(meta["target_year"], V)
    meta["source"] = {**meta["source"], **src_over}
    return meta


BODY = """# テストの見通し

## 見通し
高齢者の割合は2050年に上がる。これは仮の文で、検査の文字数を満たすために十分な長さを持たせている。高齢化の流れを例にして書いている。

## 根拠と前提
人口の年齢構成から推計する。出生率と死亡率の仮定による。前提が崩れれば結果も変わる。仮の説明を続けて文字数を確保する。

## 技術・事業への含意
介護の人手を補う機器の需要が増えると考えられる。見守りや移乗の支援が例になる。
"""


@pytest.fixture()
def repo(tmp_path):
    shutil.copytree(ROOT / "vocab", tmp_path / "vocab")
    for b in mtlib.bucket_keys(V):
        (tmp_path / "claims" / b).mkdir(parents=True)
    return tmp_path


def write(repo: Path, meta: dict, body: str = BODY) -> Path:
    """見通しを書く. 出典は中身から id を決めて sources/ に書き、シナリオを足す."""
    meta = dict(meta)
    src = meta.pop("source")
    stype = meta.pop("scenario_type", None) or ("計画・目標" if meta.get("certainty") == "計画・目標" else "中位・基準")
    scid = meta.pop("scenario_id", None) or SCENARIO_IDS[stype]
    sid = meta.pop("source_id", None) or "src-" + hashlib.md5(
        json.dumps(src, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:8]
    sp = repo / "sources" / f"{sid}.yaml"
    sp.parent.mkdir(exist_ok=True)
    rec = yaml.safe_load(sp.read_text(encoding="utf-8")) if sp.exists() else {"id": sid, **src, "scenarios": []}
    if not any(x["id"] == scid for x in rec["scenarios"]):
        rec["scenarios"].append({"id": scid, "type": stype, "name": f"テストの{stype}（{scid}）"})
    sp.write_text(yaml.safe_dump(rec, allow_unicode=True, sort_keys=False), encoding="utf-8")
    meta["source_id"], meta["scenario_id"] = sid, scid
    p = repo / "claims" / meta["bucket"] / f"{meta['id']}.md"
    p.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n\n" + body, encoding="utf-8")
    return p


def test_bucket_of():
    v = mtlib.load_vocab(ROOT)
    assert mtlib.bucket_of(2039, v) is None
    assert mtlib.bucket_of(2040, v) == "2040-2049"
    assert mtlib.bucket_of(2049, v) == "2040-2049"
    assert mtlib.bucket_of(2050, v) == "2050-2059"
    assert mtlib.bucket_of(2079, v) == "2070-2079"
    assert mtlib.bucket_of(2080, v) == "2080-2100"
    assert mtlib.bucket_of(2100, v) == "2080-2100"
    assert mtlib.bucket_of(2101, v) == "2101-2200"
    assert mtlib.bucket_of(3000, v) == "2901-3000"
    assert mtlib.bucket_of(4000, v) == "3001-"


def test_vocab_consistency():
    v = mtlib.load_vocab(ROOT)
    for d in v["tech_domains"].values():
        for f in d["functions"]:
            assert f in v["functions"], f
    assert len(v["functions"]) >= 40
    assert all("statement" in t for t in v["trend_keys"].values())


def test_validate_ok(repo):
    write(repo, make_claim())
    v = mtlib.load_vocab(repo)
    claims, perr = mtlib.load_claims(repo)
    errors, _ = mtlib.validate(claims, v, repo)
    assert perr == [] and errors == []


def test_validate_errors(repo):
    write(repo, make_claim(id="bad-2150-x", target_year=2150, bucket="2050-2059", functions=["no-such"], certainty="シナリオ"))
    v = mtlib.load_vocab(repo)
    claims, _ = mtlib.load_claims(repo)
    errors, _ = mtlib.validate(claims, v, repo)
    text = "\n".join(errors)
    assert "bucket が target_year と合いません" in text
    assert "functions の値が vocab にありません" in text
    assert "確度がシナリオなのに" in text  # 中位・基準のシナリオに確度シナリオは付けない


def test_validate_sources(repo):
    """出典とシナリオの指し先の誤り、古い形（source の埋め込み）、確度と型の食い違いを誤りにする."""
    v = mtlib.load_vocab(repo)
    write(repo, make_claim(id="ok-2050-x"))
    write(repo, make_claim(id="plan-2050-x", certainty="計画・目標", scenario_type="中位・基準"))
    p = write(repo, make_claim(id="lost-2050-x"))
    p.write_text(p.read_text(encoding="utf-8").replace("scenario_id: main", "scenario_id: nowhere"), encoding="utf-8")
    old = repo / "claims" / "2050-2059" / "old-2050-x.md"
    meta = make_claim(id="old-2050-x")
    old.write_text("---\n" + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False) + "---\n\n" + BODY, encoding="utf-8")
    (repo / "sources" / "bad.yaml").write_text("id: other\ntitle: x\nscenarios:\n- id: Bad_ID\n  type: 予想\n",
                                               encoding="utf-8")
    claims, perr = mtlib.load_claims(repo)
    errors, warnings = mtlib.validate(claims, v, repo)
    text = "\n".join(errors)
    assert perr == []
    assert "確度が計画・目標なのに" in text
    assert "scenario_id が出典" in text and "nowhere" in text
    assert "source は使いません" in text and "必須の source_id がありません" in text
    assert "sources/bad.yaml: id とファイル名が違います" in text
    assert "type が vocab/scenario_types.yaml にありません: 予想" in text
    assert "シナリオの id は英小文字" in text
    assert any("この出典を指す見通しがありません" in w for w in warnings)


def test_publisher_note_warning(repo):
    write(repo, make_claim(source={"publisher": "テスト機関（TA）。報道は新聞"}))
    v = mtlib.load_vocab(repo)
    claims, _ = mtlib.load_claims(repo)
    errors, warnings = mtlib.validate(claims, v, repo)
    assert errors == []
    assert any("publisher に注記があります" in x for x in warnings)
    assert mtlib.normalize_publisher("中国工程院（CAE）") == "CAE"


def test_cdm_same_institution_counts_once(repo):
    v = mtlib.load_vocab(repo)
    for i, region in enumerate(["中国", "米国", "欧州"]):
        write(repo, make_claim(id=f"cae{i}-2050-ageing", source={"publisher": "中国工程院（CAE）", "region": region}))
    claims, _ = mtlib.load_claims(repo)
    t = mtlib.cdm_table(claims, v)
    assert t[("ageing", "2050-2059")]["label"] == "孤立"
    assert mtlib.cdm_table(claims, v, level="period")[("ageing", "2040-2100")]["label"] == "孤立"


def test_cdm_within_source_dissent(repo):
    v = mtlib.load_vocab(repo)
    insee = {"publisher": "フランス国立統計経済研究所（INSEE）"}
    # 同じ発行元の見込みどうし（対象の範囲の違いなど）で向きが分かれるだけなら、分岐だが発行元どうしは割れていない
    write(repo, make_claim(id="insee-mid-2070-ageing", target_year=2070, source=insee))
    write(repo, make_claim(id="insee-reg-2070-ageing", target_year=2070, stance="反対", scope="フランスの地方", source=insee))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2070-2079")]
    assert e["label"] == "分岐" and e["within_source"] is True
    assert e["votes"]["INSEE"]["side"] == "混在" and e["n_votes"] == 1
    # 別の発行元が反対すれば、発行元どうしの分岐
    write(repo, make_claim(id="other-2070-ageing", target_year=2070, stance="反対", source={"publisher": "Other（OTH）"}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2070-2079")]
    assert e["label"] == "分岐" and e["within_source"] is False


def test_period_helpers():
    assert mtlib.period_of(V, "2050-2059") == "2040-2100"
    assert mtlib.period_of(V, "2080-2100") == "2040-2100"
    assert mtlib.period_of(V, "2101-2200") == "2101-2200"
    assert mtlib.period_keys(V)[:2] == ["2040-2100", "2101-2200"] and len(mtlib.period_keys(V)) == 11
    assert mtlib.buckets_in(V, "2040-2100") == ["2040-2049", "2050-2059", "2060-2069", "2070-2079", "2080-2100"]
    assert mtlib.buckets_in(V, "2060-2069") == ["2060-2069"]
    assert mtlib.bucket_label(V, "2040-2100") == "21世紀後半（2040〜2100年）"
    assert mtlib.bucket_label(V, "2060-2069") == "2060年代"


def test_cdm_period_rollup(repo):
    """方向が同じでも、出典の年が別々の 10 年に散ると 10 年ごとは孤立、通すと合意になる."""
    v = mtlib.load_vocab(repo)
    for i, (year, pub, region) in enumerate([(2045, "A（A）", "米国"), (2055, "B（B）", "中国"), (2065, "C（C）", "欧州")]):
        write(repo, make_claim(id=f"r{i}-{year}-ageing", target_year=year, source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    t = mtlib.cdm_table(claims, v)
    assert {t[("ageing", b)]["label"] for b in ["2040-2049", "2050-2059", "2060-2069"]} == {"孤立"}
    assert t[("ageing", "2070-2079")]["label"] == "沈黙"
    pt = mtlib.cdm_table(claims, v, level="period")
    assert pt[("ageing", "2040-2100")]["label"] == "合意" and pt[("ageing", "2040-2100")]["n"] == 3
    views = mtlib.region_views(claims, "2040-2100", v)
    assert sum(views["ageing"][r]["支持"] for r in ["米国", "中国", "欧州"]) == 3


def test_cdm_labels(repo):
    v = mtlib.load_vocab(repo)
    for i, (pub, region) in enumerate([("A機関（A）", "米国"), ("B機関（B）", "中国"), ("C機関（C）", "欧州")]):
        write(repo, make_claim(id=f"s{i}-2050-ageing", source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    t = mtlib.cdm_table(claims, v)
    assert t[("ageing", "2050-2059")]["label"] == "合意"
    assert t[("ageing", "2060-2069")]["label"] == "沈黙"
    pt = mtlib.cdm_table(claims, v, level="period")
    assert pt[("ageing", "2040-2100")]["label"] == "合意"
    assert pt[("ageing", "2101-2200")]["label"] == "沈黙"

    write(repo, make_claim(id="s9-2060-no-ageing", target_year=2060, stance="反対",
                           source={"publisher": "D機関（D）", "region": "日本"}))
    claims, _ = mtlib.load_claims(repo)
    t = mtlib.cdm_table(claims, v)
    assert t[("ageing", "2050-2059")]["label"] == "合意"
    assert t[("ageing", "2060-2069")]["label"] == "孤立"
    assert mtlib.cdm_table(claims, v, level="period")[("ageing", "2040-2100")]["label"] == "分岐"


def test_cdm_weak_basis(repo):
    v = mtlib.load_vocab(repo)
    for i, (pub, region) in enumerate([("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州")]):
        write(repo, make_claim(id=f"t{i}-2050-fusion", trend_keys=["fusion"], certainty="推測", scenario_type="見立て",
                               source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("fusion", "2050-2059")]
    assert e["label"] == "合意" and e["weak_basis"] is True


def test_cdm_targets_are_not_votes(repo):
    """目標は票にしない. 見込みが無ければ見込みなしで、目標と見込みのずれに出る. v1 の規則では合意."""
    v = mtlib.load_vocab(repo)
    for i, (pub, region) in enumerate([("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州")]):
        write(repo, make_claim(id=f"g{i}-2050-fusion", trend_keys=["fusion"], certainty="計画・目標",
                               source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("fusion", "2050-2059")]
    assert e["label"] == "見込みなし" and e["n_votes"] == 0 and e["box"] is None
    assert e["goal"]["support"] == ["A", "B", "C"] and e["goal_gap"] is True
    assert e["label_v1"] == "合意"
    # 見込みが 3 発行元・2 地域で支持すれば合意になり、ずれは消える
    for i, (pub, region) in enumerate([("D（D）", "米国"), ("E（E）", "中国"), ("F（F）", "欧州")]):
        write(repo, make_claim(id=f"f{i}-2050-fusion", trend_keys=["fusion"], source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("fusion", "2050-2059")]
    assert e["label"] == "合意" and e["goal_gap"] is False


def test_cdm_range_scenarios(repo):
    """幅のシナリオは 1 つでは票にしない. 同じ発行元の 2 つ以上のシナリオが同じ向きなら 1 票、割れればシナリオしだい."""
    v = mtlib.load_vocab(repo)
    un = {"publisher": "国連（UN）", "region": "国際"}
    write(repo, make_claim(id="un-high-2150-ageing", target_year=2150, scenario_type="変種", scenario_id="high", source=un))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2101-2200")]
    assert e["label"] == "見込みなし" and e["range"]["publishers"] == ["UN"]
    write(repo, make_claim(id="un-low-2150-ageing", target_year=2150, scenario_type="変種", scenario_id="low", source=un))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2101-2200")]
    assert e["label"] == "孤立" and e["votes"]["UN"]["via"] == "シナリオの幅で一致"
    write(repo, make_claim(id="un-low-2150-ageing", target_year=2150, scenario_type="変種", scenario_id="low",
                           stance="反対", source=un))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2101-2200")]
    assert e["label"] == "見込みなし" and e["range"]["split"] is True
    # 中心の推計があれば、幅の見通しは票にならない（分岐にもしない）
    write(repo, make_claim(id="un-mid-2150-ageing", target_year=2150, source=un))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2101-2200")]
    assert e["label"] == "孤立" and e["votes"]["UN"] == {"side": "支持", "via": "見込み", "claims": ["un-mid-2150-ageing"]}
    assert e["label_v1"] == "分岐"


def test_cdm_evidence_and_agreement(repo):
    """1 人の反対で分岐でも、根拠が十分で一致が高ければ箱は確立."""
    v = mtlib.load_vocab(repo)
    pubs = [("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州"), ("D（D）", "日本"), ("E（E）", "国際")]
    for i, (pub, region) in enumerate(pubs):
        write(repo, make_claim(id=f"e{i}-2050-ageing", stance="反対" if i == 4 else "支持",
                               source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2050-2059")]
    assert e["label"] == "分岐" and e["n_votes"] == 5
    assert (e["evidence"], e["agreement"], e["share"], e["majority"], e["box"]) == ("十分", "高い", 0.8, "支持", "確立")
    write(repo, make_claim(id="e3-2050-ageing", stance="反対", source={"publisher": "D（D）", "region": "日本"}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2050-2059")]
    assert (e["agreement"], e["share"], e["box"]) == ("中程度", 0.6, "未決")
    one = mtlib.cdm_table([c for c in claims if c.id == "e0-2050-ageing"], v)[("ageing", "2050-2059")]
    assert one["agreement"] is None and one["box"] == "決め手なし"


def test_cdm_single_region(repo):
    v = mtlib.load_vocab(repo)
    for i in range(3):
        write(repo, make_claim(id=f"cn{i}-2050-ageing", source={"publisher": f"中国の機関{i}（CN{i}）", "region": "中国"}))
    claims, _ = mtlib.load_claims(repo)
    assert mtlib.cdm_table(claims, v)[("ageing", "2050-2059")]["label"] == "地域内合意"


def test_timing_dissent(repo):
    write(repo, make_claim(id="ihme-2064-peak", kind="閾値", direction="頂点", target_year=2064,
                           trend_keys=["population-peak"], source={"publisher": "IHME"}))
    write(repo, make_claim(id="un-2084-peak", kind="閾値", direction="頂点", target_year=2084,
                           trend_keys=["population-peak"], source={"publisher": "UN DESA"}))
    claims, _ = mtlib.load_claims(repo)
    t = mtlib.timing_dissent(claims)
    assert t and t[0]["spread"] == 20


def test_ipc_and_text():
    v = mtlib.load_vocab(ROOT)
    assert mtlib.ipc_to_domains(["H01M10/052"], v) == ["蓄電・電池・水素"]
    assert mtlib.ipc_to_domains(["C08G59"], v) == ["材料・化学"]
    assert "energy-store" in mtlib.text_to_functions("全固体電池の蓄電", v)


def test_forecast_and_psim(repo):
    v = mtlib.load_vocab(repo)
    for i, (pub, region) in enumerate([("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州")]):
        write(repo, make_claim(id=f"s{i}-2050-care", source={"publisher": pub, "region": region}))
    write(repo, make_claim(id="far-2150-care", target_year=2150, certainty="推測"))
    seed = {"name": "見守りロボット", "functions": ["automate-labor"], "tech_status": {"automate-labor": "空白U"}}
    claims, _ = mtlib.load_claims(repo)
    res = mtlib.forecast(claims, v, seed, mtlib.cdm_table(claims, v))
    assert res["psim"][0]["reading"].startswith("★")
    assert res["dissent"] == []

    write(repo, make_claim(id="d0-2065-no-care", target_year=2065, stance="反対", source={"publisher": "D（D）", "region": "日本"}))
    claims, _ = mtlib.load_claims(repo)
    table = mtlib.cdm_table(claims, v)
    res = mtlib.forecast(claims, v, seed, table)
    assert res["psim"][0]["reading"] == "分岐×空白U"  # 型は 21 世紀後半を通した判定で付ける
    rows = {r["bucket"]: r for r in res["rows"]}
    assert rows["2050-2059"]["n"] == 3 and rows["2060-2069"]["n"] == 1 and rows["2101-2200"]["n"] == 1
    assert res["first_bucket"] == "2050-2059"
    # 分岐は 21 世紀後半を通して拾う（支持は 2050 年代、反対は 2060 年代）
    assert [d["bucket"] for d in res["dissent"]] == ["2040-2100"]
    md = mtlib.render_forecast(res, v, table)
    assert "年代ごとの需要の見通し" in md and "| 2050年代 | 3 |" in md and "／通し分岐" in md


def test_publisher_normalize():
    assert mtlib.normalize_publisher("国連経済社会局 人口部（UN DESA）") == "UN DESA"
    assert mtlib.normalize_publisher("Goldman Sachs") == "Goldman Sachs"
    # 略称のあとの注記（掲載誌・訳者）は落とす
    assert mtlib.normalize_publisher("気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁") == "IPCC"
    assert mtlib.normalize_publisher("国際糖尿病連合（IDF）、The Lancet Diabetes & Endocrinology") == "IDF"
    # 入れ子の括弧は内側の略称
    assert mtlib.normalize_publisher("Foreman ほか（保健指標評価研究所（IHME））、The Lancet") == "IHME"
    # 共同の発行元・括弧の中の「、」はそのまま
    assert mtlib.normalize_publisher("ピュー慈善財団（The Pew Charitable Trusts）・SYSTEMIQ") == \
        "ピュー慈善財団（The Pew Charitable Trusts）・SYSTEMIQ"
    assert mtlib.normalize_publisher("国際エネルギー機関（IEA、2023）") == "IEA、2023"


def test_fix_yaml():
    text = "---\nid: x\ntitle: 世界: 人口のピーク\nneeds: [介護: 人手, 見守り]\n---\n本文\n"
    fixed = fix_yaml.fix_text(text)
    assert fixed is not None
    meta = yaml.safe_load(fixed.split("---\n")[1])
    assert meta["title"] == "世界: 人口のピーク"
    assert meta["needs"] == ["介護: 人手", "見守り"]
    src = "id: x\ntitle: 報告書: 2050 年\nscenarios:\n- id: a\n  type: 変種\n  name: 高位: 出生率 2.1\n"
    fixed = fix_yaml.fix_yaml_text(src)
    assert fixed is not None and fixed.endswith("\n")
    d = yaml.safe_load(fixed)
    assert d["title"] == "報告書: 2050 年" and d["scenarios"][0]["name"] == "高位: 出生率 2.1"
    assert fix_yaml.fix_yaml_text("id: x\n") is None


def test_retag_text():
    text = ("---\nid: x\ntrend_keys: [material-use-growth]\nstance: 支持\n"
            'trend_keys_proposed: ["new-key: 新しい流れ", "other-key: 別の流れ"]\n---\n\n本文 stance: 支持\n')
    out = retag.retag_text(text, ["new-key", "material-use-growth"], "反対")
    meta = yaml.safe_load(out.split("---\n")[1])
    assert meta["trend_keys"] == ["new-key", "material-use-growth"]
    assert meta["stance"] == "反対"
    assert meta["trend_keys_proposed"] == ["other-key: 別の流れ"]
    assert out.endswith("本文 stance: 支持\n")
    same = retag.retag_text(text, ["material-use-growth"], None)
    assert yaml.safe_load(same.split("---\n")[1])["stance"] == "支持"


def test_function_specificity():
    v = mtlib.load_vocab(ROOT)
    few = [mtlib.Claim(Path("x.md"), {"functions": ["energy-generate"]}, "") for _ in range(10)]
    assert set(mtlib.function_specificity(few, v).values()) == {1.0}
    plan = {"energy-generate": 60, "energy-store": 20, "heat-manage": 10, "space-protect": 5, "lightweight": 3}
    many = [mtlib.Claim(Path("a.md"), {"functions": [f]}, "") for f, n in plan.items() for _ in range(n)]
    spec = mtlib.function_specificity(many, v)
    assert spec["energy-generate"] == mtlib.SPECIFICITY_RANGE[0]
    assert spec["space-protect"] > 1.0
    assert spec["heat-manage"] == 1.0


def test_seed_weights_and_keys(repo):
    v = mtlib.load_vocab(repo)
    write(repo, make_claim(id="aa-2050-heat", functions=["climate-adapt", "disaster-protect", "food-produce", "water-supply"],
                           trend_keys=["climate-warming"]))
    write(repo, make_claim(id="bb-2050-plane", functions=["move-transport", "energy-efficiency"],
                           trend_keys=["mobility-transformation"]))
    claims, _ = mtlib.load_claims(repo)
    fns = mtlib.seed_functions({"functions": {"heat-manage": 1.0, "energy-efficiency": 0.2}}, v)
    assert fns["energy-efficiency"]["weight"] == 0.2
    seed = {"name": "建材", "functions": {"heat-manage": 1.0, "energy-efficiency": 0.2}, "trend_keys": ["climate-warming"]}
    res = {r["claim"].id: r for r in mtlib.score_claims(claims, v, seed)}
    assert "aa-2050-heat" in res and res["aa-2050-heat"]["keys"] == ["climate-warming"]
    assert "bb-2050-plane" not in res


def test_same_institution_aliases():
    """同じ組織の部局・会議・取り組みは、vocab/publishers.yaml で 1 つの略称にまとめる."""
    assert mtlib.normalize_publisher("欧州委員会 エネルギー総局（DG ENER）") == "EC"
    assert mtlib.normalize_publisher("欧州委員会 共同研究センター（JRC）") == "EC"
    assert mtlib.normalize_publisher("Earth4All（ローマクラブ）") == "Earth4All"
    assert mtlib.normalize_publisher("アース・フォー・オール（Earth4All）") == "Earth4All"
    assert mtlib.normalize_publisher("航空宇宙局 ジェット推進研究所（NASA JPL）") == "NASA"
    # 共同の発行と、大学の中の別々の研究班はまとめない
    assert mtlib.normalize_publisher("中国共産党中央委員会・国務院（中共中央・国务院）") == "中共中央・国务院"
    assert mtlib.normalize_publisher("北京大学（PKU）") == "PKU"
    assert mtlib.normalize_publisher("北京大学・ランセット 中国の健康な高齢化委員会（PKU-Lancet Commission）") == "PKU-Lancet Commission"


def test_alias_file_has_no_chains_and_all_used():
    """まとめ先がさらにまとめられる連鎖が無く、どの略称も見通しで使われている."""
    vocab = mtlib.load_vocab()
    claims, _ = mtlib.load_claims()
    errors, warnings = mtlib.validate(claims, vocab)
    assert not [m for m in errors if "publishers.yaml" in m]
    assert not [m for m in warnings if "publishers.yaml" in m]



def test_hierarchy_vocab_is_valid():
    """本物の語彙の木: 形が正しく、サブシナリオはどれも 1 つ以上のメインに入る."""
    assert mtlib.validate_hierarchy(V) == []
    mains = mtlib.main_keys(V)
    assert len(mains) >= 10
    for k in V["trend_keys"]:
        if k not in mains:
            assert mtlib.mains_of(V, k), k
    assert mtlib.mains_of(V, mains[0]) == [{"main": mains[0], "role": "メイン"}]
    roles = mtlib.mains_of(V, V["trend_keys"][mains[0]]["parts"][0])
    assert roles[0] == {"main": mains[0], "role": "構成"}


def test_validate_hierarchy_errors():
    v = {"trend_keys": {
        "m1": {"key": "m1", "level": "main", "statement": "行き先", "parts": ["a", "zz", "m2"], "related": ["a"]},
        "m2": {"key": "m2", "level": "main", "statement": "行き先 2", "parts": []},
        "a": {"key": "a", "statement": "部品 a"},
        "b": {"key": "b", "statement": "どこにも入らない", "parts": ["a"]},
        "c": {"key": "c", "level": "sub", "statement": "level の誤り"},
    }}
    errs = "\n".join(mtlib.validate_hierarchy(v))
    assert "zz が語彙にありません" in errs
    assert "メインの m2 は入れません" in errs
    assert "parts と related の両方" in errs
    assert "m2: メインには parts" in errs
    assert "b: parts・related はメイン" in errs
    assert "c: level に書けるのは main だけ" in errs
    assert "b: どのメインの parts にも" in errs
    # 木を使わない語彙（メインが無い）は、木の形を検査しない
    assert mtlib.validate_hierarchy({"trend_keys": {"a": {"key": "a", "statement": "x"}}}) == []


def test_main_rollup_bottleneck(repo):
    """部品がそろう年代は、合意にいちばん遅く達する部品が決める. 合意の無い部品があれば決まらない."""
    v = mtlib.load_vocab(repo)
    m = "long-life-society"
    parts = v["trend_keys"][m]["parts"]
    assert len(parts) == 3
    pubs = [("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州")]

    def put(key: str, year: int) -> None:
        for i, (pub, region) in enumerate(pubs):
            write(repo, make_claim(id=f"{key}-{i}-{year}", target_year=year, trend_keys=[key],
                                   source={"publisher": pub, "region": region}))

    put(parts[0], 2045)
    put(parts[1], 2055)
    claims, _ = mtlib.load_claims(repo)
    ru = mtlib.main_rollup(claims, v)[m]
    assert ru["aligned_bucket"] is None
    assert [b["key"] for b in ru["bottleneck"]] == [parts[2]]
    assert ru["bottleneck"][0]["reason"] == "発行元が足りず、合意に達しない"

    put(parts[2], 2065)
    claims, _ = mtlib.load_claims(repo)
    ru = mtlib.main_rollup(claims, v)[m]
    first = {p["key"]: p["first_consensus"] for p in ru["parts"]}
    assert first == {parts[0]: "2040-2049", parts[1]: "2050-2059", parts[2]: "2060-2069"}
    assert ru["aligned_bucket"] == "2060-2069" and ru["aligned_period"] == "2040-2100"
    assert ru["bottleneck"] == [{"key": parts[2], "reason": "合意にいちばん遅く達する"}]
    assert {g["key"] for g in ru["gaps"]} == set(parts)  # どれも 3 件で 5 件に足りない
    rec = mtlib.claim_record(claims[0], vocab=v)
    assert m in rec["main_trends"]


def test_main_rollup_reason_split(repo):
    """合意に達しない理由は、発行元の間の割れと、同じ発行元のシナリオの違いを分けて書く."""
    v = mtlib.load_vocab(repo)
    m = "long-life-society"
    parts = v["trend_keys"][m]["parts"]
    for key, year in ((parts[0], 2045), (parts[1], 2055)):
        for i, (pub, region) in enumerate([("A（A）", "米国"), ("B（B）", "中国"), ("C（C）", "欧州")]):
            write(repo, make_claim(id=f"{key}-{i}-{year}", target_year=year, trend_keys=[key],
                                   source={"publisher": pub, "region": region}))
    for i, pub in enumerate(["D（D）", "E（E）"]):
        write(repo, make_claim(id=f"{parts[2]}-s{i}", target_year=2065, trend_keys=[parts[2]],
                               source={"publisher": pub, "region": "米国"}))
    write(repo, make_claim(id=f"{parts[2]}-o", target_year=2066, trend_keys=[parts[2]], stance="反対",
                           source={"publisher": "F（F）", "region": "中国"}))
    claims, _ = mtlib.load_claims(repo)
    ru = mtlib.main_rollup(claims, v)[m]
    split = "発行元の間で見方が割れ、合意に達しない"
    assert ru["bottleneck"] == [{"key": parts[2], "reason": split}]
    assert split in next(g["reasons"] for g in ru["gaps"] if g["key"] == parts[2])

    # 反対が支持と同じ発行元の別のシナリオなら、発行元どうしは割れていない
    write(repo, make_claim(id=f"{parts[2]}-o", target_year=2066, trend_keys=[parts[2]], stance="反対",
                           source={"publisher": "D（D）", "region": "米国"}))
    claims, _ = mtlib.load_claims(repo)
    ru = mtlib.main_rollup(claims, v)[m]
    assert ru["bottleneck"] == [{"key": parts[2], "reason": "同じ発行元の中で向きが分かれ、合意に達しない"}]


def _json_ready(x):
    """YAML の日付を文字列にして、JSON の形にそろえる."""
    return json.loads(json.dumps(x, ensure_ascii=False, default=str))


def test_json_schemas_accept_the_data():
    """出典と見通しの全件が、vocab から作った JSON Schema に合う. 古い形（source の埋め込み）は弾く."""
    jsonschema = pytest.importorskip("jsonschema")
    v = mtlib.load_vocab(ROOT)
    claims, perr = mtlib.load_claims(ROOT)
    sources, serr = mtlib.load_sources(ROOT)
    assert perr == [] and serr == []
    cv = jsonschema.Draft202012Validator(mtlib.claim_json_schema(v))
    sv = jsonschema.Draft202012Validator(mtlib.source_json_schema(v))
    bad = [f"{c.id}: {e.message}" for c in claims for e in cv.iter_errors(_json_ready(c.meta))]
    bad += [f"{sid}: {e.message}" for sid, s in sources.items()
            for e in sv.iter_errors(_json_ready({k: x for k, x in s.items() if not k.startswith("_")}))]
    assert bad == []
    old = _json_ready(dict(next(iter(claims)).meta, source={"title": "x"}))
    assert not cv.is_valid(old)
    # 生成して置いてある schema/ が、いまの vocab から作ったものと同じ
    for name, sch in (("claim", mtlib.claim_json_schema(v)), ("source", mtlib.source_json_schema(v))):
        assert json.loads((ROOT / "schema" / f"{name}.schema.json").read_text(encoding="utf-8")) == sch


def test_datapackage_matches_dist():
    """datapackage.json の表の列が dist/ の CSV の見出しと同じで、主キーは重ならず、外部キーは指し先がある."""
    import csv
    v = mtlib.load_vocab(ROOT)
    pkg = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    assert pkg == mtlib.datapackage(v)
    assert pkg["name"] == "megatrend-db" and pkg["licenses"][0]["name"] == "CC-BY-4.0"
    tables = {}
    for r in pkg["resources"]:
        path = ROOT / r["path"]
        assert path.exists(), r["path"]
        if r["format"] != "csv":
            continue
        with path.open(encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
        names = [x["name"] for x in r["schema"]["fields"]]
        with path.open(encoding="utf-8-sig", newline="") as f:
            assert next(csv.reader(f)) == names, r["path"]
        tables[r["name"]] = (r, rows)
    for name, (r, rows) in tables.items():
        pk = r["schema"].get("primaryKey")
        if pk:
            keys = [tuple(row[k] for k in pk) for row in rows]
            assert len(keys) == len(set(keys)), name
        for fk in r["schema"].get("foreignKeys", []):
            ref_r, ref_rows = tables[fk["reference"]["resource"]]
            have = {tuple(row[k] for k in fk["reference"]["fields"]) for row in ref_rows}
            missing = [row for row in rows if tuple(row[k] for k in fk["fields"]) not in have]
            assert missing == [], (name, fk)
        for fdef in r["schema"]["fields"]:
            if fdef["type"] in ("integer", "number"):
                cast = int if fdef["type"] == "integer" else float
                for row in rows:
                    if row[fdef["name"]] != "":
                        cast(row[fdef["name"]])
            if fdef["type"] == "boolean":
                assert {row[fdef["name"]] for row in rows} <= {"", "True", "False"}, (name, fdef["name"])
