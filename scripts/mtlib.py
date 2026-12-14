"""メガトレンド・データベースの共通処理.

読み込み・検査・合意と分岐の判定・突き合わせを 1 か所にまとめる。
scripts/check.py（検査と一覧の生成）と scripts/mtdb.py（突き合わせの CLI）から使う。
"""
from __future__ import annotations

import csv
import io
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parent.parent

KINDS = ["トレンド", "事象", "閾値", "状態"]
DIRECTIONS = ["増加", "減少", "頂点", "底", "転換", "出現", "消滅", "維持", "到達", "分岐"]
DOMAINS = ["社会", "技術", "経済", "環境", "政治", "価値観", "宇宙・地球"]
STANCES = ["支持", "反対", "条件付き"]
PUBLISHER_TYPES = ["政府", "国際機関", "公的研究機関", "シンクタンク", "企業", "学術", "財団・市民団体", "未来学者・個人"]
SOURCE_REGIONS = ["米国", "中国", "欧州", "日本", "国際", "その他"]
MAIN_REGIONS = ["米国", "中国", "欧州", "日本", "国際"]
VERIFICATIONS = ["確認済み", "一部未検証", "未検証"]
VERIFICATION_FACTOR = {"確認済み": 1.0, "一部未検証": 0.85, "未検証": 0.7}

REQUIRED = [
    "id", "title", "kind", "certainty", "target_year", "bucket", "scope", "domain", "direction",
    "conditions", "trend_keys", "stance", "needs", "functions", "source", "verification",
    "collected_by", "updated",
]
SOURCE_REQUIRED = ["title", "publisher", "publisher_type", "region", "year", "url", "accessed", "language"]
BODY_SECTIONS = ["## 見通し", "## 根拠と前提", "## 技術・事業への含意"]
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
COLLECTOR_RE = re.compile(r"^[a-z]+(?:-[a-z0-9]+)*$")
FIRST_PERSON = ["筆者", "私は", "私の", "記憶している", "記憶では"]
# URL の中の /home/ は除く（直前がホスト名の文字なら手元のパスではない）
PERSONAL_RE = re.compile(r"(?<![A-Za-z0-9.])/Users/[A-Za-z]|(?<![A-Za-z0-9.])/home/[a-z]|C:\\\\Users|[\w.+-]+@[\w-]+\.[a-z]{2,}")

# 合意の根拠が、目標・シナリオ・推測だけのものを見分けるための「予測の側の確度」
STRONG_CERTAINTY = {"確定", "準確定", "モデル予測", "専門家予測"}
CDM_LABELS = ["合意", "地域内合意", "逆の合意", "分岐", "孤立", "沈黙"]
CDM_SHORT = {"合意": "合", "地域内合意": "域", "逆の合意": "逆", "分岐": "分", "孤立": "孤", "沈黙": "黙"}


# ---------------------------------------------------------------------------
# 語彙
# ---------------------------------------------------------------------------

def _load_yaml(path: Path) -> Any:
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def load_vocab(root: Path = ROOT) -> dict[str, Any]:
    """vocab/ の 5 ファイルを読み込む."""
    v: dict[str, Any] = {}
    bk = _load_yaml(root / "vocab/buckets.yaml")
    v["buckets"] = bk["buckets"]
    v["periods"] = bk.get("periods") or []
    v["certainty"] = {c["key"]: c for c in _load_yaml(root / "vocab/certainty.yaml")["certainty"]}
    v["functions"] = {f["key"]: f for f in _load_yaml(root / "vocab/functions.yaml")["functions"]}
    v["trend_keys"] = {t["key"]: t for t in _load_yaml(root / "vocab/trend_keys.yaml")["trend_keys"]}
    v["tech_domains"] = {d["key"]: d for d in _load_yaml(root / "vocab/tech_domains.yaml")["tech_domains"]}
    return v


def bucket_keys(vocab: dict[str, Any]) -> list[str]:
    return [b["key"] for b in vocab["buckets"]]


def bucket_label(vocab: dict[str, Any], key: str) -> str:
    """年代か時代の key から表示名を返す."""
    for b in vocab["buckets"]:
        if b["key"] == key:
            return b["label"]
    for pr in vocab.get("periods", []):
        if pr["key"] == key:
            return pr["label"]
    return key


def period_of(vocab: dict[str, Any], bucket: str) -> str:
    """年代の key から時代の key を返す. 100 年単位の年代は、そのまま 1 つの時代."""
    for b in vocab["buckets"]:
        if b["key"] == bucket:
            return str(b.get("period") or b["key"])
    return bucket


def period_keys(vocab: dict[str, Any]) -> list[str]:
    """時代の key を年代の順に返す."""
    out: list[str] = []
    for b in vocab["buckets"]:
        k = str(b.get("period") or b["key"])
        if k not in out:
            out.append(k)
    return out


def buckets_in(vocab: dict[str, Any], key: str) -> list[str]:
    """年代か時代の key に入る年代の key を返す."""
    return [b["key"] for b in vocab["buckets"] if b["key"] == key or b.get("period") == key]


def bucket_of(year: int, vocab: dict[str, Any]) -> str | None:
    """年から年代の key を返す. 2040 年より前なら None."""
    for b in vocab["buckets"]:
        if b["from"] <= year <= b["to"]:
            return b["key"]
    return None


# ---------------------------------------------------------------------------
# 見通しの読み込み
# ---------------------------------------------------------------------------

@dataclass
class Claim:
    path: Path
    meta: dict[str, Any]
    body: str

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))

    @property
    def bucket(self) -> str:
        return str(self.meta.get("bucket", ""))

    @property
    def source(self) -> dict[str, Any]:
        s = self.meta.get("source")
        return s if isinstance(s, dict) else {}

    @property
    def publisher(self) -> str:
        return normalize_publisher(str(self.source.get("publisher", "")))

    @property
    def region(self) -> str:
        return str(self.source.get("region", ""))

    @property
    def primary_key(self) -> str | None:
        keys = self.meta.get("trend_keys") or []
        return keys[0] if keys else None

    @property
    def functions(self) -> list[str]:
        return [f for f in (self.meta.get("functions") or []) if isinstance(f, str)]

    @property
    def certainty(self) -> str:
        return str(self.meta.get("certainty", ""))

    @property
    def stance(self) -> str:
        return str(self.meta.get("stance", ""))

    @property
    def year(self) -> int:
        try:
            return int(self.meta.get("target_year"))
        except (TypeError, ValueError):
            return 0


_PUBLISHER_NOTE_RE = re.compile(r"^(.*[）)])\s*[、,][^（(）)]*$")
_PUBLISHER_ABBR_RE = re.compile(r"[（(]([^（(）)]+)[）)][）)]*\s*$")


_ALIAS_CACHE: dict[str, Any] = {}


def publisher_aliases(root: Path | None = None) -> dict[str, str]:
    """同じ機関として 1 つと数える発行元の対応を返す（vocab/publishers.yaml の same_institution）.

    ファイルが変わると読み直す。ファイルが無ければ空。
    """
    path = Path(root or ROOT) / "vocab" / "publishers.yaml"
    try:
        mtime = path.stat().st_mtime_ns
    except FileNotFoundError:
        return {}
    if _ALIAS_CACHE.get("path") != path or _ALIAS_CACHE.get("mtime") != mtime:
        data = _load_yaml(path) or {}
        mapping = data.get("same_institution") or {}
        _ALIAS_CACHE.clear()
        _ALIAS_CACHE.update(path=path, mtime=mtime,
                            map={str(k).strip(): str(v).strip() for k, v in mapping.items()})
    return _ALIAS_CACHE["map"]


def _publisher_abbr(name: str) -> str:
    """発行元の名前から略称を取る（同じ機関のまとめは掛けない）."""
    name = name.strip()
    m = _PUBLISHER_NOTE_RE.match(name)
    if m:
        name = m.group(1).strip()
    m = _PUBLISHER_ABBR_RE.search(name)
    if m and len(m.group(1)) <= 24:
        return m.group(1).strip()
    return name


def normalize_publisher(name: str) -> str:
    """発行元の名前をそろえる. 括弧の中に略称があれば略称を使う.

    略称のあとの「、The Lancet」「、日本語訳は気象庁」のような注記は落とす。
    括弧が入れ子のとき（「Foreman ほか（保健指標評価研究所（IHME））」）は内側の略称を使う。
    同じ組織の部局・研究所・会議は、vocab/publishers.yaml の対応で 1 つの略称にまとめる
    （例:「欧州委員会 エネルギー総局（DG ENER）」は EC）。
    """
    abbr = _publisher_abbr(name)
    return publisher_aliases().get(abbr, abbr)


def split_front_matter(text: str) -> tuple[dict[str, Any] | None, str, str | None]:
    """front matter と本文に分ける. 読めなければ (None, 本文, 理由)."""
    if not text.startswith("---\n"):
        return None, text, "front matter がありません"
    end = text.find("\n---", 4)
    if end < 0:
        return None, text, "front matter の終わり（---）がありません"
    head = text[4:end]
    body = text[end + 4:].lstrip("\n")
    try:
        meta = yaml.safe_load(head)
    except yaml.YAMLError as e:  # noqa: PERF203
        return None, body, f"YAML が読めません: {str(e).splitlines()[0]}"
    if not isinstance(meta, dict):
        return None, body, "front matter が辞書ではありません"
    return meta, body, None


def claim_paths(root: Path = ROOT) -> list[Path]:
    return sorted(p for p in (root / "claims").glob("*/*.md") if not p.name.startswith("_"))


def load_claims(root: Path = ROOT) -> tuple[list[Claim], list[str]]:
    """claims/ の全件を読み込む. 読めなかったものは理由を返す."""
    claims, errors = [], []
    for p in claim_paths(root):
        meta, body, err = split_front_matter(p.read_text(encoding="utf-8"))
        rel = p.relative_to(root).as_posix()
        if err:
            errors.append(f"{rel}: {err}")
            continue
        claims.append(Claim(path=p, meta=meta, body=body))
    return claims, errors


# ---------------------------------------------------------------------------
# 検査
# ---------------------------------------------------------------------------

def _is_date(v: Any) -> bool:
    if isinstance(v, date):
        return True
    return isinstance(v, str) and bool(re.fullmatch(r"\d{4}-\d{2}-\d{2}", v))


def _as_list(v: Any) -> list[Any]:
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


def validate(claims: list[Claim], vocab: dict[str, Any], root: Path = ROOT) -> tuple[list[str], list[str]]:
    """全件を検査し、(誤り, 注意) を返す."""
    errors: list[str] = []
    warnings: list[str] = []
    seen: dict[str, str] = {}
    buckets = set(bucket_keys(vocab))
    for c in claims:
        rel = c.path.relative_to(root).as_posix()
        m = c.meta
        e = lambda msg: errors.append(f"{rel}: {msg}")  # noqa: E731
        w = lambda msg: warnings.append(f"{rel}: {msg}")  # noqa: E731

        for k in REQUIRED:
            if m.get(k) in (None, "", []):
                e(f"必須の {k} がありません")
        cid = c.id
        if cid and not ID_RE.match(cid):
            e(f"id は英小文字・数字・ハイフンだけにします: {cid}")
        if cid and c.path.stem != cid:
            e(f"id とファイル名が違います: {cid}")
        if cid in seen:
            e(f"id が {seen[cid]} と重複しています")
        seen[cid] = rel

        if m.get("kind") and m["kind"] not in KINDS:
            e(f"kind の値が不正です: {m['kind']}")
        if m.get("certainty") and m["certainty"] not in vocab["certainty"]:
            e(f"certainty の値が不正です: {m['certainty']}")
        if m.get("direction") and m["direction"] not in DIRECTIONS:
            e(f"direction の値が不正です: {m['direction']}")
        if m.get("stance") and m["stance"] not in STANCES:
            e(f"stance の値が不正です: {m['stance']}")
        if m.get("verification") and m["verification"] not in VERIFICATIONS:
            e(f"verification の値が不正です: {m['verification']}")
        for d in _as_list(m.get("domain")):
            if d not in DOMAINS:
                e(f"domain の値が不正です: {d}")

        year = m.get("target_year")
        if year is not None and not isinstance(year, int):
            e(f"target_year は整数にします: {year}")
        elif isinstance(year, int):
            b = bucket_of(year, vocab)
            if b is None:
                e(f"target_year が 2040 年より前です: {year}")
            elif m.get("bucket") != b:
                e(f"bucket が target_year と合いません（{year} 年は {b}）")
        if m.get("bucket") and m["bucket"] not in buckets:
            e(f"bucket の値が不正です: {m['bucket']}")
        if m.get("bucket") and c.path.parent.name != m.get("bucket"):
            e(f"フォルダ {c.path.parent.name} と bucket {m.get('bucket')} が違います")
        yr = m.get("year_range")
        if yr not in (None, []):
            if not (isinstance(yr, list) and len(yr) == 2 and all(isinstance(x, int) for x in yr) and yr[0] <= yr[1]):
                e(f"year_range は [始め, 終わり] の整数にします: {yr}")

        q = m.get("quantity")
        if q not in (None, {}, ""):
            if not isinstance(q, dict):
                e("quantity は辞書にします")
            else:
                for k in ("value", "low", "high"):
                    if q.get(k) is not None and not isinstance(q.get(k), (int, float)):
                        w(f"quantity.{k} が数値ではありません: {q.get(k)}")
                if q.get("value") is not None and not q.get("unit"):
                    w("quantity に unit がありません")

        if m.get("certainty") == "シナリオ" and not m.get("scenario"):
            e("certainty がシナリオなのに scenario（シナリオ名）がありません")

        keys = _as_list(m.get("trend_keys"))
        if len(keys) > 3:
            w("trend_keys は 3 個までにします")
        for k in keys:
            if k not in vocab["trend_keys"]:
                e(f"trend_keys の値が vocab にありません: {k}（無いときは trend_keys_proposed に書く）")
        fns = _as_list(m.get("functions"))
        if len(fns) > 4:
            w("functions は 4 個までにします")
        for f in fns:
            if f not in vocab["functions"]:
                e(f"functions の値が vocab にありません: {f}")
        for t in _as_list(m.get("tech_domains")):
            if t not in vocab["tech_domains"]:
                e(f"tech_domains の値が vocab にありません: {t}")
        if not isinstance(m.get("needs"), list):
            e("needs はリストにします")

        s = m.get("source")
        if not isinstance(s, dict):
            e("source は辞書にします")
        else:
            for k in SOURCE_REQUIRED:
                if s.get(k) in (None, ""):
                    e(f"source.{k} がありません")
            if s.get("publisher_type") and s["publisher_type"] not in PUBLISHER_TYPES:
                e(f"source.publisher_type の値が不正です: {s['publisher_type']}")
            if "。" in str(s.get("publisher") or ""):
                w("source.publisher に注記があります。発行元は「日本語名（略称）」で終え、著者・報道の経路は本文に書きます")
            if s.get("region") and s["region"] not in SOURCE_REGIONS:
                e(f"source.region の値が不正です: {s['region']}")
            if s.get("url") and not str(s["url"]).startswith(("http://", "https://")):
                e(f"source.url が URL ではありません: {s['url']}")
            if s.get("accessed") and not _is_date(s["accessed"]):
                e(f"source.accessed は YYYY-MM-DD にします: {s['accessed']}")
            if s.get("year") is not None and not isinstance(s.get("year"), int):
                w(f"source.year が整数ではありません: {s.get('year')}")
        if m.get("updated") and not _is_date(m["updated"]):
            e(f"updated は YYYY-MM-DD にします: {m['updated']}")
        if m.get("collected_by") and not COLLECTOR_RE.match(str(m["collected_by"])):
            e(f"collected_by の形が不正です: {m['collected_by']}")

        body = c.body
        for sec in BODY_SECTIONS:
            if sec not in body:
                w(f"本文に {sec} がありません")
        if "（未検証）" in body and m.get("verification") == "確認済み":
            e("本文に（未検証）があるのに verification が確認済みです")
        for word in FIRST_PERSON:
            if word in body:
                w(f"本文に書き手の一人称があります: {word}")
        full = c.path.read_text(encoding="utf-8")
        if PERSONAL_RE.search(full):
            e("個人のパスまたはメールアドレスが含まれています")
        n = len(re.sub(r"\s", "", body))
        if n < 150:
            w(f"本文が短すぎます（{n} 字）")
    errors += [f"vocab/trend_keys.yaml: {msg}" for msg in validate_hierarchy(vocab)]
    # 同じ機関のまとめ（vocab/publishers.yaml）: 使われていない略称と、まとめ先がさらにまとめられる連鎖
    aliases = publisher_aliases(root)
    used = {_publisher_abbr(str(c.source.get("publisher") or "")) for c in claims}
    for src, dst in sorted(aliases.items()):
        if src not in used:
            warnings.append(f"vocab/publishers.yaml: {src} を使う見通しがありません（{src} → {dst}）")
        if dst in aliases:
            errors.append(f"vocab/publishers.yaml: まとめ先 {dst} がさらにまとめられています（{src} → {dst} → {aliases[dst]}）")
    return errors, warnings


# ---------------------------------------------------------------------------
# 合意・分岐・孤立・沈黙
# ---------------------------------------------------------------------------

def cdm_table(claims: list[Claim], vocab: dict[str, Any], level: str = "bucket") -> dict[tuple[str, str], dict[str, Any]]:
    """流れの見出し（最初の trend_keys）と年代の組ごとに判定する.

    level="bucket" は年代（2080 年までは 10 年単位）ごと、level="period" は時代（21 世紀後半をまとめる）ごと。
    """
    if level not in ("bucket", "period"):
        raise ValueError(f"level は bucket か period: {level}")
    unit = (lambda c: c.bucket) if level == "bucket" else (lambda c: period_of(vocab, c.bucket))
    groups: dict[tuple[str, str], list[Claim]] = defaultdict(list)
    for c in claims:
        if c.primary_key and c.bucket:
            groups[(c.primary_key, unit(c))].append(c)
    table: dict[tuple[str, str], dict[str, Any]] = {}
    for key, cs in groups.items():
        support = {c.publisher for c in cs if c.stance in ("支持", "条件付き")}
        oppose = {c.publisher for c in cs if c.stance == "反対"}
        publishers = {c.publisher for c in cs}
        regions = {c.region for c in cs if c.stance in ("支持", "条件付き")}
        if oppose and support:
            label = "分岐"
        elif oppose and not support:
            label = "逆の合意" if len(oppose) >= 3 else "孤立"
        elif len(support) >= 3:
            label = "合意" if len(regions) >= 2 else "地域内合意"
        else:
            label = "孤立"
        backing = [c for c in cs if c.stance in ("支持", "条件付き")] if label != "逆の合意" else \
            [c for c in cs if c.stance == "反対"]
        weak = bool(backing) and not any(c.certainty in STRONG_CERTAINTY for c in backing)
        table[key] = {
            "label": label,
            "weak_basis": weak,
            # 分岐のうち、反対がどれも支持と同じ発行元の別のシナリオで、発行元どうしは割れていないもの
            "within_source": label == "分岐" and oppose <= support,
            "n": len(cs),
            "publishers": sorted(publishers),
            "support": sorted(support),
            "oppose": sorted(oppose),
            "regions": sorted({c.region for c in cs}),
            "claims": sorted(c.id for c in cs),
        }
    # 沈黙: その年代に無いが、前後の年代にある
    order = bucket_keys(vocab) if level == "bucket" else period_keys(vocab)
    for tk in {k for k, _ in groups}:
        present = {b for (k, b) in groups if k == tk}
        for i, b in enumerate(order):
            if b in present:
                continue
            prev_b = order[i - 1] if i > 0 else None
            next_b = order[i + 1] if i + 1 < len(order) else None
            if (prev_b in present) or (next_b in present):
                table[(tk, b)] = {"label": "沈黙", "weak_basis": False, "within_source": False, "n": 0,
                                  "publishers": [], "support": [],
                                  "oppose": [], "regions": [], "claims": []}
    return table


def timing_dissent(claims: list[Claim], min_spread: int = 20,
                   vocab: dict[str, Any] | None = None) -> list[dict[str, Any]]:
    """1 つの出来事を表す流れ（vocab の timing_event）で、同じ向き・同じ対象地域なのに
    時期が min_spread 年以上ずれる見通しの組."""
    vocab = vocab if vocab is not None else load_vocab(ROOT)
    events = {k for k, t in vocab["trend_keys"].items() if t.get("timing_event")}
    groups: dict[tuple[str, str, str], list[Claim]] = defaultdict(list)
    for c in claims:
        if (c.meta.get("kind") in ("事象", "閾値") and c.primary_key in events and c.stance == "支持"):
            groups[(c.primary_key, str(c.meta.get("direction")), str(c.meta.get("scope")))].append(c)
    out = []
    for (tk, direction, scope), cs in sorted(groups.items()):
        if len({c.publisher for c in cs}) < 2:
            continue
        lo = min(cs, key=lambda c: c.year)
        hi = max(cs, key=lambda c: c.year)
        if hi.year - lo.year >= min_spread:
            out.append({"trend_key": tk, "direction": direction, "scope": scope, "spread": hi.year - lo.year,
                        "earliest": (lo.year, lo.id, lo.publisher), "latest": (hi.year, hi.id, hi.publisher),
                        "n": len(cs)})
    return sorted(out, key=lambda d: -d["spread"])


# ---------------------------------------------------------------------------
# メインのメガトレンド（行き先）と部品のサブシナリオ
# ---------------------------------------------------------------------------

HIERARCHY_FIELDS = {"parts": "構成", "related": "関連"}
GAP_REGIONS = ["米国", "中国", "欧州"]
GAP_MIN_CLAIMS = 5


def is_main(vocab: dict[str, Any], key: str | None) -> bool:
    """level: main の見出し（メインのメガトレンド）か."""
    return bool(key) and vocab["trend_keys"].get(key, {}).get("level") == "main"


def main_keys(vocab: dict[str, Any]) -> list[str]:
    """メインのメガトレンドの key を語彙の順に返す."""
    return [k for k, t in vocab["trend_keys"].items() if t.get("level") == "main"]


def mains_of(vocab: dict[str, Any], key: str | None) -> list[dict[str, str]]:
    """見出しの key から、それを構成（parts）か関連（related）に持つメインを返す（構成が先）.

    メインの key なら、そのメイン自身を役割「メイン」で返す。
    """
    if not key:
        return []
    if is_main(vocab, key):
        return [{"main": key, "role": "メイン"}]
    out: list[dict[str, str]] = []
    for m in main_keys(vocab):
        t = vocab["trend_keys"][m]
        for field, role in HIERARCHY_FIELDS.items():
            if key in (t.get(field) or []):
                out.append({"main": m, "role": role})
                break
    out.sort(key=lambda x: 0 if x["role"] == "構成" else 1)
    return out


def validate_hierarchy(vocab: dict[str, Any]) -> list[str]:
    """メインと部品の木（vocab/trend_keys.yaml の level・parts・related）を検査し、誤りを返す.

    メインが 1 つも無い語彙（木を使わない語彙）は、木の形は検査しない。
    """
    tk = vocab["trend_keys"]
    mains = set(main_keys(vocab))
    errors: list[str] = []
    for k, t in tk.items():
        lv = t.get("level")
        if lv not in (None, "main"):
            errors.append(f"{k}: level に書けるのは main だけです（サブシナリオには書かない）: {lv}")
        if k not in mains and any(t.get(f) for f in HIERARCHY_FIELDS):
            errors.append(f"{k}: parts・related はメイン（level: main）にだけ書きます")
    if not mains:
        return errors
    used: set[Any] = set()
    for m in main_keys(vocab):
        t = tk[m]
        lists: dict[str, list[Any]] = {}
        for field in HIERARCHY_FIELDS:
            v = t.get(field) or []
            if not isinstance(v, list):
                errors.append(f"{m}: {field} はリストにします")
                v = []
            lists[field] = v
        if not lists["parts"]:
            errors.append(f"{m}: メインには parts（部品のサブシナリオ）が 1 つ以上要ります")
        for field, items in lists.items():
            seen: set[Any] = set()
            for s in items:
                if s in seen:
                    errors.append(f"{m}: {field} に {s} が 2 回あります")
                seen.add(s)
                if s not in tk:
                    errors.append(f"{m}: {field} の {s} が語彙にありません")
                elif s in mains:
                    errors.append(f"{m}: {field} にメインの {s} は入れません（メインの下に置くのはサブシナリオだけ）")
        both = set(lists["parts"]) & set(lists["related"])
        if both:
            errors.append(f"{m}: {', '.join(sorted(map(str, both)))} が parts と related の両方にあります")
        used |= set(lists["parts"]) | set(lists["related"])
    for k in tk:
        if k not in mains and k not in used:
            errors.append(f"{k}: どのメインの parts にも related にも入っていません（サブシナリオは少なくとも 1 つのメインに入れる）")
    return errors


def main_rollup(claims: list[Claim], vocab: dict[str, Any],
                table: dict[tuple[str, str], dict[str, Any]] | None = None,
                ptable: dict[tuple[str, str], dict[str, Any]] | None = None) -> dict[str, dict[str, Any]]:
    """メインのメガトレンドごとに、部品（parts）のサブシナリオの判定をまとめる.

    部品がそろう年代（aligned_bucket）: 部品のすべてがどこかの年代で合意に達するとき、
    合意にいちばん遅く達する部品の、最初に合意した年代。合意に達しない部品が 1 つでもあれば None。
    aligned_period は同じ決め方を、時代ごとの判定（2040〜2100 年の通しなど）で行ったもの。
    ボトルネック: 合意に達しない部品。すべて達するなら、合意にいちばん遅く達する部品。
    合意に達しない理由は、発行元が足りないもの（集め足せば埋まりうる）と、見方が割れているもの
    （分岐。支持と反対の両方があると合意にならないので、発行元を足しても合意にはならない）に分けて書く。
    見方が割れる部品（contested）: どこかの時代で分岐か逆の合意になる部品。
    集め足す候補（gaps）: 見通しが GAP_MIN_CLAIMS 件未満か、米国・中国・欧州のどれかの出典が無いか、合意に達しない部品。
    件数は、その見出しを最初の trend_keys に持つ見通しの数（claims_any は 2 つ目以降も数えたもの）。
    """
    table = table if table is not None else cdm_table(claims, vocab)
    ptable = ptable if ptable is not None else cdm_table(claims, vocab, level="period")
    border, porder = bucket_keys(vocab), period_keys(vocab)
    prim: dict[str, list[Claim]] = defaultdict(list)
    anyk: Counter = Counter()
    for c in claims:
        if c.primary_key:
            prim[c.primary_key].append(c)
        for k in {str(x) for x in _as_list(c.meta.get("trend_keys"))}:
            anyk[k] += 1

    def first(key: str, tbl: dict[tuple[str, str], dict[str, Any]], order: list[str]) -> str | None:
        return next((b for b in order if tbl.get((key, b), {}).get("label") == "合意"), None)

    def info(key: str) -> dict[str, Any]:
        cs = prim.get(key, [])
        regions = Counter(c.region for c in cs)
        return {
            "key": key,
            "statement": vocab["trend_keys"].get(key, {}).get("statement", ""),
            "claims": len(cs),
            "claims_any": anyk.get(key, 0),
            "publishers": len({c.publisher for c in cs}),
            "regions": dict(regions),
            "missing_regions": [r for r in GAP_REGIONS if not regions.get(r)],
            "first_consensus": first(key, table, border),
            "first_consensus_period": first(key, ptable, porder),
            "split_periods": [p for p in porder if ptable.get((key, p), {}).get("label") == "分岐"],
            "reverse_periods": [p for p in porder if ptable.get((key, p), {}).get("label") == "逆の合意"],
            "buckets": {b: _label_text(table[(key, b)]) for b in border if (key, b) in table},
            "periods": {p: _label_text(ptable[(key, p)]) for p in porder if (key, p) in ptable},
        }

    def aligned(parts: list[dict[str, Any]], field: str, order: list[str]) -> str | None:
        if not parts or any(not p[field] for p in parts):
            return None
        return max((p[field] for p in parts), key=order.index)

    def no_consensus_reason(p: dict[str, Any]) -> str:
        """どの年代でも合意に達しない部品の理由. 発行元の不足か、見方の割れかを分ける."""
        if p["first_consensus_period"]:
            return "通しでは合意だが、10 年ごとでは合意に届かない"
        entries = [table[(p["key"], b)] for b in border if (p["key"], b) in table]
        if any(e["label"] == "分岐" and not e.get("within_source") for e in entries):
            return "発行元の間で見方が割れ、合意に達しない"
        if any(e["label"] == "逆の合意" for e in entries):
            return "反対の向きで合意し、合意に達しない"
        if any(e["label"] == "分岐" for e in entries):
            return "同じ発行元のシナリオで向きが分かれ、合意に達しない"
        return "発行元が足りず、合意に達しない"

    out: dict[str, dict[str, Any]] = {}
    for m in main_keys(vocab):
        t = vocab["trend_keys"][m]
        parts = [info(k) for k in t.get("parts") or []]
        related = [info(k) for k in t.get("related") or []]
        ab = aligned(parts, "first_consensus", border)
        if ab:
            bottleneck = [{"key": p["key"], "reason": "合意にいちばん遅く達する"}
                          for p in parts if p["first_consensus"] == ab]
        else:
            bottleneck = [{"key": p["key"], "reason": no_consensus_reason(p)}
                          for p in parts if not p["first_consensus"]]
        gaps = []
        for p in parts:
            why = []
            if p["claims"] < GAP_MIN_CLAIMS:
                why.append(f"見通しが {p['claims']} 件")
            if p["missing_regions"]:
                why.append(f"{'・'.join(p['missing_regions'])}の出典が無い")
            if not p["first_consensus"]:
                why.append(no_consensus_reason(p))
            if why:
                gaps.append({"key": p["key"], "reasons": why})
        out[m] = {
            "key": m, "statement": t.get("statement", ""), "domain": t.get("domain"),
            "direct": info(m), "parts": parts, "related": related,
            "aligned_bucket": ab, "aligned_period": aligned(parts, "first_consensus_period", porder),
            "bottleneck": bottleneck,
            "contested": [p["key"] for p in parts if p["split_periods"] or p["reverse_periods"]],
            "gaps": gaps,
            "claims_parts": sum(p["claims"] for p in parts),
            "claims_related": sum(p["claims"] for p in related),
        }
    return out


def region_views(claims: list[Claim], bucket: str, vocab: dict[str, Any] | None = None) -> dict[str, dict[str, Counter]]:
    """年代か時代を 1 つ決め、流れごとに出典の地域別の立場を数える."""
    vocab = vocab if vocab is not None else load_vocab(ROOT)
    keys = set(buckets_in(vocab, bucket))
    views: dict[str, dict[str, Counter]] = defaultdict(lambda: defaultdict(Counter))
    for c in claims:
        if c.bucket in keys and c.primary_key:
            views[c.primary_key][c.region][c.stance] += 1
    return views


# ---------------------------------------------------------------------------
# 出力（jsonl・csv）
# ---------------------------------------------------------------------------

def _plain(v: Any) -> Any:
    if isinstance(v, date):
        return v.isoformat()
    if isinstance(v, dict):
        return {k: _plain(x) for k, x in v.items()}
    if isinstance(v, list):
        return [_plain(x) for x in v]
    return v


def claim_record(c: Claim, table: dict[tuple[str, str], dict[str, Any]] | None = None,
                 ptable: dict[tuple[str, str], dict[str, Any]] | None = None,
                 vocab: dict[str, Any] | None = None) -> dict[str, Any]:
    """配布用の 1 件. cdm は年代ごとの判定、cdm_period は時代ごとの判定."""
    rec = _plain(dict(c.meta))
    rec["path"] = c.path.relative_to(c.path.parents[2]).as_posix()
    rec["body"] = c.body.strip()
    if vocab is not None:
        rec["period"] = period_of(vocab, c.bucket)
        rec["main_trends"] = [m["main"] for m in mains_of(vocab, c.primary_key)]
    if table is not None and c.primary_key:
        rec["cdm"] = table.get((c.primary_key, c.bucket), {}).get("label")
    if ptable is not None and vocab is not None and c.primary_key:
        rec["cdm_period"] = ptable.get((c.primary_key, period_of(vocab, c.bucket)), {}).get("label")
    return rec


CSV_COLUMNS = [
    "id", "bucket", "period", "target_year", "title", "kind", "certainty", "direction", "stance", "cdm", "cdm_period",
    "scope",
    "domain", "trend_keys", "main_trends", "functions", "needs", "tech_domains", "publisher", "publisher_type",
    "source_region", "source_year", "url", "verification", "collected_by",
]


def to_csv(records: list[dict[str, Any]]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=CSV_COLUMNS)
    w.writeheader()
    for r in records:
        s = r.get("source") or {}
        w.writerow({
            "id": r.get("id"), "bucket": r.get("bucket"), "period": r.get("period"),
            "target_year": r.get("target_year"), "cdm_period": r.get("cdm_period"),
            "title": r.get("title"), "kind": r.get("kind"), "certainty": r.get("certainty"),
            "direction": r.get("direction"), "stance": r.get("stance"), "cdm": r.get("cdm"),
            "scope": r.get("scope"), "domain": "|".join(_as_list(r.get("domain"))),
            "trend_keys": "|".join(_as_list(r.get("trend_keys"))),
            "main_trends": "|".join(_as_list(r.get("main_trends"))),
            "functions": "|".join(_as_list(r.get("functions"))),
            "needs": "|".join(str(x) for x in _as_list(r.get("needs"))),
            "tech_domains": "|".join(_as_list(r.get("tech_domains"))),
            "publisher": s.get("publisher"), "publisher_type": s.get("publisher_type"),
            "source_region": s.get("region"), "source_year": s.get("year"), "url": s.get("url"),
            "verification": r.get("verification"), "collected_by": r.get("collected_by"),
        })
    return buf.getvalue()


def to_jsonl(records: list[dict[str, Any]]) -> str:
    return "".join(json.dumps(r, ensure_ascii=False) + "\n" for r in records)


# ---------------------------------------------------------------------------
# 突き合わせ（シーズ・技術・ニーズ → 見通し）
# ---------------------------------------------------------------------------

CONTENT_CHAR = re.compile(r"[一-龥々〆ァ-ヶーa-z0-9]")


def bigrams(text: str) -> set[str]:
    """日本語でも使える文字の 2-gram. 空白・記号を除き、ひらがなだけの組（「する」「ため」など）は捨てる."""
    t = re.sub(r"[\s、。・，．,.()（）「」『』\[\]【】:：;；/／!！?？\-—]", "", text.lower())
    grams = {t[i:i + 2] for i in range(len(t) - 1)}
    return {g for g in grams if CONTENT_CHAR.search(g)}


def ipc_to_domains(codes: list[str], vocab: dict[str, Any]) -> list[str]:
    """特許分類（IPC・CPC の先頭）から技術分野を引く. 長く一致したものを優先する."""
    hits: list[str] = []
    for code in codes:
        code = code.replace(" ", "").upper()
        best, best_len = None, 0
        for key, d in vocab["tech_domains"].items():
            for prefix in d.get("ipc", []):
                p = prefix.upper()
                if code.startswith(p) and len(p) > best_len:
                    best, best_len = key, len(p)
        if best and best not in hits:
            hits.append(best)
    return hits


def text_to_functions(text: str, vocab: dict[str, Any]) -> dict[str, list[str]]:
    """自由文から機能を当てる. 機能ごとに当たった語を返す."""
    found: dict[str, list[str]] = {}
    low = text.lower()
    for key, f in vocab["functions"].items():
        words = [kw for kw in f.get("keywords", []) if str(kw).lower() in low]
        if words:
            found[key] = words
    return found


def seed_functions(seed: dict[str, Any], vocab: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """シーズの記述から、需要を見る機能と重み・理由を決める."""
    fns: dict[str, dict[str, Any]] = {}

    def put(key: str, weight: float, reason: str) -> None:
        if key not in vocab["functions"]:
            return
        cur = fns.get(key)
        if cur is None or weight > cur["weight"]:
            fns[key] = {"weight": weight, "reasons": (cur or {}).get("reasons", []) + [reason]}
        else:
            cur["reasons"].append(reason)

    # functions は一覧（すべて重み 1.0）か、{機能: 重み} の対応で書く
    raw = seed.get("functions")
    explicit = dict(raw) if isinstance(raw, dict) else {f: 1.0 for f in _as_list(raw)}
    for f, w in explicit.items():
        put(f, float(w), "明示")
    domains = list(_as_list(seed.get("tech_domains")))
    for d in ipc_to_domains(_as_list(seed.get("ipc")), vocab):
        if d not in domains:
            domains.append(d)
    # 機能を明示したときは、分野からの推定は補助にとどめる（分野の機能は広すぎるため）
    w_domain = 0.25 if explicit else 0.6
    for d in domains:
        for f in vocab["tech_domains"].get(d, {}).get("functions", []):
            put(f, w_domain, f"分野:{d}")
    text = " ".join(str(x) for x in [seed.get("name", ""), seed.get("description", ""),
                                      " ".join(str(n) for n in _as_list(seed.get("needs")))])
    for f, words in text_to_functions(text, vocab).items():
        put(f, 0.7, "語:" + "・".join(words[:3]))
    return fns


SPECIFICITY_RANGE = (0.5, 1.5)
SPECIFICITY_MIN_CLAIMS = 50
KEY_BONUS = {"primary": 0.4, "secondary": 0.2}
FN_THRESHOLD = 0.4
TEXT_THRESHOLD = 0.35


def function_specificity(claims: list[Claim], vocab: dict[str, Any]) -> dict[str, float]:
    """機能の特異度. 多くの見通しに付いている機能ほど小さく、少ない機能ほど大きくする.

    log((N+1)/(df+1)) を、使われている機能の df の中央値での値で割り、SPECIFICITY_RANGE に収める。
    N は見通しの数、df はその機能が付いた見通しの数。
    """
    n = len(claims)
    if n < SPECIFICITY_MIN_CLAIMS:  # 見通しが少ないと偏りを測れないので、重みを変えない
        return {k: 1.0 for k in vocab["functions"]}
    df = Counter(f for c in claims for f in set(c.functions))
    counts = sorted(d for d in df.values() if d > 0)  # 使われている機能の中での中央値を基準にする
    median = counts[len(counts) // 2] if counts else 0
    base = math.log((n + 1) / (median + 1)) if n > median else 1.0
    lo, hi = SPECIFICITY_RANGE
    return {k: round(min(hi, max(lo, math.log((n + 1) / (df.get(k, 0) + 1)) / base)), 2)
            for k in vocab["functions"]}


def score_claims(claims: list[Claim], vocab: dict[str, Any], seed: dict[str, Any],
                 fns: dict[str, dict[str, Any]] | None = None,
                 spec: dict[str, float] | None = None) -> list[dict[str, Any]]:
    """見通しごとに、シーズとの関係の強さ（relevance）と根拠の強さを掛けた得点を出す.

    関係の強さ = Σ(機能の重み × 特異度) / √(見通しの機能の数) + 0.5 × 文の一致
                 + 分野の一致 0.2 + 流れの一致（第 1 の見出し 0.4、2 つ目以降 0.2）
    機能の一致が FN_THRESHOLD 未満で、文の一致も無く、第 1 の見出しがシーズの流れに無いものは外す。
    """
    fns = fns if fns is not None else seed_functions(seed, vocab)
    spec = spec if spec is not None else function_specificity(claims, vocab)
    seed_text = " ".join(str(x) for x in [seed.get("name", ""), seed.get("description", ""),
                                           " ".join(str(n) for n in _as_list(seed.get("needs")))])
    sb = bigrams(seed_text)
    domains = set(_as_list(seed.get("tech_domains"))) | set(ipc_to_domains(_as_list(seed.get("ipc")), vocab))
    seed_keys = {k for k in _as_list(seed.get("trend_keys")) if k in vocab["trend_keys"]}
    out = []
    for c in claims:
        matched = [f for f in c.functions if f in fns]
        fn_score = sum(fns[f]["weight"] * spec.get(f, 1.0) for f in matched) / math.sqrt(max(len(c.functions), 1))
        text_sim = 0.0
        if sb:
            cb = bigrams(" ".join([str(c.meta.get("title", "")), " ".join(str(n) for n in _as_list(c.meta.get("needs"))),
                                   c.body]))
            text_sim = len(sb & cb) / len(sb)
        dom_bonus = 0.2 if domains & set(_as_list(c.meta.get("tech_domains"))) else 0.0
        keys = [str(k) for k in _as_list(c.meta.get("trend_keys"))]
        key_hit = [k for k in keys if k in seed_keys]
        primary_hit = bool(keys) and keys[0] in seed_keys
        key_bonus = KEY_BONUS["primary"] if primary_hit else (KEY_BONUS["secondary"] if key_hit else 0.0)
        # 機能の一致が弱く、文も合わず、第 1 の見出しも流れに合わないものは外す
        # （2 つ目以降の見出しの一致は、入ったものの加点だけにする）
        if fn_score < FN_THRESHOLD and text_sim < TEXT_THRESHOLD and not primary_hit:
            continue
        relevance = fn_score + 0.5 * text_sim + dom_bonus + key_bonus
        w_cert = float(vocab["certainty"].get(c.certainty, {}).get("weight", 0.3))
        w_ver = VERIFICATION_FACTOR.get(str(c.meta.get("verification")), 0.7)
        out.append({"claim": c, "matched": matched, "keys": key_hit, "relevance": round(relevance, 3),
                    "fn_score": round(fn_score, 3), "text_sim": round(text_sim, 3),
                    "score": round(relevance * w_cert * w_ver, 3)})
    return sorted(out, key=lambda r: (-r["score"], r["claim"].year))


TECH_STATUS = ["定着", "単発", "空白U", "空白IK", "不明"]
PSIM_CELLS = {
    ("合意", "空白U"): "★空隙（皆が要ると言い、誰も作っていない）",
    ("地域内合意", "空白U"): "★空隙（一つの地域で合意、技術の投資は無い）",
    ("合意", "空白IK"): "▲過剰期待（皆が要ると言うが、技術的に閉じているか枯れている）",
    ("分岐", "定着"): "先行投資（見方は割れているが、技術は既に一方へ賭けている）",
    ("合意", "定着"): "主戦場（差別化が難しい）",
    ("孤立", "空白U"): "ワイルドカード（少数説で、技術も無い）",
}


def forecast(claims: list[Claim], vocab: dict[str, Any], seed: dict[str, Any],
             table: dict[tuple[str, str], dict[str, Any]] | None = None, top: int = 8) -> dict[str, Any]:
    """シーズから、年代ごとの需要の見通し・分岐・地域の見方・PSIM の型を組み立てる."""
    table = table if table is not None else cdm_table(claims, vocab)
    ptable = cdm_table(claims, vocab, level="period")
    fns = seed_functions(seed, vocab)
    spec = function_specificity(claims, vocab)
    scored = score_claims(claims, vocab, seed, fns, spec)
    by_bucket: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for r in scored:
        by_bucket[r["claim"].bucket].append(r)

    rows = []
    for b in bucket_keys(vocab):
        rs = by_bucket.get(b, [])
        labels = Counter()
        regions = Counter()
        certs = Counter()
        for r in rs:
            c = r["claim"]
            labels[table.get((c.primary_key, b), {}).get("label", "孤立")] += 1
            regions[c.region] += 1
            certs[c.certainty] += 1
        rows.append({"bucket": b, "label": bucket_label(vocab, b), "n": len(rs),
                     "demand": round(sum(r["score"] for r in rs), 2), "cdm": dict(labels),
                     "regions": dict(regions), "certainty": dict(certs), "top": rs[:top]})

    # 分岐は時代ごとの判定で拾う（10 年ごとに分けると、支持と反対が別の年代に分かれて見えなくなる）
    dissent = []
    seen_keys = set()
    for r in scored:
        c = r["claim"]
        pk = period_of(vocab, c.bucket)
        key = (c.primary_key, pk)
        if key in seen_keys:
            continue
        entry = ptable.get(key)
        if entry and entry["label"] == "分岐":
            seen_keys.add(key)
            dissent.append({"trend_key": c.primary_key, "bucket": pk,
                            "statement": vocab["trend_keys"].get(c.primary_key, {}).get("statement", ""),
                            "support": entry["support"], "oppose": entry["oppose"]})

    matched_keys = {r["claim"].primary_key for r in scored}
    timing = [t for t in timing_dissent(claims, vocab=vocab) if t["trend_key"] in matched_keys]

    first_period = period_keys(vocab)[0]
    in_first = set(buckets_in(vocab, first_period))
    region_view: dict[str, Counter] = defaultdict(Counter)
    for r in scored:
        c = r["claim"]
        if c.bucket in in_first:
            region_view[c.region][c.stance] += 1

    psim = []
    status = seed.get("tech_status") or {}
    if status:
        for f, st in status.items():
            if f not in vocab["functions"]:
                continue
            cs = [r for r in scored if f in r["claim"].functions]
            cell_counts = Counter()
            for r in cs:  # 型は時代ごとの判定で付ける（方向の合意を見るため）
                c = r["claim"]
                lab = ptable.get((c.primary_key, period_of(vocab, c.bucket)), {}).get("label", "孤立")
                cell_counts[(lab, st)] += 1
            if not cs:
                cell = "◆技術押し（技術はあるが、見通しが語らない）" if st == "定着" else "判定不能（見通しにも技術にも無い）"
                psim.append({"function": f, "status": st, "cells": {}, "reading": cell})
                continue
            main = cell_counts.most_common(1)[0][0]
            psim.append({"function": f, "status": st, "cells": {f"{a}×{b}": n for (a, b), n in cell_counts.items()},
                         "reading": PSIM_CELLS.get(main, f"{main[0]}×{main[1]}")})

    # 行き先: 合う見通しの最初の見出しが、どのメインの部品（構成）か関連か
    rollup = main_rollup(claims, vocab, table, ptable)
    main_hits: dict[str, Counter] = defaultdict(Counter)
    for r in scored:
        for mm in mains_of(vocab, r["claim"].primary_key):
            main_hits[mm["main"]][mm["role"]] += 1
    mains = []
    for m, cnt in main_hits.items():
        ru = rollup.get(m, {})
        mains.append({"main": m, "statement": ru.get("statement", ""), "hits": dict(cnt),
                      "aligned_bucket": ru.get("aligned_bucket"), "aligned_period": ru.get("aligned_period"),
                      "bottleneck": ru.get("bottleneck", []), "contested": ru.get("contested", [])})
    mains.sort(key=lambda x: (-(x["hits"].get("メイン", 0) + x["hits"].get("構成", 0)), -sum(x["hits"].values()), x["main"]))

    first = next((row["bucket"] for row in rows if row["n"] >= 2), None)
    seed_keys = [k for k in _as_list(seed.get("trend_keys")) if k in vocab["trend_keys"]]
    key_counts = Counter(k for r in scored for k in r["keys"])
    return {"seed": seed, "functions": fns, "specificity": spec, "seed_keys": seed_keys, "key_counts": dict(key_counts),
            "rows": rows, "period_table": ptable, "region_period": first_period,
            "dissent": dissent, "timing": timing, "region_view": {k: dict(v) for k, v in region_view.items()},
            "psim": psim, "first_bucket": first, "n_matched": len(scored), "mains": mains}


def _label_text(e: dict[str, Any]) -> str:
    lab = e.get("label", "孤立")
    return lab + ("*" if e.get("weak_basis") and lab in ("合意", "地域内合意", "逆の合意") else "") \
        + ("†" if e.get("within_source") else "")


def _claim_line(r: dict[str, Any], table: dict[tuple[str, str], dict[str, Any]],
                ptable: dict[tuple[str, str], dict[str, Any]] | None = None,
                vocab: dict[str, Any] | None = None) -> str:
    c = r["claim"]
    e = table.get((c.primary_key, c.bucket), {})
    lab = _label_text(e)
    if ptable is not None and vocab is not None:
        pk = period_of(vocab, c.bucket)
        pe = ptable.get((c.primary_key, pk), {})
        if pk != c.bucket and pe and pe.get("label") != e.get("label", "孤立"):
            lab += f"／通し{_label_text(pe)}"
    pub = c.source.get("publisher", "")
    via = ", ".join(r["matched"]) or "なし"
    if r.get("keys"):
        via += f"／流れ {', '.join(r['keys'])}"
    return (f"- [{lab}] {c.meta.get('title')}（{c.year}年・{c.certainty}・{pub}・{c.region}）"
            f" 得点 {r['score']} — 機能 {via} — `{c.id}`")


def render_forecast(result: dict[str, Any], vocab: dict[str, Any],
                    table: dict[tuple[str, str], dict[str, Any]]) -> str:
    """forecast の結果を Markdown にする."""
    seed = result["seed"]
    lines = [f"# 見通しとの突き合わせ: {seed.get('name', '（名前なし）')}", ""]
    if seed.get("description"):
        lines += [str(seed["description"]).strip(), ""]
    spec = result.get("specificity", {})
    lines += ["## 突き合わせに使った機能", "",
              "特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。", "",
              "| 機能 | 重み | 特異度 | 理由 |", "|---|---|---|---|"]
    for f, d in sorted(result["functions"].items(), key=lambda x: -x[1]["weight"] * spec.get(x[0], 1.0)):
        lines.append(f"| {vocab['functions'][f]['label']}（`{f}`） | {d['weight']} | {spec.get(f, 1.0)} | {'、'.join(d['reasons'])} |")
    if result.get("seed_keys"):
        lines += ["", "## 突き合わせに使った流れ", "", "| 流れ | 主流の見方 | 一致した見通し |", "|---|---|---|"]
        for k in result["seed_keys"]:
            lines.append(f"| `{k}` | {vocab['trend_keys'][k]['statement']} | {result['key_counts'].get(k, 0)} |")
    lines += ["", f"合う見通しは {result['n_matched']} 件。"
              f"需要が 2 件以上の見通しで示される最初の年代: {bucket_label(vocab, result['first_bucket']) if result['first_bucket'] else 'なし'}。", ""]

    if result.get("mains"):
        lines += ["## 行き先（メインのメガトレンド）", "",
                  "合う見通しの最初の流れの見出しが、どのメインの部品（構成）か関連かを数えた。"
                  "部品がそろう年代は、部品のサブシナリオがすべて合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。"
                  "合意に達しない部品があれば「—」。", "",
                  "| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | ボトルネック | 見方が割れる部品 |",
                  "|---|---|---|---|---|---|"]
        for mm in result["mains"]:
            h = mm["hits"]
            ab = bucket_label(vocab, mm["aligned_bucket"]) if mm["aligned_bucket"] else "—"
            bn = "、".join(f"`{b['key']}`（{b['reason']}）" for b in mm["bottleneck"]) or "—"
            ct = "、".join(f"`{k}`" for k in mm["contested"]) or "—"
            lines.append(f"| `{mm['main']}` | {mm['statement']} | {h.get('メイン', 0)}・{h.get('構成', 0)}・{h.get('関連', 0)} | "
                         f"{ab} | {bn} | {ct} |")
        lines.append("")

    lines += ["## 年代ごとの需要の見通し", "",
              "得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。", "",
              "| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |", "|---|---|---|---|---|---|---|"]
    for row in result["rows"]:
        if row["n"] == 0:
            continue
        cdm = row["cdm"]
        regions = "、".join(f"{k}{v}" for k, v in sorted(row["regions"].items(), key=lambda x: -x[1]))
        lines.append(f"| {row['label']} | {row['n']} | {row['demand']} | {cdm.get('合意', 0) + cdm.get('地域内合意', 0)} | "
                     f"{cdm.get('分岐', 0)} | {cdm.get('孤立', 0)} | {regions} |")
    empty = [row["label"] for row in result["rows"] if row["n"] == 0]
    if empty:
        lines += ["", f"合う見通しが無い年代（沈黙）: {'、'.join(empty)}"]

    for row in result["rows"]:
        if not row["top"]:
            continue
        lines += ["", f"## {row['label']}: 上位の見通し", ""]
        lines += [_claim_line(r, table, result.get("period_table"), vocab) for r in row["top"]]

    if result["dissent"]:
        lines += ["", "## 分岐している論点（不確実性。ここが signpost の候補）", ""]
        for d in result["dissent"][:10]:
            lines.append(f"- **{d['trend_key']}**（{bucket_label(vocab, d['bucket'])}）: 主流「{d['statement']}」"
                         f" — 支持 {', '.join(d['support'])} ／ 反対 {', '.join(d['oppose'])}")
    if result["timing"]:
        lines += ["", "## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）", ""]
        for t in result["timing"][:10]:
            lines.append(f"- **{t['trend_key']}**（{t['scope']}・{t['direction']}）: 早い {t['earliest'][0]}年（{t['earliest'][2]}）"
                         f"〜 遅い {t['latest'][0]}年（{t['latest'][2]}）、差 {t['spread']} 年")
    if result["region_view"]:
        lines += ["", f"## 出典の地域ごとの見方（{bucket_label(vocab, result['region_period'])}）", "", "| 地域 | 支持 | 反対 | 条件付き |", "|---|---|---|---|"]
        for region in MAIN_REGIONS + ["その他"]:
            v = result["region_view"].get(region)
            if v:
                lines.append(f"| {region} | {v.get('支持', 0)} | {v.get('反対', 0)} | {v.get('条件付き', 0)} |")
    if result["psim"]:
        lines += ["", "## 二重型付け（見通しの型 × 技術の状態）", "", "| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |", "|---|---|---|---|"]
        for p in result["psim"]:
            cells = "、".join(f"{k} {v}" for k, v in p["cells"].items()) or "—"
            lines.append(f"| {vocab['functions'][p['function']]['label']} | {p['status']} | {cells} | {p['reading']} |")
    lines += ["", "## 読み方の注意", "",
              "- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。",
              "- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える"
              "（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。",
              "- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。"
              "前提しだいで向きが変わることを出典自身が示している。",
              "- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。",
              "- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、"
              "行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。",
              "- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。"]
    return "\n".join(lines) + "\n"
