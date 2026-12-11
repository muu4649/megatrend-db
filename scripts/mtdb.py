"""メガトレンド・データベースの突き合わせ CLI.

いまの技術・シーズ・ニーズから、年代ごとにどの見通しと結びつくかを引く。

使い方:
    .venv/bin/python scripts/mtdb.py stats
    .venv/bin/python scripts/mtdb.py functions
    .venv/bin/python scripts/mtdb.py match --functions energy-store,heat-manage --top 15
    .venv/bin/python scripts/mtdb.py match --ipc H01M10,C08G59 --bucket 2060-2069
    .venv/bin/python scripts/mtdb.py match --ipc H01M10,C08G59 --bucket 2040-2100   # 21 世紀後半のすべての 10 年
    .venv/bin/python scripts/mtdb.py match --text "介護の人手不足を補う見守りロボット"
    .venv/bin/python scripts/mtdb.py forecast --seed examples/seeds/care-robot.yaml --out reports/care-robot.md
    .venv/bin/python scripts/mtdb.py show un-wpp2024-2084-world-population-peak
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mtlib  # noqa: E402

ROOT = mtlib.ROOT


def _load():
    vocab = mtlib.load_vocab(ROOT)
    claims, errors = mtlib.load_claims(ROOT)
    if errors:
        print(f"注意: 読めないファイルが {len(errors)} 件あります（scripts/check.py で確かめる）", file=sys.stderr)
    return vocab, claims


def _split(s: str | None) -> list[str]:
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def cmd_stats(args) -> int:
    vocab, claims = _load()
    table = mtlib.cdm_table(claims, vocab)
    print(f"見通し {len(claims)} 件、発行元 {len({c.publisher for c in claims})}")
    for b in mtlib.bucket_keys(vocab):
        cs = [c for c in claims if c.bucket == b]
        reg = Counter(c.region for c in cs)
        cert = Counter(c.certainty for c in cs)
        print(f"{mtlib.bucket_label(vocab, b)}: {len(cs)} 件  地域 " + " ".join(f"{k}{v}" for k, v in reg.most_common())
              + "  確度 " + " ".join(f"{k}{v}" for k, v in cert.most_common()))
    labels = Counter(e["label"] for e in table.values())
    print("判定（年代）: " + "、".join(f"{k} {labels.get(k, 0)}" for k in mtlib.CDM_LABELS)
          + f"（分岐のうち同じ発行元の中だけ {sum(1 for e in table.values() if e.get('within_source'))}）")
    ptable = mtlib.cdm_table(claims, vocab, level="period")
    plabels = Counter(e["label"] for e in ptable.values())
    print("判定（時代）: " + "、".join(f"{k} {plabels.get(k, 0)}" for k in mtlib.CDM_LABELS)
          + f"（分岐のうち同じ発行元の中だけ {sum(1 for e in ptable.values() if e.get('within_source'))}）")
    return 0


def cmd_functions(args) -> int:
    vocab, claims = _load()
    cnt = Counter(f for c in claims for f in c.functions)
    group = None
    for key, f in vocab["functions"].items():
        if f["group"] != group:
            group = f["group"]
            print(f"\n[{group}]")
        print(f"  {key:22s} {f['label']}  （見通し {cnt.get(key, 0)} 件）")
    return 0


def cmd_match(args) -> int:
    vocab, claims = _load()
    seed = {"name": args.text or "", "description": args.text or "", "functions": _split(args.functions),
            "ipc": _split(args.ipc), "tech_domains": _split(args.domains)}
    if not (seed["functions"] or seed["ipc"] or seed["tech_domains"] or args.text):
        print("--functions・--ipc・--domains・--text のどれかを指定してください", file=sys.stderr)
        return 2
    fns = mtlib.seed_functions(seed, vocab)
    print("使う機能: " + "、".join(f"{k}({d['weight']})" for k, d in sorted(fns.items(), key=lambda x: -x[1]["weight"])))
    table = mtlib.cdm_table(claims, vocab)
    ptable = mtlib.cdm_table(claims, vocab, level="period")
    scored = mtlib.score_claims(claims, vocab, seed, fns)
    if args.bucket:
        allowed_b = set(mtlib.buckets_in(vocab, args.bucket))
        if not allowed_b:
            print(f"年代が見つかりません: {args.bucket}（{', '.join(mtlib.bucket_keys(vocab))}、"
                  f"または {', '.join(mtlib.period_keys(vocab)[:1])}）", file=sys.stderr)
            return 2
        scored = [r for r in scored if r["claim"].bucket in allowed_b]
    if args.region:
        scored = [r for r in scored if r["claim"].region == args.region]
    if args.certainty:
        allowed = set(_split(args.certainty))
        scored = [r for r in scored if r["claim"].certainty in allowed]
    print(f"合う見通し {len(scored)} 件（上位 {min(args.top, len(scored))} 件）")
    for r in scored[: args.top]:
        c = r["claim"]
        lab = table.get((c.primary_key, c.bucket), {}).get("label", "孤立")
        pk = mtlib.period_of(vocab, c.bucket)
        plab = ptable.get((c.primary_key, pk), {}).get("label", "孤立")
        if pk != c.bucket and plab != lab:
            lab += f"／通し{plab}"
        print(f"{r['score']:6.3f}  {c.year}  [{lab}] {c.meta.get('title')}  "
              f"（{c.certainty}・{c.publisher}・{c.region}）  {c.id}")
    return 0


def cmd_forecast(args) -> int:
    vocab, claims = _load()
    seed = yaml.safe_load(Path(args.seed).read_text(encoding="utf-8"))
    table = mtlib.cdm_table(claims, vocab)
    result = mtlib.forecast(claims, vocab, seed, table, top=args.top)
    md = mtlib.render_forecast(result, vocab, table)
    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(md, encoding="utf-8")
        print(f"{out} に書きました（合う見通し {result['n_matched']} 件）")
    else:
        print(md)
    return 0


def cmd_show(args) -> int:
    vocab, claims = _load()
    for c in claims:
        if c.id == args.id:
            print(c.path.read_text(encoding="utf-8"))
            return 0
    print(f"見つかりません: {args.id}", file=sys.stderr)
    return 1


def main() -> int:
    ap = argparse.ArgumentParser(description="メガトレンド・データベースの突き合わせ")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("stats", help="年代・地域・確度・判定の件数").set_defaults(func=cmd_stats)
    sub.add_parser("functions", help="要求機能の一覧と件数").set_defaults(func=cmd_functions)
    m = sub.add_parser("match", help="機能・特許分類・自由文で見通しを引く")
    m.add_argument("--functions", help="機能の key をカンマ区切りで")
    m.add_argument("--ipc", help="IPC・CPC の先頭をカンマ区切りで（例: H01M10,C08G59）")
    m.add_argument("--domains", help="技術分野の key をカンマ区切りで")
    m.add_argument("--text", help="シーズ・技術・ニーズの説明（自由文）")
    m.add_argument("--bucket", help="年代を絞る（例: 2060-2069。2040-2100 なら 21 世紀後半のすべての 10 年）")
    m.add_argument("--region", help="出典の地域を絞る（米国・中国・欧州・日本・国際）")
    m.add_argument("--certainty", help="確度を絞る（カンマ区切り）")
    m.add_argument("--top", type=int, default=20)
    m.set_defaults(func=cmd_match)
    f = sub.add_parser("forecast", help="シーズの記述（YAML）から年代ごとの報告を作る")
    f.add_argument("--seed", required=True)
    f.add_argument("--out")
    f.add_argument("--top", type=int, default=8)
    f.set_defaults(func=cmd_forecast)
    s = sub.add_parser("show", help="見通しを 1 件表示")
    s.add_argument("id")
    s.set_defaults(func=cmd_show)
    args = ap.parse_args()
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
