#!/usr/bin/env python3
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6", "mcp>=2.3,<3"]
# ///
"""メガトレンド・データベースの MCP サーバー（stdio）.

Claude Code や Claude Desktop から、2040〜3000 年の見通しを探し、いまの技術・シーズ・ニーズと突き合わせる。
サーバーは Claude の側が起動する（登録のしかたは README の「MCP で使う」）。手で確かめるときは:

    .venv/bin/python scripts/mcp_server.py --check

見通しや語彙のファイルが変わると（git pull や見通しの追加）、次の呼び出しで読み直す。
"""
from __future__ import annotations

import argparse
import difflib
import importlib.metadata
import sys
from collections import Counter
from pathlib import Path
from typing import Any

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mtlib  # noqa: E402

ROOT = mtlib.ROOT
NAME = "megatrend-db"
REPO_URL = "https://github.com/muu4649/megatrend-db"
MAX_LIMIT = 100
MAX_CHARS = 20000

INSTRUCTIONS = (
    "メガトレンド・データベースは、米国・中国・欧州・国際機関・日本などの公開資料から集めた、2040〜3000 年の未来の見通しです。"
    "1 件は「1 つの出典が述べる 1 つの見通し」で、年代は 2080 年までを 10 年ごと、その先を 100 年ごとに分けています。"
    "見通しごとに、確度（根拠の強さ）、流れの見出しへの立場（支持・反対・条件付き）、要求機能が付いています。"
    "流れの見出しは 2 段で、メインのメガトレンド（行き先）の下に、行き先を形づくる部品（構成）と関連のサブシナリオがあります。"
    "メインに届く時期の目安（部品がそろう年代）は、部品のすべてが合意に達する年代で、いちばん遅い部品（ボトルネック）が決めます。"
    "使い方: mt_overview で全体を見る → mt_tree でメインと部品の木を見る → "
    "いまの技術・シーズ・ニーズから mt_match（自由文・要求機能・特許分類）か "
    "mt_forecast（シーズの記述から年代ごとの報告）で結びつく見通しを引く → 使う見通しは mt_get_claim で全文を読む → "
    "mt_cdm で流れごとの合意・分岐を確かめる。条件で探すときは mt_search、key は mt_vocab で確かめる。"
    "読み方: 確度の重みと得点は根拠の強さで、起こる確率ではありません。合意は差がつかない前提で、判断に効くのは分岐と、"
    "合意なのに技術が空いているところです。要求機能と「技術・事業への含意」は収集した担当の推論で、出典の主張ではありません。"
    "答えには見通しの id と出典（発行元・URL）を付け、数値と前提は出典で確かめるよう添えてください。"
)

try:  # SDK があれば、入力の誤りを「予想した失敗」として、文言ごと Claude に返す
    from mcp.server.mcpserver.exceptions import ToolError as _ToolError
except ImportError:  # SDK が無くても、道具の関数と --check は動く
    class _ToolError(Exception):  # type: ignore[no-redef]
        pass


class InputError(_ToolError, ValueError):
    """道具に渡された値の誤り. MCP では is_error の結果として、この文言が Claude に届く."""


_STATE: dict[str, Any] = {}


# ---------------------------------------------------------------------------
# 読み込み（ファイルが変わったら読み直す）
# ---------------------------------------------------------------------------
def _signature() -> tuple[int, int, int]:
    """見通しと語彙のファイルの数と更新時刻."""
    files = list(mtlib.claim_paths(ROOT)) + sorted((ROOT / "vocab").glob("*.yaml"))
    times = []
    for f in files:
        try:
            times.append(f.stat().st_mtime_ns)
        except FileNotFoundError:
            continue
    return len(times), max(times, default=0), sum(times)


def _db() -> dict[str, Any]:
    """語彙・見通し・判定の表を返す. 前に読んだときからファイルが変わっていれば読み直す."""
    sig = _signature()
    if _STATE.get("sig") != sig or _STATE.get("root") != ROOT:
        vocab = mtlib.load_vocab(ROOT)
        claims, errors = mtlib.load_claims(ROOT)
        _STATE.clear()
        _STATE.update(
            sig=sig,
            root=ROOT,
            vocab=vocab,
            claims=claims,
            errors=errors,
            by_id={c.id: c for c in claims},
            table=mtlib.cdm_table(claims, vocab),
            ptable=mtlib.cdm_table(claims, vocab, level="period"),
        )
        _STATE["rollup"] = mtlib.main_rollup(claims, vocab, _STATE["table"], _STATE["ptable"])
    return _STATE


def _seed_examples() -> list[str]:
    return [p.stem for p in sorted((ROOT / "examples" / "seeds").glob("*.yaml"))]


def _limit(value: Any, default: int) -> int:
    try:
        n = int(value)
    except (TypeError, ValueError):
        return default
    return max(1, min(n, MAX_LIMIT))


def _label(entry: dict[str, Any] | None) -> str | None:
    return mtlib._label_text(entry) if entry else None


def _bucket_filter(db: dict[str, Any], key: str) -> set[str] | None:
    """年代か時代の key を、入る年代の集合にする. 空なら絞らない."""
    if not key:
        return None
    allowed = set(mtlib.buckets_in(db["vocab"], key))
    if not allowed:
        raise InputError(
            f"年代が見つかりません: {key}。年代の key は {', '.join(mtlib.bucket_keys(db['vocab']))}、"
            f"時代の key は {', '.join(mtlib.period_keys(db['vocab']))}"
        )
    return allowed


def _summary(c: mtlib.Claim, db: dict[str, Any]) -> dict[str, Any]:
    """一覧に返す 1 件の要約. 全文は mt_get_claim で読む."""
    pk = c.primary_key
    period = mtlib.period_of(db["vocab"], c.bucket)
    return mtlib._plain({
        "id": c.id,
        "title": c.meta.get("title"),
        "target_year": c.year,
        "bucket": c.bucket,
        "certainty": c.certainty,
        "stance": c.stance,
        "trend_keys": list(c.meta.get("trend_keys") or []),
        "main_trends": mtlib.mains_of(db["vocab"], pk),
        "cdm": _label(db["table"].get((pk, c.bucket))) if pk else None,
        "cdm_period": _label(db["ptable"].get((pk, period))) if pk else None,
        "publisher": c.source.get("publisher"),
        "region": c.region,
        "source_title": c.source.get("title"),
        "source_year": c.source.get("year"),
        "url": c.source.get("url"),
        "verification": c.meta.get("verification"),
    })


def _when(vocab: dict[str, Any], key: str | None) -> dict[str, str] | None:
    return {"key": key, "label": mtlib.bucket_label(vocab, key)} if key else None


def _main_brief(ru: dict[str, Any], vocab: dict[str, Any]) -> dict[str, Any]:
    """メイン 1 つの要約（一覧用）."""
    return {
        "key": ru["key"],
        "statement": ru["statement"],
        "domain": ru["domain"],
        "parts": [p["key"] for p in ru["parts"]],
        "related_n": len(ru["related"]),
        "claims_direct": ru["direct"]["claims"],
        "claims_parts": ru["claims_parts"],
        "claims_related": ru["claims_related"],
        "aligned_bucket": _when(vocab, ru["aligned_bucket"]),
        "aligned_period": _when(vocab, ru["aligned_period"]),
        "bottleneck": ru["bottleneck"],
        "contested": ru["contested"],
        "gaps_n": len(ru["gaps"]),
    }


def _part_detail(p: dict[str, Any], vocab: dict[str, Any]) -> dict[str, Any]:
    """部品か関連のサブシナリオ 1 つの詳細."""
    return {
        "key": p["key"],
        "statement": p["statement"],
        "claims": p["claims"],
        "claims_any": p["claims_any"],
        "publishers": p["publishers"],
        "regions": p["regions"],
        "missing_regions": p["missing_regions"],
        "first_consensus": _when(vocab, p["first_consensus"]),
        "first_consensus_period": _when(vocab, p["first_consensus_period"]),
        "split_periods": p["split_periods"],
        "reverse_periods": p["reverse_periods"],
        "cdm_by_bucket": p["buckets"],
        "cdm_by_period": p["periods"],
    }


def _main_hits(scored: list[dict[str, Any]], db: dict[str, Any], top: int = 5) -> list[dict[str, Any]]:
    """合う見通しを、最初の流れの見出しが属するメインごとに数える."""
    vocab = db["vocab"]
    hits: dict[str, Counter] = {}
    for r in scored:
        for mm in mtlib.mains_of(vocab, r["claim"].primary_key):
            hits.setdefault(mm["main"], Counter())[mm["role"]] += 1
    rows = []
    for m, cnt in hits.items():
        ru = db["rollup"].get(m)
        if not ru:
            continue
        rows.append({"main": m, "statement": ru["statement"], "hits": dict(cnt),
                     "aligned_bucket": _when(vocab, ru["aligned_bucket"]), "bottleneck": ru["bottleneck"]})
    rows.sort(key=lambda x: (-(x["hits"].get("メイン", 0) + x["hits"].get("構成", 0)), -sum(x["hits"].values()), x["main"]))
    return rows[:top]


# ---------------------------------------------------------------------------
# 道具
# ---------------------------------------------------------------------------
def mt_overview() -> dict[str, Any]:
    """全体の件数（年代・地域・確度）、流れごとの合意・分岐の判定の数、シーズの例、使い方の順番を返す. 最初に呼ぶ."""
    db = _db()
    vocab, claims = db["vocab"], db["claims"]
    per_bucket = Counter(c.bucket for c in claims)
    per_cert = Counter(c.certainty for c in claims)

    def labels(table: dict[tuple[str, str], dict[str, Any]]) -> dict[str, int]:
        cnt = Counter(e["label"] for e in table.values())
        out = {k: cnt.get(k, 0) for k in mtlib.CDM_LABELS}
        out["分岐†（同じ発行元の中だけの分岐）"] = sum(1 for e in table.values() if e.get("within_source"))
        return out

    return mtlib._plain({
        "claims": len(claims),
        "publishers": len({c.publisher for c in claims}),
        "unreadable_files": len(db["errors"]),
        "buckets": [
            {"bucket": b, "label": mtlib.bucket_label(vocab, b), "period": mtlib.period_of(vocab, b),
             "claims": per_bucket.get(b, 0)}
            for b in mtlib.bucket_keys(vocab)
        ],
        "regions": dict(Counter(c.region for c in claims).most_common()),
        "certainty": {k: {"claims": per_cert.get(k, 0), "weight": v.get("weight")}
                      for k, v in vocab["certainty"].items()},
        "cdm_by_bucket": labels(db["table"]),
        "cdm_by_period": labels(db["ptable"]),
        "trend_keys": len(vocab["trend_keys"]),
        "main_trends": [_main_brief(ru, vocab) for ru in db["rollup"].values()],
        "functions": len(vocab["functions"]),
        "seed_examples": _seed_examples(),
        "next_steps": [
            "mt_tree() で、メインのメガトレンド（行き先）と部品のサブシナリオの木を見る（main=… で 1 つを詳しく）",
            "mt_match(text=…, functions=[…], ipc=[…]) で、技術・シーズ・ニーズに結びつく見通しを引く",
            "mt_forecast(seed={…}) か mt_forecast(example=…) で、年代ごとの報告を作る",
            "mt_get_claim(claim_id=…) で、使う見通しの全文を読む",
            "mt_cdm(trend_key=…) で、流れの合意・分岐を年代ごとに見る",
            "mt_vocab() で、流れの見出し・要求機能・年代・確度・技術分野の key を確かめる",
        ],
    })


VOCAB_KINDS = ("trend_keys", "functions", "buckets", "certainty", "tech_domains")


def mt_vocab(kind: str = "all") -> dict[str, Any]:
    """語彙（key の一覧）を返す. kind は all・trend_keys・functions・buckets・certainty・tech_domains のどれか.

    trend_keys は流れの見出し（statement は主流の見方の一文、timing_event は 1 つの出来事を表すもの。
    level が main の見出しはメインのメガトレンド（行き先）で、parts に部品、related に関連のサブシナリオを持つ。
    level が sub の見出しはサブシナリオで、main_trends にそれを含むメインと役割がある）、
    functions は要求機能、buckets は年代と時代、certainty は確度と重み、
    tech_domains は技術分野と、その分野に当たる特許分類（IPC）の先頭。claims は見通しの件数。
    """
    db = _db()
    vocab = db["vocab"]
    kinds = VOCAB_KINDS if kind in ("", "all") else (kind,)
    unknown = [k for k in kinds if k not in VOCAB_KINDS]
    if unknown:
        raise InputError(f"kind が分かりません: {', '.join(unknown)}（all・{'・'.join(VOCAB_KINDS)}）")
    out: dict[str, Any] = {}
    if "trend_keys" in kinds:
        cnt = Counter(k for c in db["claims"] for k in (c.meta.get("trend_keys") or []))
        rows = []
        for k, t in vocab["trend_keys"].items():
            row = {"key": k, "level": "main" if mtlib.is_main(vocab, k) else "sub", "domain": t.get("domain"),
                   "statement": t.get("statement"), "timing_event": bool(t.get("timing_event")), "claims": cnt.get(k, 0)}
            if row["level"] == "main":
                row["parts"] = list(t.get("parts") or [])
                row["related"] = list(t.get("related") or [])
            else:
                row["main_trends"] = mtlib.mains_of(vocab, k)
            rows.append(row)
        out["trend_keys"] = rows
    if "functions" in kinds:
        cnt = Counter(f for c in db["claims"] for f in c.functions)
        out["functions"] = [
            {"key": k, "label": f.get("label"), "group": f.get("group"), "claims": cnt.get(k, 0)}
            for k, f in vocab["functions"].items()
        ]
    if "buckets" in kinds:
        out["buckets"] = [
            {"key": b["key"], "label": b["label"], "from": b["from"], "to": b["to"],
             "period": mtlib.period_of(vocab, b["key"])}
            for b in vocab["buckets"]
        ]
        out["periods"] = [{"key": p["key"], "label": p.get("label")} for p in vocab.get("periods", [])]
    if "certainty" in kinds:
        out["certainty"] = [
            {"key": k, "weight": c.get("weight"), "definition": c.get("definition")}
            for k, c in vocab["certainty"].items()
        ]
    if "tech_domains" in kinds:
        out["tech_domains"] = [
            {"key": k, "ipc": d.get("ipc", []), "functions": d.get("functions", [])}
            for k, d in vocab["tech_domains"].items()
        ]
    return mtlib._plain(out)


def mt_search(query: str = "", bucket: str = "", region: str = "", trend_key: str = "",
              function: str = "", certainty: str = "", stance: str = "", publisher: str = "",
              year_from: int | None = None, year_to: int | None = None, limit: int = 20) -> dict[str, Any]:
    """見通しを条件で探す. 返すのは要約（題・年・確度・立場・判定・発行元・URL）だけで、全文は mt_get_claim で読む.

    query: 題・本文・出典の名前・発行元に、空白で区切った語がすべて含まれるもの（英字の大文字と小文字は区別しない）
    bucket: 年代の key（例 2060-2069）か時代の key（例 2040-2100 は 21 世紀後半のすべての 10 年）
    region: 出典の地域（米国・中国・欧州・日本・国際・その他）
    trend_key・function: 流れの見出し・要求機能の key（mt_vocab）。trend_key は 2 つ目以降の見出しにも当たる
    certainty: 確度（確定・準確定・モデル予測・専門家予測・計画・目標・シナリオ・推測）
    stance: 支持・反対・条件付き
    publisher: 発行元の名前の一部
    year_from・year_to: 見通しの年の範囲
    結果は年の順。total は条件に合う件数、shown は返した件数（limit は最大 100）。
    """
    db = _db()
    allowed = _bucket_filter(db, bucket)
    terms = [t.lower() for t in query.split() if t]
    hits: list[mtlib.Claim] = []
    for c in db["claims"]:
        if allowed is not None and c.bucket not in allowed:
            continue
        if region and c.region != region:
            continue
        if trend_key and trend_key not in (c.meta.get("trend_keys") or []):
            continue
        if function and function not in c.functions:
            continue
        if certainty and c.certainty != certainty:
            continue
        if stance and c.stance != stance:
            continue
        if publisher and publisher.lower() not in str(c.source.get("publisher", "")).lower():
            continue
        if year_from is not None and c.year < int(year_from):
            continue
        if year_to is not None and c.year > int(year_to):
            continue
        if terms:
            hay = " ".join(str(x) for x in (c.meta.get("title"), c.meta.get("title_en"), c.body,
                                            c.source.get("title"), c.source.get("publisher"))).lower()
            if not all(t in hay for t in terms):
                continue
        hits.append(c)
    hits.sort(key=lambda c: (c.year, c.id))
    n = _limit(limit, 20)
    return {"total": len(hits), "shown": min(n, len(hits)), "claims": [_summary(c, db) for c in hits[:n]]}


def mt_get_claim(claim_id: str) -> str:
    """見通し 1 件の全文を返す（front matter と、見通し・根拠と前提・技術・事業への含意の本文）. 答えに使う前に読む."""
    db = _db()
    c = db["by_id"].get(claim_id.strip())
    if c is None:
        near = difflib.get_close_matches(claim_id.strip(), list(db["by_id"]), n=5, cutoff=0.5)
        hint = f"。近い id: {', '.join(near)}" if near else "。mt_search で探してください"
        raise InputError(f"見通しが見つかりません: {claim_id}{hint}")
    rel = c.path.relative_to(ROOT).as_posix()
    return f"<!-- {rel} -->\n" + c.path.read_text(encoding="utf-8")


def mt_match(text: str = "", functions: list[str] | None = None, ipc: list[str] | None = None,
             tech_domains: list[str] | None = None, trend_keys: list[str] | None = None,
             bucket: str = "", region: str = "", certainty: list[str] | None = None,
             top: int = 20) -> dict[str, Any]:
    """いまの技術・シーズ・ニーズから、結びつく見通しを得点の順に返す.

    text: 技術・シーズ・ニーズの説明（自由文。語から要求機能を当てる）
    functions: 要求機能の key（mt_vocab の functions）
    ipc: 特許分類（IPC・CPC）の先頭（例 H01M10、C08G59）。技術分野を経て要求機能に変える
    tech_domains: 技術分野の key
    trend_keys: 関係する流れの見出しの key。その流れの見通しも突き合わせに入る
    bucket・region・certainty: 年代（または時代）・出典の地域・確度（リスト）で絞る
    得点は「シーズとの関係の強さ × 根拠の強さ」で、起こる確率ではない。functions_used は突き合わせに使った要求機能と重み。
    """
    db = _db()
    vocab = db["vocab"]
    seed = {"name": text, "description": text, "functions": list(functions or []), "ipc": list(ipc or []),
            "tech_domains": list(tech_domains or []), "trend_keys": list(trend_keys or [])}
    if not (text.strip() or seed["functions"] or seed["ipc"] or seed["tech_domains"] or seed["trend_keys"]):
        raise InputError("text・functions・ipc・tech_domains・trend_keys のどれかを指定してください")
    unknown = {
        "functions": [f for f in seed["functions"] if f not in vocab["functions"]],
        "tech_domains": [d for d in seed["tech_domains"] if d not in vocab["tech_domains"]],
        "trend_keys": [k for k in seed["trend_keys"] if k not in vocab["trend_keys"]],
    }
    allowed = _bucket_filter(db, bucket)
    fns = mtlib.seed_functions(seed, vocab)
    scored = mtlib.score_claims(db["claims"], vocab, seed, fns)
    if allowed is not None:
        scored = [r for r in scored if r["claim"].bucket in allowed]
    if region:
        scored = [r for r in scored if r["claim"].region == region]
    if certainty:
        keep = set(certainty)
        scored = [r for r in scored if r["claim"].certainty in keep]
    n = _limit(top, 20)
    out: dict[str, Any] = {
        "functions_used": [
            {"key": k, "label": vocab["functions"][k].get("label"), "weight": d["weight"], "reasons": d["reasons"]}
            for k, d in sorted(fns.items(), key=lambda x: -x[1]["weight"])
        ],
        "total": len(scored),
        "shown": min(n, len(scored)),
        "claims": [
            dict(_summary(r["claim"], db), score=round(float(r["score"]), 3),
                 matched_functions=list(r.get("matched") or []), matched_trend_keys=list(r.get("keys") or []))
            for r in scored[:n]
        ],
    }
    out["main_trends"] = _main_hits(scored, db)
    if any(unknown.values()):
        out["unknown_keys"] = {k: v for k, v in unknown.items() if v}
    if not fns and not seed["trend_keys"]:
        out["note"] = "要求機能が当たりませんでした。functions か ipc を指定すると絞れます（mt_vocab の functions・tech_domains）"
    return out


def mt_forecast(seed: dict[str, Any] | None = None, example: str = "", top: int = 5) -> str:
    """シーズの記述から、年代ごとの報告を Markdown で返す（需要の得点・上位の見通し・分岐・時期の分岐・地域の見方・技術の状態との組み合わせ）.

    seed の項目: name、description、needs（リスト）、functions（要求機能の key のリスト、または {key: 重み}）、
    ipc（特許分類の先頭のリスト）、tech_domains、trend_keys（関係する流れの見出し）、
    tech_status（{要求機能の key: 定着／単発／空白U／空白IK／不明}。手元の特許の分析から入れる。無ければ省く）。
    example にシーズの例の名前（mt_overview の seed_examples）を入れると、その例で作る。
    top は年代ごとに並べる見通しの数（1〜20）。報告が長すぎるときは小さくする。
    """
    db = _db()
    if example:
        names = _seed_examples()
        if example not in names:
            raise InputError(f"シーズの例が見つかりません: {example}（{', '.join(names)}）")
        seed = yaml.safe_load((ROOT / "examples" / "seeds" / f"{example}.yaml").read_text(encoding="utf-8"))
    if not isinstance(seed, dict) or not seed:
        raise InputError("seed（シーズの記述）か example（シーズの例の名前）を指定してください")
    seed = dict(seed)
    seed.setdefault("name", "（名前のないシーズ）")
    n = max(1, min(int(top), 20))
    result = mtlib.forecast(db["claims"], db["vocab"], seed, db["table"], top=n)
    md = mtlib.render_forecast(result, db["vocab"], db["table"])
    if len(md) > MAX_CHARS:
        md = md[:MAX_CHARS] + f"\n\n<!-- ここで切りました（全 {len(md)} 字）。top を小さくして呼び直してください -->"
    return md


def mt_cdm(trend_key: str = "", label: str = "", bucket: str = "", level: str = "bucket",
           include_within_source: bool = True, limit: int = 50) -> dict[str, Any]:
    """流れの見出し×年代ごとの判定（合意・地域内合意・逆の合意・分岐・孤立・沈黙）を返す.

    trend_key: 流れの見出しの key。指定すると、その流れの年代ごとの判定と、判定のもとになった見通しの id を返す
    label: 判定で絞る（例 分岐）
    bucket: 年代か時代の key で絞る
    level: bucket（2080 年までは 10 年ごと）か period（21 世紀後半をまとめた通し）
    include_within_source: false にすると、反対がどれも支持と同じ発行元の別のシナリオである分岐（分岐†）を除く
    合意は異なる発行元 3 つ以上・地域 2 つ以上の支持、分岐は支持と反対の両方があるもの、沈黙は前後の年代にあってその年代に無いもの。
    記号の * は根拠が目標・シナリオ・推測だけの合意、† は同じ発行元の中だけの分岐。
    """
    db = _db()
    vocab = db["vocab"]
    if level not in ("bucket", "period"):
        raise InputError(f"level は bucket か period です: {level}")
    if trend_key and trend_key not in vocab["trend_keys"]:
        near = difflib.get_close_matches(trend_key, list(vocab["trend_keys"]), n=5, cutoff=0.5)
        hint = f"。近い key: {', '.join(near)}" if near else "。mt_vocab(kind=\"trend_keys\") で確かめてください"
        raise InputError(f"流れの見出しが見つかりません: {trend_key}{hint}")
    if label and label not in mtlib.CDM_LABELS:
        raise InputError(f"判定が分かりません: {label}（{'・'.join(mtlib.CDM_LABELS)}）")
    table = db["table"] if level == "bucket" else db["ptable"]
    order = mtlib.bucket_keys(vocab) if level == "bucket" else mtlib.period_keys(vocab)
    allowed: set[str] | None = None
    if bucket:
        allowed = set(mtlib.buckets_in(vocab, bucket)) if level == "bucket" else {mtlib.period_of(vocab, bucket)}
        if not (allowed & set(order)):
            raise InputError(f"年代が見つかりません: {bucket}（{', '.join(order)}）")
    rows: list[dict[str, Any]] = []
    for (tk, b), e in table.items():
        if trend_key and tk != trend_key:
            continue
        if label and e["label"] != label:
            continue
        if allowed is not None and b not in allowed:
            continue
        if not include_within_source and e.get("within_source"):
            continue
        row: dict[str, Any] = {"trend_key": tk, "bucket": b, "label": mtlib._label_text(e), "claims_n": e["n"],
                               "support": e["support"], "oppose": e["oppose"], "regions": e["regions"]}
        if trend_key:
            row["claims"] = e["claims"]
        else:
            row["statement"] = vocab["trend_keys"].get(tk, {}).get("statement")
        rows.append(row)
    idx = {b: i for i, b in enumerate(order)}
    rows.sort(key=lambda r: (r["trend_key"], idx.get(r["bucket"], len(order))))
    n = _limit(limit, 50)
    out: dict[str, Any] = {"level": level, "total": len(rows), "shown": min(n, len(rows)), "rows": rows[:n]}
    if trend_key:
        out["statement"] = vocab["trend_keys"][trend_key].get("statement")
        if mtlib.is_main(vocab, trend_key):
            out["key_level"] = "main"
            out["parts"] = list(vocab["trend_keys"][trend_key].get("parts") or [])
            out["note"] = "メインの行は、行き先そのものを述べる見通しの判定。部品ごとの判定と部品がそろう年代は mt_tree(main=…) で見る"
        else:
            out["key_level"] = "sub"
            out["main_trends"] = mtlib.mains_of(vocab, trend_key)
    return out


def mt_tree(main: str = "", gaps_only: bool = False) -> dict[str, Any]:
    """メインのメガトレンド（行き先）と、それを形づくる部品のサブシナリオの木を返す.

    main を省くと、メインの一覧（部品・見通しの件数・部品がそろう年代・ボトルネック・見方が割れる部品）を返す。
    main にメインの key を渡すと、部品（構成）と関連のサブシナリオごとに、見通しの件数・出典の地域・
    欠けている地域・最初に合意した年代・年代と時代ごとの判定・分岐を返す。
    サブシナリオの key を渡すと、それを含むメインと役割（構成か関連）を返す。
    部品がそろう年代（aligned_bucket）は、部品のすべてが合意（発行元 3 つ以上・地域 2 つ以上の支持）に達する年代で、
    合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば null。
    bottleneck の reason は、合意に達しない理由を、発行元が足りない（集め足せば埋まりうる）か、
    発行元の間で見方が割れている（発行元を足しても合意にならない）かに分けて書く。どちらも、行き先が来ない証拠ではない。
    gaps_only: true にすると、集め足す候補（見通しが 5 件未満、米国・中国・欧州の出典が欠ける、合意に達しない部品）を返す。
    """
    db = _db()
    vocab, rollup = db["vocab"], db["rollup"]
    if gaps_only:
        seen: dict[str, dict[str, Any]] = {}
        for m, ru in rollup.items():
            if main and m != main:
                continue
            for g in ru["gaps"]:
                if g["key"] in seen:
                    seen[g["key"]]["main_trends"].append(m)
                    continue
                p = next(x for x in ru["parts"] if x["key"] == g["key"])
                seen[g["key"]] = {"key": g["key"], "statement": p["statement"], "main_trends": [m], "claims": p["claims"],
                                  "regions": p["regions"], "reasons": g["reasons"]}
        rows = sorted(seen.values(), key=lambda x: (x["claims"], x["key"]))
        return mtlib._plain({"total": len(rows), "gaps": rows})
    if not main:
        return mtlib._plain({"total": len(rollup), "main_trends": [_main_brief(ru, vocab) for ru in rollup.values()],
                             "note": "main=… で 1 つのメインの部品ごとの判定を見る。gaps_only=true で集め足す候補を見る"})
    if main not in vocab["trend_keys"]:
        near = difflib.get_close_matches(main, list(vocab["trend_keys"]), n=5, cutoff=0.5)
        hint = f"。近い key: {', '.join(near)}" if near else "。mt_tree() でメインの一覧を確かめてください"
        raise InputError(f"流れの見出しが見つかりません: {main}{hint}")
    if not mtlib.is_main(vocab, main):
        mains = mtlib.mains_of(vocab, main)
        return mtlib._plain({
            "key": main, "key_level": "sub", "statement": vocab["trend_keys"][main].get("statement"),
            "main_trends": [dict(mm, statement=rollup[mm["main"]]["statement"],
                                 aligned_bucket=_when(vocab, rollup[mm["main"]]["aligned_bucket"]),
                                 bottleneck=rollup[mm["main"]]["bottleneck"]) for mm in mains if mm["main"] in rollup],
        })
    ru = rollup[main]
    return mtlib._plain({
        **_main_brief(ru, vocab),
        "key_level": "main",
        "direct": _part_detail(ru["direct"], vocab),
        "parts": [_part_detail(p, vocab) for p in ru["parts"]],
        "related": [_part_detail(p, vocab) for p in ru["related"]],
        "gaps": ru["gaps"],
    })


def mt_timing_dissent(min_spread: int = 20) -> dict[str, Any]:
    """1 つの出来事を表す流れ（世界人口のピークなど）で、同じ向き・同じ対象なのに、発行元の間で時期が min_spread 年以上ずれる組を返す.

    時期は外れやすいので、事業の時期を決める前に見る。earliest と latest は、いちばん早い見通しと遅い見通し。
    """
    db = _db()
    vocab = db["vocab"]
    rows = mtlib.timing_dissent(db["claims"], min_spread=max(1, int(min_spread)), vocab=vocab)
    out = []
    for r in rows:
        (y1, id1, p1), (y2, id2, p2) = r["earliest"], r["latest"]
        out.append({
            "trend_key": r["trend_key"],
            "statement": vocab["trend_keys"].get(r["trend_key"], {}).get("statement"),
            "direction": r["direction"],
            "scope": r["scope"],
            "spread_years": r["spread"],
            "claims_n": r["n"],
            "earliest": {"year": y1, "id": id1, "publisher": p1},
            "latest": {"year": y2, "id": id2, "publisher": p2},
        })
    return {"total": len(out), "rows": out}


TOOLS = (mt_overview, mt_tree, mt_vocab, mt_search, mt_get_claim, mt_match, mt_forecast, mt_cdm, mt_timing_dissent)


# ---------------------------------------------------------------------------
# サーバー
# ---------------------------------------------------------------------------
def build_server() -> Any:
    """MCP サーバーを組み立てる. SDK（mcp 2.x）はここで読み込む（道具の関数とテストは SDK なしでも動く）."""
    from mcp.server.mcpserver import MCPServer
    from mcp.types import ToolAnnotations

    server = MCPServer(NAME, instructions=INSTRUCTIONS, website_url=REPO_URL)
    read_only = ToolAnnotations(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False)
    for fn in TOOLS:
        server.add_tool(fn, annotations=read_only)
    return server


def main() -> int:
    ap = argparse.ArgumentParser(description="メガトレンド・データベースの MCP サーバー（stdio）")
    ap.add_argument("--check", action="store_true", help="データを読んで件数を表示して終わる（サーバーは起動しない）")
    args = ap.parse_args()
    if args.check:
        db = _db()
        print(f"見通し {len(db['claims'])} 件、発行元 {len({c.publisher for c in db['claims']})}、"
              f"読めないファイル {len(db['errors'])} 件")
        try:
            version = importlib.metadata.version("mcp")
        except importlib.metadata.PackageNotFoundError:
            print("MCP の SDK（mcp）が入っていません。pip install -r requirements.txt を実行してください")
            return 1
        server = build_server()
        print(f"MCP の SDK: mcp {version}。サーバー {NAME} に道具 {len(TOOLS)} 個を登録できました")
        print("Claude に登録すると使えます（README の「MCP で使う」）")
        del server
        return 0
    build_server().run("stdio")
    return 0


if __name__ == "__main__":
    sys.exit(main())
