#!/usr/bin/env python3
"""見通しの流れの見出し（trend_keys）と立場（stance）を付け替える.

提案された見出し（trend_keys_proposed）を語彙に採ったあと、その見通しの
trend_keys・stance を書き換え、採った提案を trend_keys_proposed から外す。
front matter の該当する行だけを書き換え、ほかの行と本文には触れない。

使い方（1 行に 1 件。タブ区切り。立場を変えないときは 3 列目を空にする）:
    .venv/bin/python scripts/retag.py < mapping.tsv

    <id>\t<見出し1>,<見出し2>,...\t<支持|反対|条件付き>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import mtlib  # noqa: E402

STANCES = {"支持", "反対", "条件付き"}


def retag_text(text: str, keys: list[str], stance: str | None) -> str:
    """front matter の trend_keys・stance・trend_keys_proposed の行を書き換える."""
    head, sep, body = text.partition("\n---\n")
    if not sep or not head.startswith("---\n"):
        raise ValueError("front matter が見つかりません")
    lines = head.split("\n")
    out = []
    for ln in lines:
        if ln.startswith("trend_keys:"):
            ln = "trend_keys: [" + ", ".join(keys) + "]"
        elif stance and ln.startswith("stance:"):
            ln = f"stance: {stance}"
        elif ln.startswith("trend_keys_proposed:"):
            try:
                items = yaml.safe_load(ln).get("trend_keys_proposed") or []
            except yaml.YAMLError:
                m = re.match(r"trend_keys_proposed:\s*\[(.*)\]\s*$", ln)
                items = [s.strip().strip("\"'") for s in m.group(1).split(",")] if m else []
            kept = [str(s).strip() for s in items
                    if str(s).strip() and str(s).split(":", 1)[0].strip() not in keys]
            ln = "trend_keys_proposed: [" + ", ".join(
                '"' + s.replace('"', "'") + '"' for s in kept) + "]"
        out.append(ln)
    return "\n".join(out) + sep + body


def main() -> int:
    vocab = mtlib.load_vocab(ROOT)
    paths = {p.stem: p for p in mtlib.claim_paths(ROOT)}
    done, errors = 0, []
    for n, raw in enumerate(sys.stdin, 1):
        if not raw.strip() or raw.startswith("#"):
            continue
        cols = raw.rstrip("\n").split("\t")
        cid, keys = cols[0].strip(), [k.strip() for k in cols[1].split(",") if k.strip()]
        stance = cols[2].strip() if len(cols) > 2 and cols[2].strip() else None
        if cid not in paths:
            errors.append(f"{n} 行目: 見通しがありません: {cid}")
            continue
        bad = [k for k in keys if k not in vocab["trend_keys"]]
        if bad or not keys:
            errors.append(f"{n} 行目: 語彙に無い見出し: {', '.join(bad) or '（空）'}")
            continue
        if stance and stance not in STANCES:
            errors.append(f"{n} 行目: 立場の値が違います: {stance}")
            continue
        p = paths[cid]
        p.write_text(retag_text(p.read_text(encoding="utf-8"), keys, stance), encoding="utf-8")
        done += 1
    print(f"{done} 件を付け替えました、付け替えられなかった {len(errors)} 件")
    for e in errors:
        print("  " + e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
