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
    """年代ごとの行. 複数の年代をまとめる時代には、最後の年代の後ろに小計の行を足す（key は時代、太字で出す）."""
    rows = []
    order = mtlib.bucket_keys(vocab)
    for i, b in enumerate(order):
        cs = [c for c in claims if c.bucket == b]
        cnt = Counter(getter(c) for c in cs)
        rows.append((b, [cnt.get(v, 0) for v in col_values], len(cs), {c.publisher for c in cs}, False))
        pk = mtlib.period_of(vocab, b)
        nxt = order[i + 1] if i + 1 < len(order) else None
        if pk != b and (nxt is None or mtlib.period_of(vocab, nxt) != pk):
            inside = set(mtlib.buckets_in(vocab, pk))
            cs = [c for c in claims if c.bucket in inside]
            cnt = Counter(getter(c) for c in cs)
            rows.append((pk, [cnt.get(v, 0) for v in col_values], len(cs), {c.publisher for c in cs}, True))
    return rows


def _cdm_cell(e) -> str:
    if not e:
        return ""
    if e["label"] == "沈黙":
        return "黙"
    star = "*" if e.get("weak_basis") and e["label"] in ("合意", "地域内合意", "逆の合意") else ""
    dagger = "†" if e.get("within_source") else ""
    return f"{mtlib.CDM_SHORT[e['label']]}{star}{dagger}{e['n']}"


def build_index(claims, vocab, table, proposals, ptable=None) -> str:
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
        "2080 年までは 10 年ごと、その先は 100 年ごと。太字の行は 21 世紀後半（2040〜2100 年）の小計。",
        "",
        "| 年代 | " + " | ".join(mtlib.SOURCE_REGIONS) + " | 計 | 発行元 |",
        "|---|" + "---|" * (len(mtlib.SOURCE_REGIONS) + 2),
    ]
    for b, vals, tot, pubs, sub in _table_counts(claims, vocab, mtlib.SOURCE_REGIONS, lambda c: c.region):
        name = f"**{mtlib.bucket_label(vocab, b)} 計**" if sub else f"[{mtlib.bucket_label(vocab, b)}](docs/buckets/{b}.md)"
        lines.append(f"| {name} | " + " | ".join(map(str, vals)) + f" | {tot} | {len(pubs)} |")

    certs = list(vocab["certainty"].keys())
    lines += ["", "## 年代 × 確度", "", "| 年代 | " + " | ".join(certs) + " | 計 |", "|---|" + "---|" * (len(certs) + 1)]
    for b, vals, tot, _pubs, sub in _table_counts(claims, vocab, certs, lambda c: c.certainty):
        name = f"**{mtlib.bucket_label(vocab, b)} 計**" if sub else mtlib.bucket_label(vocab, b)
        lines.append(f"| {name} | " + " | ".join(map(str, vals)) + f" | {tot} |")

    pt = Counter(c.source.get("publisher_type") for c in claims)
    lines += ["", "## 発行元の種類", "", "| 種類 | 件数 |", "|---|---|"]
    for k in mtlib.PUBLISHER_TYPES:
        if pt.get(k):
            lines.append(f"| {k} | {pt[k]} |")

    ptable = ptable if ptable is not None else mtlib.cdm_table(claims, vocab, level="period")
    lines += build_tree_section(claims, vocab, table, ptable)

    # 流れ × 年代
    order = mtlib.bucket_keys(vocab)
    porder = mtlib.period_keys(vocab)
    cols: list[tuple[str, str]] = []  # (bucket|period, key)。複数の年代をまとめる時代は、最後の年代の後ろに「通し」の列を置く
    for i, b in enumerate(order):
        cols.append(("bucket", b))
        pk = mtlib.period_of(vocab, b)
        nxt = order[i + 1] if i + 1 < len(order) else None
        if pk != b and (nxt is None or mtlib.period_of(vocab, nxt) != pk):
            cols.append(("period", pk))
    spans = {bk["key"]: (bk["from"], bk["to"]) for bk in vocab["buckets"]}

    def short(kind: str, key: str) -> str:
        if kind == "period":
            return "**通し**"
        lo, hi = spans[key]
        return f"{lo}s" if hi - lo == 9 else f"{lo}〜"  # 10 年の区分は「2040s」、それ以外は始まりの年

    head = [short(kind, key) for kind, key in cols]
    lines += ["", "## 流れ × 年代（合意・分岐・孤立・沈黙）", "",
              "記号: 合＝合意、域＝地域内合意、逆＝逆の合意（主流の見方に反対する見通しどうしが合う）、分＝分岐、孤＝孤立、黙＝沈黙。数字は見通しの件数。"
              "「*」は、合意の根拠が計画・目標・シナリオ・推測だけで、予測（確定・準確定・モデル予測・専門家予測）が無いもの。"
              "「†」は、分岐のうち反対がどれも支持と同じ発行元の別のシナリオで、発行元どうしは割れていないもの。"
              "判定は見通しの最初の流れの見出しで行う。2080 年までは 10 年ごと（2040s＝2040 年代）に判定し、"
              "「通し」は 2040〜2100 年をまとめた判定。10 年ごとの孤立・沈黙は、その 10 年を述べる出典が少ないことを表し、"
              "方向の合意は「通し」で見る。", "",
              "| 流れ | 主流の見方 | " + " | ".join(head) + " |",
              "|---|---|" + "---|" * len(cols)]
    keys_present = sorted({k for (k, _b) in table} | {k for (k, _p) in ptable},
                          key=lambda k: list(vocab["trend_keys"]).index(k) if k in vocab["trend_keys"] else 999)
    for k in keys_present:
        cells = [_cdm_cell(table.get((k, key)) if kind == "bucket" else ptable.get((k, key))) for kind, key in cols]
        cells = [f"**{x}**" if kind == "period" and x else x for x, (kind, _key) in zip(cells, cols)]
        st = vocab["trend_keys"].get(k, {}).get("statement", "")
        lines.append(f"| `{k}` | {st} | " + " | ".join(cells) + " |")
    unused = [k for k in vocab["trend_keys"] if k not in keys_present]
    if unused:
        lines += ["", "まだ見通しの無い流れ: " + "、".join(f"`{k}`" for k in unused)]

    by_id = {c.id: c for c in claims}

    def cl(cid: str) -> str:
        c = by_id[cid]
        return f"[{c.meta.get('title')}](claims/{c.bucket}/{c.id}.md)（{c.year}年・{c.certainty}・{c.publisher}・{c.region}・{c.stance}）"

    dis = [(k, b, e) for (k, b), e in ptable.items() if e["label"] == "分岐"]
    lines += ["", "## 分岐している見通し", "", "21 世紀後半は 2040〜2100 年を通して判定する（支持と反対が別の 10 年に分かれていても拾う）。", ""]
    if not dis:
        lines.append("（まだありません）")
    for k, b, e in sorted(dis, key=lambda x: (porder.index(x[1]), x[0])):
        st = vocab["trend_keys"].get(k, {}).get("statement", "")
        lines += [f"### `{k}` — {mtlib.bucket_label(vocab, b)}{'†' if e.get('within_source') else ''}", "", f"主流の見方: {st}", ""]
        if e.get("within_source"):
            lines += ["反対はどれも、支持と同じ発行元の別のシナリオ（発行元どうしは割れていない）。", ""]
        lines += [f"- {cl(cid)}" for cid in e["claims"]]
        lines.append("")

    timing = mtlib.timing_dissent(claims, vocab=vocab)
    lines += ["## 時期の分岐", "", "1 つの出来事を表す流れ（`vocab/trend_keys.yaml` の timing_event）で、対象地域と向きが同じなのに時期が 20 年以上ずれるもの。", ""]
    if not timing:
        lines.append("（まだありません）")
    for t in timing:
        lines.append(f"- `{t['trend_key']}`（{t['scope']}・{t['direction']}、{t['n']} 件）: 早い {t['earliest'][0]}年（{t['earliest'][2]}） 〜 "
                     f"遅い {t['latest'][0]}年（{t['latest'][2]}）、差 {t['spread']} 年")

    iso = [(k, b, e) for (k, b), e in ptable.items() if e["label"] == "孤立"]
    lines += ["", "## 孤立した見通し（ワイルドカードの候補）", "",
              "発行元が 1〜2 つしか述べていない流れ。21 世紀後半は 2040〜2100 年を通して数える。", ""]
    for k, b, e in sorted(iso, key=lambda x: (porder.index(x[1]), x[0])):
        lines.append(f"- `{k}` — {mtlib.bucket_label(vocab, b)}: " + "；".join(cl(cid) for cid in e["claims"][:3])
                     + (" ほか" if len(e["claims"]) > 3 else ""))

    sil = [(k, b) for (k, b), e in table.items() if e["label"] == "沈黙"]
    lines += ["", "## 沈黙（前後の年代にはあるのに、その年代には無い）", "",
              "2080 年までは 10 年ごとに見る。次に集めるときの穴の候補。", ""]
    by_b = defaultdict(list)
    for k, b in sil:
        by_b[b].append(k)
    for b in order:
        if by_b.get(b):
            lines.append(f"- {mtlib.bucket_label(vocab, b)}: " + "、".join(f"`{k}`" for k in sorted(by_b[b])))

    views = mtlib.region_views(claims, porder[0], vocab)
    lines += ["", f"## 出典の地域ごとの見方（{mtlib.bucket_label(vocab, porder[0])}）", "",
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


def build_tree_section(claims, vocab, table, ptable) -> list[str]:
    """INDEX.md の「メインのメガトレンドと部品のサブシナリオ」と「集め足す候補」の節."""
    rollup = mtlib.main_rollup(claims, vocab, table, ptable)
    if not rollup:
        return []

    def when(key):
        return mtlib.bucket_label(vocab, key) if key else "—"

    lines = ["", "## メインのメガトレンドと部品のサブシナリオ", "",
             "流れの見出しは 2 段。メインのメガトレンド（行き先）は、部品のサブシナリオの変化がそろった先にある変化。"
             "部品（構成）は行き先を形づくる変化、関連は行き先に関わる選択肢・帰結・制約。"
             "部品がそろう年代は、部品のすべてが合意（発行元 3 つ以上・地域 2 つ以上の支持）に達する年代で、"
             "合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば「—」。"
             "件数は、その見出しを最初の流れの見出しに持つ見通しの数。", "",
             "| メイン | 行き先 | 部品 | 見通し（直接・部品・関連） | 部品がそろう年代 | 通し | ボトルネック |",
             "|---|---|---|---|---|---|---|"]
    for m, ru in rollup.items():
        bn = "、".join(f"`{b['key']}`" for b in ru["bottleneck"]) or "—"
        lines.append(f"| [`{m}`](#{m}) | {ru['statement']} | {len(ru['parts'])} | "
                     f"{ru['direct']['claims']}・{ru['claims_parts']}・{ru['claims_related']} | "
                     f"{when(ru['aligned_bucket'])} | {when(ru['aligned_period'])} | {bn} |")
    regions = mtlib.SOURCE_REGIONS
    for m, ru in rollup.items():
        lines += ["", f"### {m}", "", f"行き先: {ru['statement']}。"
                  f"直接の見通し {ru['direct']['claims']} 件。部品がそろう年代: {when(ru['aligned_bucket'])}"
                  f"（通し: {when(ru['aligned_period'])}）。", "",
                  "| 部品のサブシナリオ | 主流の見方 | 件数 | " + " | ".join(regions) + " | 最初の合意 | 通しの判定 |",
                  "|---|---|---|" + "---|" * len(regions) + "---|---|"]
        for p in ru["parts"]:
            reg = [str(p["regions"].get(r, 0)) for r in regions]
            per = "、".join(f"{lab}（{pk}）" for pk, lab in p["periods"].items() if lab != "沈黙") or "—"
            lines.append(f"| `{p['key']}` | {p['statement']} | {p['claims']} | " + " | ".join(reg)
                         + f" | {when(p['first_consensus'])} | {per} |")
        if ru["related"]:
            lines += ["", "関連: " + "、".join(f"`{r['key']}`（{r['claims']}）" for r in ru["related"])]
        if ru["contested"]:
            lines += ["", "見方が割れる部品: " + "、".join(f"`{k}`" for k in ru["contested"])]

    lines += ["", "## 集め足す候補（部品のサブシナリオ）", "",
              f"部品のうち、見通しが {mtlib.GAP_MIN_CLAIMS} 件未満、米国・中国・欧州のどれかの出典が無い、"
              "または合意に達しないもの。毎週の収集は、ここから選ぶ。", "",
              "| 部品のサブシナリオ | メイン | 件数 | 理由 |", "|---|---|---|---|"]
    seen = {}
    for m, ru in rollup.items():
        for g in ru["gaps"]:
            if g["key"] in seen:
                seen[g["key"]][0].append(m)
                continue
            n = next(p["claims"] for p in ru["parts"] if p["key"] == g["key"])
            seen[g["key"]] = ([m], n, g["reasons"])
    for k, (ms, n, why) in sorted(seen.items(), key=lambda x: (x[1][1], x[0])):
        lines.append(f"| `{k}` | {'、'.join(ms)} | {n} | {'・'.join(why)} |")
    return lines


def build_bucket_doc(claims, vocab, table, bucket, ptable=None) -> str:
    cs = [c for c in claims if c.bucket == bucket]
    label = mtlib.bucket_label(vocab, bucket)
    pk = mtlib.period_of(vocab, bucket)
    lines = [f"# {label}", "", f"{len(cs)} 件、発行元 {len({c.publisher for c in cs})}。`scripts/check.py --index` が作る。", ""]
    if pk != bucket:
        lines += [f"［ ］は合意・分岐の判定。この 10 年の判定と、{mtlib.bucket_label(vocab, pk)}を通した判定が違うときは「／通し」に添える。", ""]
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
            if ptable is not None and pk != bucket:
                plab = ptable.get((c.primary_key, pk), {}).get("label", "")
                if plab and plab != lab:
                    lab = f"{lab}／通し{plab}"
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
    by_period = Counter(mtlib.period_of(vocab, c.bucket) for c in claims)
    print("時代別: " + "、".join(f"{p} {by_period.get(p, 0)}" for p in mtlib.period_keys(vocab)))
    for msg in errors:
        print("誤り: " + msg)
    if not args.quiet:
        for msg in warnings:
            print("注意: " + msg)

    if args.index:
        ok = [c for c in claims]
        table = mtlib.cdm_table(ok, vocab)
        ptable = mtlib.cdm_table(ok, vocab, level="period")
        (ROOT / "INDEX.md").write_text(build_index(ok, vocab, table, proposals, ptable), encoding="utf-8")
        (ROOT / "docs/buckets").mkdir(parents=True, exist_ok=True)
        keys = set(mtlib.bucket_keys(vocab))
        for old in (ROOT / "docs/buckets").glob("*.md"):  # 区分を変えたあとに残る古い一覧を消す
            if old.stem not in keys:
                old.unlink()
        for b in mtlib.bucket_keys(vocab):
            (ROOT / f"docs/buckets/{b}.md").write_text(build_bucket_doc(ok, vocab, table, b, ptable), encoding="utf-8")
        records = [mtlib.claim_record(c, table, ptable, vocab) for c in sorted(ok, key=lambda c: (c.year, c.id))]
        (ROOT / "dist").mkdir(exist_ok=True)
        (ROOT / "dist/claims.jsonl").write_text(mtlib.to_jsonl(records), encoding="utf-8")
        (ROOT / "dist/claims.csv").write_text(mtlib.to_csv(records), encoding="utf-8-sig")
        cdm_out = ([{"level": "bucket", "trend_key": k, "bucket": b, **e} for (k, b), e in sorted(table.items())]
                   + [{"level": "period", "trend_key": k, "period": p, **e} for (k, p), e in sorted(ptable.items())])
        (ROOT / "dist/cdm.json").write_text(json.dumps(cdm_out, ensure_ascii=False, indent=1), encoding="utf-8")
        tree = list(mtlib.main_rollup(ok, vocab, table, ptable).values())
        (ROOT / "dist/main_trends.json").write_text(json.dumps(mtlib._plain(tree), ensure_ascii=False, indent=1), encoding="utf-8")
        labels = Counter(e["label"] for e in table.values())
        print("判定（年代）: " + "、".join(f"{k} {labels.get(k, 0)}" for k in mtlib.CDM_LABELS)
              + f"（分岐のうち同じ発行元の中だけ {sum(1 for e in table.values() if e.get('within_source'))}）")
        plabels = Counter(e["label"] for e in ptable.values())
        print("判定（時代）: " + "、".join(f"{k} {plabels.get(k, 0)}" for k in mtlib.CDM_LABELS)
              + f"（分岐のうち同じ発行元の中だけ {sum(1 for e in ptable.values() if e.get('within_source'))}）")
        print(f"INDEX.md・docs/buckets/（{len(mtlib.bucket_keys(vocab))} 件）・dist/（4 件）を作りました")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
