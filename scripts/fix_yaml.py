"""自由文の値に「: 」や「#」などが入っていて YAML が読めない見通し（front matter）と出典（sources/*.yaml）を直す.

自由文の値（title・conditions・publisher・シナリオの name など）を引用符で囲み、
流れのリスト（needs・trend_keys_proposed）の要素も必要なら引用符で囲む。

使い方:
    .venv/bin/python scripts/fix_yaml.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FREE_KEYS = ("title", "title_en", "conditions", "publisher", "series", "baseline", "unit", "name", "note", "edition")
SCALAR_RE = re.compile(r"^(\s*(?:-\s+)?(?:" + "|".join(FREE_KEYS) + r"):\s)(.+)$")
FLOW_RE = re.compile(r"^(\s*(?:needs|trend_keys_proposed):\s)\[(.*)\]\s*$")


def quote(value: str) -> str:
    """YAML の単一引用符で囲む. すでに囲んであればそのまま返す."""
    v = value.strip()
    if (v.startswith("'") and v.endswith("'")) or (v.startswith('"') and v.endswith('"')):
        return v
    if v in ("null", "~"):
        return v
    return "'" + v.replace("'", "''") + "'"


def _split_flow(inner: str) -> list[str]:
    """フローのリストを、引用符と括弧の中のカンマで割らないように分ける."""
    items, buf, depth, q = [], "", 0, None
    for ch in inner:
        if q:
            buf += ch
            if ch == q:
                q = None
            continue
        if ch in ("'", '"'):
            q = ch
            buf += ch
        elif ch in "（([":
            depth += 1
            buf += ch
        elif ch in "）)]":
            depth -= 1
            buf += ch
        elif ch == "," and depth <= 0:
            items.append(buf.strip())
            buf = ""
        else:
            buf += ch
    if buf.strip():
        items.append(buf.strip())
    return items


def fix_head(head: str) -> str:
    out = []
    for line in head.splitlines():
        m = SCALAR_RE.match(line)
        if m and not m.group(2).lstrip().startswith(("[", "{", "|", ">")):
            out.append(m.group(1) + quote(m.group(2)))
            continue
        f = FLOW_RE.match(line)
        if f:
            items = [quote(x) for x in _split_flow(f.group(2))]
            out.append(f.group(1) + "[" + ", ".join(items) + "]")
            continue
        out.append(line)
    return "\n".join(out)


def fix_text(text: str) -> str | None:
    """直した本文を返す. 直す必要が無い・直せないときは None."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    head = text[4:end]
    try:
        yaml.safe_load(head)
        return None
    except yaml.YAMLError:
        pass
    new_head = fix_head(head)
    try:
        yaml.safe_load(new_head)
    except yaml.YAMLError:
        return None
    return text[:4] + new_head + text[end:]


def fix_yaml_text(text: str) -> str | None:
    """YAML だけのファイル（出典）を直した本文を返す. 直す必要が無い・直せないときは None."""
    try:
        yaml.safe_load(text)
        return None
    except yaml.YAMLError:
        pass
    new = fix_head(text) + ("\n" if text.endswith("\n") else "")
    try:
        yaml.safe_load(new)
    except yaml.YAMLError:
        return None
    return new


def main() -> int:
    fixed, failed = 0, []
    for p in sorted((ROOT / "sources").glob("*.yaml")):
        text = p.read_text(encoding="utf-8")
        new = fix_yaml_text(text)
        if new is not None:
            p.write_text(new, encoding="utf-8")
            fixed += 1
        else:
            try:
                yaml.safe_load(text)
            except yaml.YAMLError:
                failed.append(p.relative_to(ROOT).as_posix())
    for p in sorted((ROOT / "claims").glob("*/*.md")):
        text = p.read_text(encoding="utf-8")
        new = fix_text(text)
        if new is not None:
            p.write_text(new, encoding="utf-8")
            fixed += 1
        elif text.startswith("---\n"):
            end = text.find("\n---", 4)
            try:
                yaml.safe_load(text[4:end])
            except yaml.YAMLError:
                failed.append(p.relative_to(ROOT).as_posix())
    print(f"{fixed} 件を直しました、直せなかった {len(failed)} 件")
    for f in failed:
        print(f"直せなかった: {f}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
