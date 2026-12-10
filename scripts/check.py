"""見通しを検査し、一覧（INDEX.md）・年代別の一覧・配布用データを作る.

使い方:
    .venv/bin/python scripts/check.py            # 検査だけ
    .venv/bin/python scripts/check.py --index    # 検査して、INDEX.md・docs/buckets/・dist/ を作り直す
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mtlib  # noqa: E402

ROOT = mtlib.ROOT


def _table_counts(claims, vocab, col_values, getter):
    rows = []
    for b in mtlib.bucket_keys(vocab):
        cs = [c for c in claims if c.bucket == b]
        cnt = Counter(getter(c) for c in cs)
        rows.append((b, [cnt.get(v, 0) for v in col_values], len(cs)))
    return rows


def build_index(claims, vocab, table, proposals) -> str:
    """INDEX.md の本文を作る."""
    n = len(claims)
    ver = Counter(c.meta.get("verification") for c in claims)
    lines = [
        "# 一覧",
        "",
        "`scripts/check.py --index` が作る。手で書き換えない。",
        "",
        f"全 {n} 件（確認済み {ver.get('確認済み', 0)}・一部未検証 {ver.get('一部未検証', 0)}・未検証 {ver.get('未検証', 0)}）。"
        f"発行元 {len({c.publisher for c in claims})}。",
        "",
        "## 年代 × 出典の地域",
        "",
        "| 年代 | " + " | ".join(mtlib.SOURCE_REGIONS) + " | 計 |",
        "|---|" + "---|" * (len(mtlib.SOURCE_REGIONS) + 1),
    ]
    for b, vals, tot in _table_counts(claims, vocab, mtlib.SOURCE_REGIONS, lambda c: c.region):
        lines.append(f"| [{mtlib.bucket_label(vocab, b)}](docs/buckets/{b}.md) | " + " | ".join(map(str, vals)) + f" | {tot} |")

    certs = list(vocab["certainty"].keys())
    lines += ["", "## 年代 × 確度", "", "| 年代 | " + " | ".join(certs) + " | 計 |", "|---|" + "---|" * (len(certs) + 1)]
    for b, vals, tot in _table_counts(claims, vocab, certs, lambda c: c.certainty):
        lines.append(f"| {mtlib.bucket_label(vocab, b)} | " + " | ".join(map(str, vals)) + f" | {tot} |")

    pt = Counter(c.source.get("publisher_type") for c in claims)
    lines += ["", "## 発行元の種類", "", "| 種類 | 件数 |", "|---|---|"]
    for k in mtlib.PUBLISHER_TYPES:
        if pt.get(k):
            lines.append(f"| {k} | {pt[k]} |")

    # 流れ × 年代
    order = mtlib.bucket_keys(vocab)
    lines += ["", "## 流れ × 年代（合意・分岐・孤立・沈黙）", "",
              "記号: 合＝合意、域＝地域内合意、逆＝逆の合意（主流の見方に反対する見通しどうしが合う）、分＝分岐、孤＝孤立、黙＝沈黙。数字は見通しの件数。"
              "「*」は、合意の根拠が計画・目標・シナリオ・推測だけで、予測（確定・準確定・モデル予測・専門家予測）が無いもの。"
              "判定は見通しの最初の流れの見出しで行う。", "",
              "| 流れ | 主流の見方 | " + " | ".join(b.split("-")[0] + "〜" for b in order) + " |",
              "|---|---|" + "---|" * len(order)]
    keys_present = sorted({k for (k, _b) in table}, key=lambda k: list(vocab["trend_keys"]).index(k)
                          if k in vocab["trend_keys"] else 999)
    for k in keys_present:
        cells = []
        for b in order:
            e = table.get((k, b))
            if not e:
                cells.append("")
            elif e["label"] == "沈黙":
                cells.append("黙")
            else:
                star = "*" if e.get("weak_basis") and e["label"] in ("合意", "地域内合意", "逆の合意") else ""
                cells.append(f"{mtlib.CDM_SHORT[e['label']]}{star}{e['n']}")
        st = vocab["trend_keys"].get(k, {}).get("statement", "")
        lines.append(f"| `{k}` | {st} | " + " | ".join(cells) + " |")
    unused = [k for k in vocab["trend_keys"] if k not in keys_present]
    if unused:
        lines += ["", "まだ見通しの無い流れ: " + "、".join(f"`{k}`" for k in unused)]

    by_id = {c.id: c for c in claims}

    def cl(cid: str) -> str:
        c = by_id[cid]
        return f"[{c.meta.get('title')}](claims/{c.bucket}/{c.id}.md)（{c.year}年・{c.certainty}・{c.publisher}・{c.region}・{c.stance}）"

    dis = [(k, b, e) for (k, b), e in table.items() if e["label"] == "分岐"]
    lines += ["", "## 分岐している見通し", ""]
    if not dis:
        lines.append("（まだありません）")
    for k, b, e in sorted(dis, key=lambda x: (order.index(x[1]), x[0])):
        st = vocab["trend_keys"].get(k, {}).get("statement", "")
        lines += [f"### `{k}` — {mtlib.bucket_label(vocab, b)}", "", f"主流の見方: {st}", ""]
        lines += [f"- {cl(cid)}" for cid in e["claims"]]
        lines.append("")

    timing = mtlib.timing_dissent(claims, vocab=vocab)
    lines += ["## 時期の分岐", "", "1 つの出来事を表す流れ（`vocab/trend_keys.yaml` の timing_event）で、対象地域と向きが同じなのに時期が 20 年以上ずれるもの。", ""]
    if not timing:
        lines.append("（まだありません）")
    for t in timing:
        lines.append(f"- `{t['trend_key']}`（{t['scope']}・{t['direction']}、{t['n']} 件）: 早い {t['earliest'][0]}年（{t['earliest'][2]}） 〜 "
                     f"遅い {t['latest'][0]}年（{t['latest'][2]}）、差 {t['spread']} 年")

    iso = [(k, b, e) for (k, b), e in table.items() if e["label"] == "孤立"]
    lines += ["", "## 孤立した見通し（ワイルドカードの候補）", "", "発行元が 1〜2 つしか述べていない流れ。", ""]
    for k, b, e in sorted(iso, key=lambda x: (order.index(x[1]), x[0])):
        lines.append(f"- `{k}` — {mtlib.bucket_label(vocab, b)}: " + "；".join(cl(cid) for cid in e["claims"][:3])
                     + (" ほか" if len(e["claims"]) > 3 else ""))

    sil = [(k, b) for (k, b), e in table.items() if e["label"] == "沈黙"]
    lines += ["", "## 沈黙（前後の年代にはあるのに、その年代には無い）", ""]
    by_b = defaultdict(list)
    for k, b in sil:
        by_b[b].append(k)
    for b in order:
        if by_b.get(b):
            lines.append(f"- {mtlib.bucket_label(vocab, b)}: " + "、".join(f"`{k}`" for k in sorted(by_b[b])))

    views = mtlib.region_views(claims, "2040-2100")
    lines += ["", "## 出典の地域ごとの見方（21 世紀後半）", "",
              "流れごとに、出典の地域別に 支持／反対／条件付き の件数。地域によって見方が違う流れを探すのに使う。", "",
              "| 流れ | " + " | ".join(mtlib.MAIN_REGIONS) + " |", "|---|" + "---|" * len(mtlib.MAIN_REGIONS)]
    for k in keys_present:
        v = views.get(k)
        if not v:
            continue
        cells = []
        for r in mtlib.MAIN_REGIONS:
            s = v.get(r)
            if not s:
                cells.append("")
                continue
            parts = []
            if s.get("支持"):
                parts.append(f"支{s['支持']}")
            if s.get("反対"):
                parts.append(f"**反{s['反対']}**")
            if s.get("条件付き"):
                parts.append(f"条{s['条件付き']}")
            cells.append(" ".join(parts))
        lines.append(f"| `{k}` | " + " | ".join(cells) + " |")

    fn = Counter(f for c in claims for f in c.functions)
    lines += ["", "## 要求機能ごとの件数", "", "| 機能 | 件数 | 年代の広がり |", "|---|---|---|"]
    for f, cnt in fn.most_common():
        spread = sorted({c.bucket for c in claims if f in c.functions}, key=order.index)
        lines.append(f"| {vocab['functions'][f]['label']}（`{f}`） | {cnt} | {', '.join(s.split('-')[0] for s in spread)} |")

    if proposals:
        lines += ["", "## 提案された流れの見出し（vocab に入れるか検討）", ""]
        for p, ids in sorted(proposals.items(), key=lambda x: -len(x[1])):
            lines.append(f"- {p}（{len(ids)} 件: {', '.join(ids[:3])}{' ほか' if len(ids) > 3 else ''}）")
    return "\n".join(lines) + "\n"


def build_bucket_doc(claims, vocab, table, bucket) -> str:
    cs = [c for c in claims if c.bucket == bucket]
    label = mtlib.bucket_label(vocab, bucket)
    lines = [f"# {label}", "", f"{len(cs)} 件。`scripts/check.py --index` が作る。", ""]
    if not cs:
        lines.append("この年代の見通しはまだありません。")
        return "\n".join(lines) + "\n"
    cert = Counter(c.certainty for c in cs)
    reg = Counter(c.region for c in cs)
    lines += ["確度: " + "、".join(f"{k} {v}" for k, v in cert.most_common()),
              "", "出典の地域: " + "、".join(f"{k} {v}" for k, v in reg.most_common()), ""]
    by_dom = defaultdict(list)
    for c in cs:
        dom = (c.meta.get("domain") or ["その他"])[0]
        by_dom[dom].append(c)
    for dom in mtlib.DOMAINS + ["その他"]:
        if not by_dom.get(dom):
            continue
        lines += [f"## {dom}", ""]
        for c in sorted(by_dom[dom], key=lambda x: (x.year, x.id)):
            lab = table.get((c.primary_key, c.bucket), {}).get("label", "")
            mark = f"［{lab}］" if lab else ""
            lines.append(f"- {mark}**{c.meta.get('title')}** — {c.year}年・{c.certainty}・"
                         f"{c.source.get('publisher')}・{c.region}（[本文](../../claims/{bucket}/{c.id}.md)）")
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--index", action="store_true", help="INDEX.md・docs/buckets/・dist/ を作り直す")
    ap.add_argument("--quiet", action="store_true", help="注意を表示しない")
    args = ap.parse_args()

    vocab = mtlib.load_vocab(ROOT)
    claims, parse_errors = mtlib.load_claims(ROOT)
    errors, warnings = mtlib.validate(claims, vocab, ROOT)
    errors = parse_errors + errors

    proposals: dict[str, list[str]] = defaultdict(list)
    for c in claims:
        for p in c.meta.get("trend_keys_proposed") or []:
            proposals[str(p).split(":")[0].strip()].append(c.id)

    by_bucket = Counter(c.bucket for c in claims)
    print(f"見通し {len(claims)} 件、読めないファイル {len(parse_errors)} 件、誤り {len(errors)} 件、注意 {len(warnings)} 件")
    print("年代別: " + "、".join(f"{b} {by_bucket.get(b, 0)}" for b in mtlib.bucket_keys(vocab)))
    for msg in errors:
        print("誤り: " + msg)
    if not args.quiet:
        for msg in warnings:
            print("注意: " + msg)

    if args.index:
        ok = [c for c in claims]
        table = mtlib.cdm_table(ok, vocab)
        (ROOT / "INDEX.md").write_text(build_index(ok, vocab, table, proposals), encoding="utf-8")
        (ROOT / "docs/buckets").mkdir(parents=True, exist_ok=True)
        for b in mtlib.bucket_keys(vocab):
            (ROOT / f"docs/buckets/{b}.md").write_text(build_bucket_doc(ok, vocab, table, b), encoding="utf-8")
        records = [mtlib.claim_record(c, table) for c in sorted(ok, key=lambda c: (c.year, c.id))]
        (ROOT / "dist").mkdir(exist_ok=True)
        (ROOT / "dist/claims.jsonl").write_text(mtlib.to_jsonl(records), encoding="utf-8")
        (ROOT / "dist/claims.csv").write_text(mtlib.to_csv(records), encoding="utf-8-sig")
        cdm_out = [{"trend_key": k, "bucket": b, **e} for (k, b), e in sorted(table.items())]
        (ROOT / "dist/cdm.json").write_text(json.dumps(cdm_out, ensure_ascii=False, indent=1), encoding="utf-8")
        labels = Counter(e["label"] for e in table.values())
        print("判定: " + "、".join(f"{k} {labels.get(k, 0)}" for k in mtlib.CDM_LABELS))
        print(f"INDEX.md・docs/buckets/（{len(mtlib.bucket_keys(vocab))} 件）・dist/（3 件）を作りました")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
