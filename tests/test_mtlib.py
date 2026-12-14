"""mtlib・fix_yaml のテスト. 本物の vocab と、仮の見通しを使う."""
from __future__ import annotations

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


def make_claim(**over):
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
    assert "scenario" in text


def test_publisher_note_warning(repo):
    write(repo, make_claim(source={"publisher": "テスト機関（TA）。報道は新聞"}))
    v = mtlib.load_vocab(repo)
    claims, _ = mtlib.load_claims(repo)
    errors, warnings = mtlib.validate(claims, v, repo)
    assert errors == []
    assert any("source.publisher に注記があります" in x for x in warnings)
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
    # 同じ発行元の中位（支持）と高位（反対）だけなら、分岐だが発行元どうしは割れていない
    write(repo, make_claim(id="insee-mid-2070-ageing", target_year=2070, source={"publisher": "フランス国立統計経済研究所（INSEE）"}))
    write(repo, make_claim(id="insee-high-2070-ageing", target_year=2070, stance="反対",
                           source={"publisher": "フランス国立統計経済研究所（INSEE）"}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("ageing", "2070-2079")]
    assert e["label"] == "分岐" and e["within_source"] is True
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
        write(repo, make_claim(id=f"t{i}-2050-fusion", trend_keys=["fusion"], certainty="計画・目標",
                               source={"publisher": pub, "region": region}))
    claims, _ = mtlib.load_claims(repo)
    e = mtlib.cdm_table(claims, v)[("fusion", "2050-2059")]
    assert e["label"] == "合意" and e["weak_basis"] is True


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
    assert ru["bottleneck"] == [{"key": parts[2], "reason": "同じ発行元のシナリオで向きが分かれ、合意に達しない"}]
