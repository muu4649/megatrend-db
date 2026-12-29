"""メガトレンド・データベースの共通処理.

読み込み・検査・合意と分岐の判定・突き合わせを 1 か所にまとめる。
scripts/check.py（検査と一覧の生成）と scripts/mtdb.py（突き合わせの CLI）から使う。

データは 3 段: 出典（sources/<id>.yaml、シナリオの一覧を持つ）→ 見通し（claims/<年代>/<id>.md、
source_id と scenario_id で出典のシナリオを指す）→ 判定（流れ×年代の升目）。
"""
from __future__ import annotations

import csv
import io
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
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
    "conditions", "trend_keys", "stance", "needs", "functions", "source_id", "scenario_id", "verification",
    "collected_by", "updated",
]
SOURCE_REQUIRED = ["id", "title", "publisher", "publisher_type", "region", "year", "url", "accessed", "language",
                   "scenarios"]
SOURCE_FIELDS = SOURCE_REQUIRED[:-1] + ["country", "series", "edition", "other_urls", "archive_url", "license",
                                        "supersedes", "superseded_by", "note", "scenarios"]
SCENARIO_FIELDS = ["id", "type", "name", "note"]
LOCATOR_FIELDS = ["title", "url", "year", "page"]
VIEWS = ["見込み", "幅", "目標"]
BODY_SECTIONS = ["## 見通し", "## 根拠と前提", "## 技術・事業への含意"]
ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
COLLECTOR_RE = re.compile(r"^[a-z]+(?:-[a-z0-9]+)*$")
FIRST_PERSON = ["筆者", "私は", "私の", "記憶している", "記憶では"]
# URL の中の /home/ は除く（直前がホスト名の文字なら手元のパスではない）
PERSONAL_RE = re.compile(r"(?<![A-Za-z0-9.])/Users/[A-Za-z]|(?<![A-Za-z0-9.])/home/[a-z]|C:\\\\Users|[\w.+-]+@[\w-]+\.[a-z]{2,}")

# 合意の根拠が、目標・シナリオ・推測だけのものを見分けるための「予測の側の確度」
STRONG_CERTAINTY = {"確定", "準確定", "モデル予測", "専門家予測"}
CDM_LABELS = ["合意", "地域内合意", "逆の合意", "分岐", "孤立", "見込みなし", "沈黙"]
CDM_SHORT = {"合意": "合", "地域内合意": "域", "逆の合意": "逆", "分岐": "分", "孤立": "孤", "見込みなし": "無",
             "沈黙": "黙"}
# 判定の規則の版. 規則（数え方・閾値）を変えたら上げ、dist/cdm.json に書く
RULE_VERSION = "2.0"
# 根拠の量と一致の度合い（IPCC の AR5 の手引きと IPBES の four-box model に倣う）
EVIDENCE_LEVELS = ["限られる", "中程度", "十分"]
AGREEMENT_LEVELS = ["低い", "中程度", "高い"]
BOXES = ["確立", "暫定", "未決", "決め手なし"]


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
    v["scenario_types"] = load_scenario_types(root)
    return v


def load_scenario_types(root: Path = ROOT) -> dict[str, dict[str, Any]]:
    """vocab/scenario_types.yaml（シナリオの型と見方）."""
    path = root / "vocab/scenario_types.yaml"
    if not path.exists():
        return {}
    return {t["key"]: t for t in _load_yaml(path)["scenario_types"]}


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
    src: dict[str, Any] = field(default_factory=dict)   # source_id が指す出典（sources/<id>.yaml）
    scen: dict[str, Any] = field(default_factory=dict)  # scenario_id が指す、出典のシナリオ
    view: str = ""                                      # シナリオの型から決まる見方（見込み・幅・目標）

    @property
    def id(self) -> str:
        return str(self.meta.get("id", ""))

    @property
    def bucket(self) -> str:
        return str(self.meta.get("bucket", ""))

    @property
    def source(self) -> dict[str, Any]:
        return {k: v for k, v in self.src.items() if not str(k).startswith("_")}

    @property
    def source_id(self) -> str:
        return str(self.meta.get("source_id", ""))

    @property
    def scenario_id(self) -> str:
        return str(self.meta.get("scenario_id", ""))

    @property
    def scenario_type(self) -> str:
        return str(self.scen.get("type", ""))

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


def source_paths(root: Path = ROOT) -> list[Path]:
    return sorted(p for p in (root / "sources").glob("*.yaml") if not p.name.startswith("_"))


def load_sources(root: Path = ROOT) -> tuple[dict[str, dict[str, Any]], list[str]]:
    """sources/ の出典を読み込む. 読めなかったものは理由を返す. 値の _path は読み込んだファイル."""
    sources: dict[str, dict[str, Any]] = {}
    errors: list[str] = []
    for p in source_paths(root):
        rel = p.relative_to(root).as_posix()
        try:
            d = _load_yaml(p)
        except yaml.YAMLError as ex:
            errors.append(f"{rel}: YAML を読めません: {str(ex).splitlines()[0]}")
            continue
        if not isinstance(d, dict):
            errors.append(f"{rel}: 出典は辞書にします")
            continue
        sid = str(d.get("id") or p.stem)
        if sid in sources:
            errors.append(f"{rel}: 出典の id が {sources[sid]['_path']} と重複しています")
            continue
        d["_path"] = rel
        sources[sid] = d
    return sources, errors


def attach_sources(claims: list[Claim], sources: dict[str, dict[str, Any]],
                   types: dict[str, dict[str, Any]]) -> None:
    """見通しに、source_id の出典・scenario_id のシナリオ・型から決まる見方を付ける."""
    for c in claims:
        s = sources.get(c.source_id)
        c.src = s or {}
        c.scen = next((x for x in (s or {}).get("scenarios") or []
                       if isinstance(x, dict) and str(x.get("id")) == c.scenario_id), {})
        c.view = str(types.get(c.scenario_type, {}).get("view", ""))


def load_claims(root: Path = ROOT) -> tuple[list[Claim], list[str]]:
    """claims/ の全件を読み込み、出典とシナリオを付ける. 読めなかったものは理由を返す."""
    claims, errors = [], []
    for p in claim_paths(root):
        meta, body, err = split_front_matter(p.read_text(encoding="utf-8"))
        rel = p.relative_to(root).as_posix()
        if err:
            errors.append(f"{rel}: {err}")
            continue
        claims.append(Claim(path=p, meta=meta, body=body))
    sources, serr = load_sources(root)
    attach_sources(claims, sources, load_scenario_types(root))
    return claims, errors + serr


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

        if "scenario" in m:
            e("scenario は使いません。シナリオは sources/<出典>.yaml の scenarios に書き、scenario_id で指します")
        if "source" in m:
            e("source は使いません。出典は sources/<出典>.yaml に書き、source_id で指します")
        loc = m.get("locator")
        if loc is not None:
            if not isinstance(loc, dict):
                e("locator は辞書（title・url・year・page）にします")
            else:
                for k in loc:
                    if k not in LOCATOR_FIELDS:
                        e(f"locator の項目が分かりません: {k}（{'・'.join(LOCATOR_FIELDS)}）")
                if loc.get("url") and not str(loc["url"]).startswith(("http://", "https://")):
                    e(f"locator.url が URL ではありません: {loc['url']}")
                if loc.get("year") is not None and not isinstance(loc.get("year"), int):
                    e(f"locator.year は整数にします: {loc.get('year')}")
        if c.source_id and not c.src:
            e(f"source_id の出典が sources/ にありません: {c.source_id}")
        elif c.scenario_id and not c.scen:
            e(f"scenario_id が出典 {c.source_id} の scenarios にありません: {c.scenario_id}")
        elif c.scen and not c.view:
            e(f"シナリオ {c.source_id}/{c.scenario_id} の型が vocab/scenario_types.yaml にありません: {c.scenario_type}")
        cert = m.get("certainty")
        if cert == "計画・目標" and c.view and c.view != "目標":
            e(f"確度が計画・目標なのに、シナリオの型（{c.scenario_type}）が目標の見方ではありません")
        if c.scenario_type == "計画・目標" and cert and cert != "計画・目標":
            w(f"シナリオの型が計画・目標なのに、確度が {cert} です")
        if cert == "シナリオ" and c.view == "見込み" and c.scenario_type != "シナリオの幅":
            e(f"確度がシナリオなのに、シナリオの型（{c.scenario_type}）が見込みの側です。"
              "中心の推計・現行政策ならモデル予測にします")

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
    sources, _ = load_sources(root)
    se, sw = validate_sources(sources, claims, vocab)
    errors += se
    warnings += sw
    # 同じ機関のまとめ（vocab/publishers.yaml）: 使われていない略称と、まとめ先がさらにまとめられる連鎖
    aliases = publisher_aliases(root)
    used = {_publisher_abbr(str(c.source.get("publisher") or "")) for c in claims}
    for src, dst in sorted(aliases.items()):
        if src not in used:
            warnings.append(f"vocab/publishers.yaml: {src} を使う見通しがありません（{src} → {dst}）")
        if dst in aliases:
            errors.append(f"vocab/publishers.yaml: まとめ先 {dst} がさらにまとめられています（{src} → {dst} → {aliases[dst]}）")
    return errors, warnings


def validate_sources(sources: dict[str, dict[str, Any]], claims: list[Claim],
                     vocab: dict[str, Any]) -> tuple[list[str], list[str]]:
    """sources/ の出典を検査し、(誤り, 注意) を返す."""
    errors: list[str] = []
    warnings: list[str] = []
    types = vocab.get("scenario_types") or {}
    used_src = Counter(c.source_id for c in claims)
    used_scen = Counter((c.source_id, c.scenario_id) for c in claims)
    for sid, s in sorted(sources.items()):
        rel = s.get("_path", f"sources/{sid}.yaml")
        e = lambda msg: errors.append(f"{rel}: {msg}")  # noqa: E731
        w = lambda msg: warnings.append(f"{rel}: {msg}")  # noqa: E731
        for k in SOURCE_REQUIRED:
            if s.get(k) in (None, "", []):
                e(f"必須の {k} がありません")
        for k in s:
            if not str(k).startswith("_") and k not in SOURCE_FIELDS:
                e(f"出典の項目が分かりません: {k}（{'・'.join(SOURCE_FIELDS)}）")
        if not ID_RE.match(sid):
            e(f"id は英小文字・数字・ハイフンだけにします: {sid}")
        if Path(rel).stem != sid:
            e(f"id とファイル名が違います: {sid}")
        if s.get("publisher_type") and s["publisher_type"] not in PUBLISHER_TYPES:
            e(f"publisher_type の値が不正です: {s['publisher_type']}")
        if "。" in str(s.get("publisher") or ""):
            w("publisher に注記があります。発行元は「日本語名（略称）」で終え、著者・報道の経路は見通しの本文に書きます")
        if s.get("region") and s["region"] not in SOURCE_REGIONS:
            e(f"region の値が不正です: {s['region']}")
        for k in ("url", "archive_url"):
            if s.get(k) and not str(s[k]).startswith(("http://", "https://")):
                e(f"{k} が URL ではありません: {s[k]}")
        for u in _as_list(s.get("other_urls")):
            if not str(u).startswith(("http://", "https://")):
                e(f"other_urls に URL ではないものがあります: {u}")
        if s.get("accessed") and not _is_date(s["accessed"]):
            e(f"accessed は YYYY-MM-DD にします: {s['accessed']}")
        if s.get("year") is not None and not isinstance(s.get("year"), int):
            e(f"year は整数にします: {s.get('year')}")
        for k in ("supersedes", "superseded_by"):
            for x in _as_list(s.get(k)):
                if str(x) not in sources:
                    e(f"{k} の出典が sources/ にありません: {x}")
        scen = s.get("scenarios")
        if scen is not None and not isinstance(scen, list):
            e("scenarios はリストにします")
            scen = []
        seen: set[str] = set()
        for x in scen or []:
            if not isinstance(x, dict):
                e("scenarios の 1 つずつは辞書（id・type・name）にします")
                continue
            xid = str(x.get("id") or "")
            if not ID_RE.match(xid):
                e(f"シナリオの id は英小文字・数字・ハイフンだけにします: {xid}")
            if xid in seen:
                e(f"シナリオの id が重複しています: {xid}")
            seen.add(xid)
            if x.get("type") not in types:
                e(f"シナリオ {xid} の type が vocab/scenario_types.yaml にありません: {x.get('type')}")
            if not x.get("name"):
                e(f"シナリオ {xid} に name がありません")
            for k in x:
                if k not in SCENARIO_FIELDS:
                    e(f"シナリオ {xid} の項目が分かりません: {k}（{'・'.join(SCENARIO_FIELDS)}）")
            if xid and not used_scen.get((sid, xid)):
                w(f"シナリオ {xid} を指す見通しがありません")
        if not used_src.get(sid):
            w("この出典を指す見通しがありません")
    return errors, warnings


# ---------------------------------------------------------------------------
# 合意・分岐・孤立・沈黙
# ---------------------------------------------------------------------------

def _side(stances: set[str]) -> str:
    """立場の集まりを 1 つの向きにする. 条件付きは支持の側に数える（v1 から同じ）."""
    sup = bool(stances & {"支持", "条件付き"})
    opp = "反対" in stances
    return "混在" if sup and opp else ("反対" if opp else "支持")


def _empty_cell(label: str) -> dict[str, Any]:
    return {"label": label, "weak_basis": False, "within_source": False, "n": 0, "publishers": [], "support": [],
            "oppose": [], "regions": [], "claims": [], "views": {}, "votes": {}, "n_votes": 0, "evidence": None,
            "agreement": None, "share": None, "majority": None, "box": None, "goal": {"support": [], "oppose": []},
            "goal_gap": False, "range": {"publishers": [], "split": False}, "label_v1": label,
            "within_source_v1": False, "rule_version": RULE_VERSION}


def _label_v1(cs: list[Claim]) -> tuple[str, bool]:
    """v1 の規則（見方を分けず、目標とシナリオも 1 発行元 1 票に数える）での判定. 互換のために残す."""
    support = {c.publisher for c in cs if c.stance in ("支持", "条件付き")}
    oppose = {c.publisher for c in cs if c.stance == "反対"}
    regions = {c.region for c in cs if c.stance in ("支持", "条件付き")}
    if oppose and support:
        label = "分岐"
    elif oppose:
        label = "逆の合意" if len(oppose) >= 3 else "孤立"
    elif len(support) >= 3:
        label = "合意" if len(regions) >= 2 else "地域内合意"
    else:
        label = "孤立"
    return label, label == "分岐" and oppose <= support


def cdm_table(claims: list[Claim], vocab: dict[str, Any], level: str = "bucket") -> dict[tuple[str, str], dict[str, Any]]:
    """流れの見出し（最初の trend_keys）と年代の組ごとに判定する（規則 v2.0）.

    level="bucket" は年代（2080 年までは 10 年単位）ごと、level="period" は時代（21 世紀後半をまとめる）ごと。

    票の数え方:
      - 1 発行元 1 票。票は見込みの見通し（シナリオの型の見方が「見込み」）から作る。
      - 見込みが無い発行元でも、幅の見通しが 2 つ以上のシナリオにあり、向きがそろうなら
        「シナリオの幅で一致」として 1 票にする。向きが割れる・シナリオが 1 つだけなら票にしない。
      - 目標の見通しは票にせず、目標の側（goal）に別に数える。
    判定（label）は v1 と同じ決め方を票に当てたもの:
      支持と反対の両方 → 分岐（反対がどれも支持と同じ発行元なら within_source）、反対だけ → 3 発行元以上で逆の合意、
      支持が 3 発行元以上 → 2 地域以上で合意・1 地域で地域内合意、それ以外 → 孤立、票が無い → 見込みなし。
    根拠の量（evidence）と一致の度合い（agreement）は別の軸:
      evidence: 票 5 以上・地域 3 以上・強い確度を含む → 十分、票 3 以上・地域 2 以上 → 中程度、それ以外 → 限られる。
      agreement: 多い側の割合（混在は両側に 0.5）が 0.8 以上 → 高い、0.6 以上 → 中程度、それ未満 → 低い。票 1 は測らない。
      box: 一致が高く根拠が十分 → 確立、一致が高く根拠が足りない → 暫定、
           一致が高くなく根拠が中程度以上 → 未決、それ以外 → 決め手なし。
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
        by_pub: dict[str, list[Claim]] = defaultdict(list)
        for c in cs:
            by_pub[c.publisher].append(c)
        votes: dict[str, dict[str, Any]] = {}
        goal: dict[str, str] = {}
        rng: dict[str, set[str]] = {}
        for pub, pcs in by_pub.items():
            expect = [c for c in pcs if c.view == "見込み"]
            width = [c for c in pcs if c.view == "幅"]
            target = [c for c in pcs if c.view == "目標"]
            if expect:
                votes[pub] = {"side": _side({c.stance for c in expect}), "via": "見込み", "claims": expect}
            elif len({c.scenario_id for c in width}) >= 2 and _side({c.stance for c in width}) != "混在":
                votes[pub] = {"side": _side({c.stance for c in width}), "via": "シナリオの幅で一致", "claims": width}
            if width:
                rng[pub] = {_side({c.stance}) for c in width}
            if target:
                goal[pub] = _side({c.stance for c in target})
        support = {p for p, v in votes.items() if v["side"] in ("支持", "混在")}
        oppose = {p for p, v in votes.items() if v["side"] in ("反対", "混在")}
        vote_claims = [c for v in votes.values() for c in v["claims"]]
        sup_regions = {c.region for p in support for c in votes[p]["claims"] if c.stance in ("支持", "条件付き")}
        if not votes:
            label = "見込みなし"
        elif oppose and support:
            label = "分岐"
        elif oppose:
            label = "逆の合意" if len(oppose) >= 3 else "孤立"
        elif len(support) >= 3:
            label = "合意" if len(sup_regions) >= 2 else "地域内合意"
        else:
            label = "孤立"
        if label == "逆の合意":
            backing = [c for c in vote_claims if c.stance == "反対"]
        else:
            backing = [c for c in vote_claims if c.stance in ("支持", "条件付き")]
        weak = bool(backing) and not any(c.certainty in STRONG_CERTAINTY for c in backing)
        n_votes = len(votes)
        vote_regions = {c.region for c in vote_claims}
        if not n_votes:
            evidence = None
        elif n_votes >= 5 and len(vote_regions) >= 3 and any(c.certainty in STRONG_CERTAINTY for c in vote_claims):
            evidence = "十分"
        elif n_votes >= 3 and len(vote_regions) >= 2:
            evidence = "中程度"
        else:
            evidence = "限られる"
        sides = Counter(v["side"] for v in votes.values())
        pos = sides["支持"] + 0.5 * sides["混在"]
        neg = sides["反対"] + 0.5 * sides["混在"]
        share = round(max(pos, neg) / n_votes, 2) if n_votes >= 2 else None
        majority = None if not n_votes else ("支持" if pos > neg else "反対" if neg > pos else "拮抗")
        if share is None:
            agreement = None
        else:
            agreement = "高い" if share >= 0.8 else "中程度" if share >= 0.6 else "低い"
        if not n_votes:
            box = None
        elif agreement == "高い":
            box = "確立" if evidence == "十分" else "暫定"
        elif agreement is not None and evidence in ("十分", "中程度"):
            box = "未決"
        else:
            box = "決め手なし"
        goal_sup = sorted(p for p, s in goal.items() if s in ("支持", "混在"))
        goal_opp = sorted(p for p, s in goal.items() if s in ("反対", "混在"))
        range_sides = {s for ss in rng.values() for s in ss}
        label_v1, within_v1 = _label_v1(cs)
        table[key] = {
            "label": label,
            "weak_basis": weak,
            # 分岐のうち、反対がどれも支持と同じ発行元（範囲・地域の違いなど）で、発行元どうしは割れていないもの
            "within_source": label == "分岐" and oppose <= support,
            "n": len(cs),
            "publishers": sorted(by_pub),
            "support": sorted(support),
            "oppose": sorted(oppose),
            "regions": sorted({c.region for c in cs}),
            "claims": sorted(c.id for c in cs),
            "views": dict(Counter(c.view or "不明" for c in cs)),
            "votes": {p: {"side": v["side"], "via": v["via"], "claims": sorted(c.id for c in v["claims"])}
                      for p, v in sorted(votes.items())},
            "n_votes": n_votes,
            "evidence": evidence,
            "agreement": agreement,
            "share": share,
            "majority": majority,
            "box": box,
            "goal": {"support": goal_sup, "oppose": goal_opp},
            # 目標と見込みのずれ: 目標を掲げる発行元があるのに、見込みが合意に達していない
            "goal_gap": bool(goal_sup) and label not in ("合意", "地域内合意"),
            "range": {"publishers": sorted(rng), "split": {"支持", "反対"} <= range_sides or "混在" in range_sides},
            "label_v1": label_v1,
            "within_source_v1": within_v1,
            "rule_version": RULE_VERSION,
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
                table[(tk, b)] = _empty_cell("沈黙")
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
    合意は見込みの票で数える（cdm_table の規則 v2）。aligned_bucket_v1 は、目標とシナリオも票に数える
    v1 の規則で同じ決め方をしたもので、目標に頼ってそろって見えていた年代が分かる。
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

    def first(key: str, tbl: dict[tuple[str, str], dict[str, Any]], order: list[str],
              field: str = "label") -> str | None:
        return next((b for b in order if tbl.get((key, b), {}).get(field) == "合意"), None)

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
            "first_consensus_v1": first(key, table, border, "label_v1"),
            "first_consensus_period_v1": first(key, ptable, porder, "label_v1"),
            "views": dict(Counter(c.view or "不明" for c in cs)),
            "goal_gap_periods": [p for p in porder if ptable.get((key, p), {}).get("goal_gap")],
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
            return "同じ発行元の中で向きが分かれ、合意に達しない"
        live = [e for e in entries if e["label"] != "沈黙"]
        if live and all(e["label"] == "見込みなし" for e in live):
            return "見通しが目標かシナリオの 1 つだけで、見込みが無い"
        if any(e["goal"]["support"] for e in live):
            return "見込みを述べる発行元が足りない（目標はある）"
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
            "aligned_bucket_v1": aligned(parts, "first_consensus_v1", border),
            "aligned_period_v1": aligned(parts, "first_consensus_period_v1", porder),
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
    rec["source"] = _plain(c.source)
    rec["source"].pop("scenarios", None)
    rec["scenario"] = {"id": c.scenario_id, "type": c.scenario_type, "view": c.view, "name": c.scen.get("name")}
    rec["path"] = c.path.relative_to(c.path.parents[2]).as_posix()
    rec["body"] = c.body.strip()
    if vocab is not None:
        rec["period"] = period_of(vocab, c.bucket)
        rec["main_trends"] = [m["main"] for m in mains_of(vocab, c.primary_key)]
    if table is not None and c.primary_key:
        rec["cdm"] = table.get((c.primary_key, c.bucket), {}).get("label")
        rec["cdm_v1"] = table.get((c.primary_key, c.bucket), {}).get("label_v1")
    if ptable is not None and vocab is not None and c.primary_key:
        rec["cdm_period"] = ptable.get((c.primary_key, period_of(vocab, c.bucket)), {}).get("label")
    return rec


CSV_COLUMNS = [
    "id", "bucket", "period", "target_year", "title", "kind", "certainty", "direction", "stance", "cdm", "cdm_period",
    "cdm_v1", "source_id", "scenario_id", "scenario_type", "view", "scope",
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
            "cdm_v1": r.get("cdm_v1"), "source_id": r.get("source_id"), "scenario_id": r.get("scenario_id"),
            "scenario_type": (r.get("scenario") or {}).get("type"), "view": (r.get("scenario") or {}).get("view"),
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


def _csv(columns: list[str], rows: list[dict[str, Any]]) -> str:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=columns)
    w.writeheader()
    for r in rows:
        w.writerow({k: ("|".join(str(x) for x in v) if isinstance(v, list) else v) for k, v in r.items() if k in columns})
    return buf.getvalue()


SOURCE_COLUMNS = ["id", "title", "publisher", "publisher_type", "region", "country", "year", "series", "edition",
                  "url", "archive_url", "accessed", "language", "license", "supersedes", "superseded_by",
                  "scenarios", "claims"]
SCENARIO_COLUMNS = ["source_id", "scenario_id", "type", "view", "name", "claims"]


def sources_rows(claims: list[Claim], sources: dict[str, dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """出典の表とシナリオの表（配布用）."""
    n_src = Counter(c.source_id for c in claims)
    n_scen = Counter((c.source_id, c.scenario_id) for c in claims)
    types = {c.scenario_type: c.view for c in claims}
    srows, crows = [], []
    for sid, s in sorted(sources.items()):
        row = {k: _plain(s.get(k)) for k in SOURCE_COLUMNS if k not in ("scenarios", "claims")}
        row["scenarios"] = [x.get("id") for x in s.get("scenarios") or []]
        row["claims"] = n_src.get(sid, 0)
        srows.append(row)
        for x in s.get("scenarios") or []:
            crows.append({"source_id": sid, "scenario_id": x.get("id"), "type": x.get("type"),
                          "view": types.get(x.get("type"), ""), "name": x.get("name"),
                          "claims": n_scen.get((sid, x.get("id")), 0)})
    return srows, crows


CDM_COLUMNS = ["level", "trend_key", "unit", "label", "within_source", "weak_basis", "label_v1", "n", "n_votes",
               "evidence", "agreement", "share", "majority", "box", "goal_support", "goal_gap", "range_split",
               "support", "oppose", "rule_version"]


def cdm_rows(table: dict[tuple[str, str], dict[str, Any]], ptable: dict[tuple[str, str], dict[str, Any]]) -> list[dict[str, Any]]:
    """判定の升目を平らな表にする（配布用）."""
    rows = []
    for level, tbl in (("bucket", table), ("period", ptable)):
        for (k, u), e in sorted(tbl.items()):
            rows.append({"level": level, "trend_key": k, "unit": u, "label": e["label"],
                         "within_source": e.get("within_source"), "weak_basis": e.get("weak_basis"),
                         "label_v1": e.get("label_v1"), "n": e["n"], "n_votes": e.get("n_votes"),
                         "evidence": e.get("evidence"), "agreement": e.get("agreement"), "share": e.get("share"),
                         "majority": e.get("majority"), "box": e.get("box"),
                         "goal_support": len(e.get("goal", {}).get("support") or []), "goal_gap": e.get("goal_gap"),
                         "range_split": (e.get("range") or {}).get("split"), "support": e["support"],
                         "oppose": e["oppose"], "rule_version": e.get("rule_version")})
    return rows


QUANTITY_COLUMNS = ["claim_id", "source_id", "scenario_id", "scenario_type", "view", "trend_key", "scope", "target_year",
                    "stance", "value", "low", "high", "unit", "baseline"]


def quantity_rows(claims: list[Claim]) -> list[dict[str, Any]]:
    """数値のある見通しを、1 行 1 値の縦長の表にする（配布用）. 単位はそろえていない（出典の書き方のまま）."""
    rows = []
    for c in sorted(claims, key=lambda c: (c.year, c.id)):
        q = c.meta.get("quantity")
        if not isinstance(q, dict) or all(q.get(k) is None for k in ("value", "low", "high")):
            continue
        rows.append({"claim_id": c.id, "source_id": c.source_id, "scenario_id": c.scenario_id,
                     "scenario_type": c.scenario_type, "view": c.view, "trend_key": c.primary_key,
                     "scope": c.meta.get("scope"), "target_year": c.year, "stance": c.stance,
                     "value": q.get("value"), "low": q.get("low"), "high": q.get("high"), "unit": q.get("unit"),
                     "baseline": _plain(q.get("baseline"))})
    return rows


# ---------------------------------------------------------------------------
# 公開の形（JSON Schema・Data Package）. check.py --index が vocab から作るので、語彙と食い違わない

DATA_VERSION = "2.0.0"   # データの版（SemVer）. 形・語の意味・判定の規則を変えたら MAJOR、項目・語の追加は MINOR
REPO_URL = "https://github.com/muu4649/megatrend-db"
RAW_URL = "https://raw.githubusercontent.com/muu4649/megatrend-db/main"
_DATE_RE = r"^\d{4}-\d{2}-\d{2}$"
_URL_RE = r"^https?://"


def _nullable(schema: dict[str, Any]) -> dict[str, Any]:
    return {"anyOf": [schema, {"type": "null"}]}


def claim_json_schema(vocab: dict[str, Any]) -> dict[str, Any]:
    """見通し 1 件の front matter の JSON Schema（日付は文字列にした JSON の形で検査する）."""
    slug = {"type": "string", "pattern": ID_RE.pattern}
    num = _nullable({"type": "number"})
    props: dict[str, Any] = {
        "id": {**slug, "description": "ファイル名と同じ。<出典の id>-<target_year>-<内容>"},
        "title": {"type": "string", "minLength": 1, "description": "見通しを 1 文で（数値が成り立つ前提を含む）"},
        "title_en": {"type": "string"},
        "kind": {"enum": KINDS},
        "certainty": {"enum": list(vocab["certainty"]), "description": "根拠の強さ（vocab/certainty.yaml）"},
        "target_year": {"type": "integer"},
        "year_range": _nullable({"type": "array", "items": {"type": "integer"}, "minItems": 2, "maxItems": 2}),
        "bucket": {"enum": bucket_keys(vocab)},
        "scope": {"type": "string", "minLength": 1},
        "domain": {"type": "array", "items": {"enum": DOMAINS}, "minItems": 1},
        "direction": {"enum": DIRECTIONS},
        "quantity": _nullable({"type": "object", "additionalProperties": False,
                               "properties": {"value": num, "unit": {"type": "string"}, "low": num, "high": num,
                                              "baseline": _nullable({"type": "string"})}}),
        "conditions": {"type": "string", "minLength": 1},
        "trend_keys": {"type": "array", "items": {"enum": list(vocab["trend_keys"])}, "minItems": 1, "maxItems": 3},
        "stance": {"enum": STANCES},
        "trend_keys_proposed": {"type": "array", "items": {"type": "string"}},
        "needs": {"type": "array", "items": {"type": "string"}, "minItems": 1},
        "functions": {"type": "array", "items": {"enum": list(vocab["functions"])}, "minItems": 1},
        "tech_domains": {"type": "array", "items": {"enum": list(vocab["tech_domains"])}},
        "source_id": {**slug, "description": "sources/<id>.yaml の id"},
        "scenario_id": {**slug, "description": "出典の scenarios の id"},
        "locator": {"type": "object", "additionalProperties": False,
                    "properties": {"title": {"type": "string"}, "url": {"type": "string", "pattern": _URL_RE},
                                   "year": {"type": "integer"}, "page": {"type": ["string", "integer"]}}},
        "verification": {"enum": VERIFICATIONS},
        "collected_by": {"type": "string", "pattern": COLLECTOR_RE.pattern},
        "updated": {"type": "string", "pattern": _DATE_RE},
    }
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": f"{RAW_URL}/schema/claim.schema.json",
            "title": "megatrend-db の見通し（claims/<年代>/<id>.md の front matter）",
            "description": "scripts/check.py --index が vocab/ から作る。手で直さない。出典・シナリオの指し先、bucket と target_year の対応、"
                           "確度とシナリオの型の組み合わせなど、宣言で書けない検査は scripts/check.py が行う。",
            "type": "object", "required": REQUIRED, "additionalProperties": False, "properties": props}


def source_json_schema(vocab: dict[str, Any]) -> dict[str, Any]:
    """出典 1 件（sources/<id>.yaml）の JSON Schema."""
    slug = {"type": "string", "pattern": ID_RE.pattern}
    text = _nullable({"type": "string"})
    url = {"type": "string", "pattern": _URL_RE}
    scenario = {"type": "object", "required": ["id", "type", "name"], "additionalProperties": False,
                "properties": {"id": slug, "type": {"enum": list(vocab["scenario_types"])},
                               "name": {"type": "string", "minLength": 1}, "note": text}}
    props: dict[str, Any] = {
        "id": slug, "title": {"type": "string", "minLength": 1},
        "publisher": {"type": "string", "minLength": 1, "description": "日本語名（略称）。合意は略称で同じ発行元をそろえて数える"},
        "publisher_type": {"enum": PUBLISHER_TYPES}, "region": {"enum": SOURCE_REGIONS}, "country": text,
        "year": {"type": "integer"}, "series": text, "edition": text, "url": url,
        "other_urls": {"type": "array", "items": url}, "archive_url": _nullable(url),
        "accessed": {"type": "string", "pattern": _DATE_RE}, "language": {"type": "string", "pattern": r"^[a-z]{2,3}(-[A-Za-z0-9]+)*$"},
        "license": text, "supersedes": _nullable(slug), "superseded_by": _nullable(slug), "note": text,
        "scenarios": {"type": "array", "items": scenario, "minItems": 1},
    }
    return {"$schema": "https://json-schema.org/draft/2020-12/schema",
            "$id": f"{RAW_URL}/schema/source.schema.json",
            "title": "megatrend-db の出典（sources/<id>.yaml）",
            "description": "scripts/check.py --index が vocab/ から作る。手で直さない。ファイル名と id の一致、版のつながりの指し先は "
                           "scripts/check.py が検査する。",
            "type": "object", "required": SOURCE_REQUIRED, "additionalProperties": False, "properties": props}


_INT = {"target_year", "source_year", "year", "claims", "n", "n_votes", "goal_support"}
_NUM = {"share", "value", "low", "high"}
_BOOL = {"within_source", "weak_basis", "goal_gap", "range_split"}
_LISTS = {"domain", "trend_keys", "main_trends", "functions", "needs", "tech_domains", "scenarios", "support", "oppose"}
_FIELD_NOTES = {
    "id": "見通しの id", "bucket": "年代（vocab/buckets.yaml）", "period": "時代（21 世紀後半は 2040-2100）",
    "cdm": "年代ごとの判定", "cdm_period": "時代を通した判定", "cdm_v1": "目標とシナリオも票に数える数え方（規則 1.0）での年代ごとの判定",
    "view": "見方（見込み・幅・目標）", "scenario_type": "シナリオの型（vocab/scenario_types.yaml）",
    "unit": "年代か時代の key", "label": "判定", "label_v1": "規則 1.0 での判定", "n": "見通しの件数",
    "n_votes": "票の数（見込みの発行元）", "evidence": "根拠の量（限られる・中程度・十分）",
    "agreement": "一致の度合い（低い・中程度・高い）", "share": "多い側の票の割合（混在は両側に 0.5）",
    "majority": "多い側の向き（支持・反対・拮抗）", "box": "箱（確立・暫定・未決・決め手なし）",
    "goal_support": "目標で支持する発行元の数", "goal_gap": "目標と見込みのずれ", "range_split": "幅の見通しの向きが割れている",
    "within_source": "分岐の反対がどれも支持と同じ発行元", "weak_basis": "合意の根拠が推測とシナリオだけ",
    "rule_version": "判定の規則の版", "claims": "見通しの件数", "value": "値（出典の単位のまま）",
}


def _table_schema(columns: list[str], primary: list[str] | None = None,
                  foreign: list[tuple[list[str], str, list[str]]] | None = None) -> dict[str, Any]:
    fields = []
    for c in columns:
        typ = "integer" if c in _INT else "number" if c in _NUM else "boolean" if c in _BOOL else "string"
        f: dict[str, Any] = {"name": c, "type": typ}
        note = _FIELD_NOTES.get(c, "")
        if c in _LISTS:
            note = (note + "。" if note else "") + "「|」で区切ったリスト"
        if note:
            f["description"] = note
        fields.append(f)
    out: dict[str, Any] = {"fields": fields, "missingValues": [""]}
    if primary:
        out["primaryKey"] = primary
    if foreign:
        out["foreignKeys"] = [{"fields": a, "reference": {"resource": r, "fields": b}} for a, r, b in foreign]
    return out


def datapackage(vocab: dict[str, Any]) -> dict[str, Any]:
    """dist/ の配布の表を記述する datapackage.json（Frictionless Data の Data Package v2）."""
    def csv_res(name: str, path: str, title: str, schema: dict[str, Any]) -> dict[str, Any]:
        return {"name": name, "path": path, "title": title, "format": "csv", "mediatype": "text/csv",
                "encoding": "utf-8", "description": "先頭に BOM（バイト順マーク）がある。", "schema": schema}

    def json_res(name: str, path: str, title: str, fmt: str, media: str) -> dict[str, Any]:
        return {"name": name, "path": path, "title": title, "format": fmt, "mediatype": media, "encoding": "utf-8"}

    return {
        "$schema": "https://datapackage.org/profiles/2.0/datapackage.json",
        "name": "megatrend-db",
        "id": REPO_URL,
        "title": "メガトレンド・データベース（2040〜3000年）",
        "description": "米国・中国・欧州・国際機関・日本の公開資料から、2040 年以降の未来の見通しを 1 つの出典の 1 つの見通しごとに集めたもの。"
                       "出典・シナリオ・見通しの 3 段で、見通しのシナリオの型から見方（見込み・幅・目標）が決まる。"
                       "流れ×年代の判定は見込みを 1 発行元 1 票で数える（判定の規則 " + RULE_VERSION + "）。"
                       "scripts/check.py --index が作る。手で直さない。",
        "version": DATA_VERSION,
        "homepage": REPO_URL,
        "licenses": [{"name": "CC-BY-4.0", "path": "https://creativecommons.org/licenses/by/4.0/",
                      "title": "Creative Commons Attribution 4.0 International"}],
        "keywords": ["megatrends", "foresight", "scenarios", "long-term forecasts", "technology intelligence"],
        "contributors": [{"title": "The megatrend-db authors", "roles": ["creator"]}],
        "sources": [{"title": "米国・中国・欧州・国際機関・日本などの公開資料。出典の一覧は dist/sources.csv と sources/"}],
        "resources": [
            csv_res("claims", "dist/claims.csv", "見通し", _table_schema(
                CSV_COLUMNS, ["id"], [(["source_id"], "sources", ["id"])])),
            csv_res("sources", "dist/sources.csv", "出典", _table_schema(SOURCE_COLUMNS, ["id"])),
            csv_res("scenarios", "dist/scenarios.csv", "シナリオ", _table_schema(
                SCENARIO_COLUMNS, ["source_id", "scenario_id"], [(["source_id"], "sources", ["id"])])),
            csv_res("quantities", "dist/quantities.csv", "数値（1 行 1 値。単位は出典の書き方のまま）", _table_schema(
                QUANTITY_COLUMNS, None, [(["claim_id"], "claims", ["id"]), (["source_id"], "sources", ["id"])])),
            csv_res("cdm", "dist/cdm.csv", "流れ×年代の判定", _table_schema(CDM_COLUMNS, ["level", "trend_key", "unit"])),
            json_res("claims-jsonl", "dist/claims.jsonl", "見通し（1 行 1 件。出典・シナリオ・判定を展開）",
                     "jsonl", "application/x-ndjson"),
            json_res("cdm-json", "dist/cdm.json", "流れ×年代の判定（票・目標・幅・規則の版つき）", "json", "application/json"),
            json_res("main-trends", "dist/main_trends.json", "メインのメガトレンドと部品のサブシナリオの木", "json", "application/json"),
        ],
    }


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
    ("見込みなし", "空白U"): "目標先行（目標はあるが見込みも技術も無い。差を埋める側に立てるか）",
    ("見込みなし", "定着"): "目標の追い風（見込みは無いが目標があり、技術はある）",
}


def vote_split(entry: dict[str, Any]) -> tuple[list[str], list[str], list[str]]:
    """升目の票を、支持だけ・反対だけ・混在（同じ発行元の見込みに両方）の発行元に分ける（表示用）."""
    votes = entry.get("votes") or {}
    return tuple(sorted(p for p, x in votes.items() if x.get("side") == s) for s in ("支持", "反対", "混在"))  # type: ignore[return-value]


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
        views = Counter()
        for r in rs:
            c = r["claim"]
            labels[table.get((c.primary_key, b), {}).get("label", "孤立")] += 1
            regions[c.region] += 1
            certs[c.certainty] += 1
            views[c.view or "不明"] += 1
        rows.append({"bucket": b, "label": bucket_label(vocab, b), "n": len(rs),
                     "demand": round(sum(r["score"] for r in rs), 2), "cdm": dict(labels),
                     "regions": dict(regions), "certainty": dict(certs), "views": dict(views), "top": rs[:top]})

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
            sup, opp, mix = vote_split(entry)
            dissent.append({"trend_key": c.primary_key, "bucket": pk,
                            "statement": vocab["trend_keys"].get(c.primary_key, {}).get("statement", ""),
                            "support": sup, "oppose": opp, "mixed": mix,
                            "box": entry.get("box"), "majority": entry.get("majority"), "share": entry.get("share"),
                            "within_source": entry.get("within_source", False)})

    # 目標と見込みのずれ: 合う見通しの流れのうち、目標はあるのに見込みが合意に達していない時代の升目
    goal_gaps = []
    seen_gap = set()
    for r in scored:
        c = r["claim"]
        key = (c.primary_key, period_of(vocab, c.bucket))
        if key in seen_gap:
            continue
        seen_gap.add(key)
        entry = ptable.get(key)
        if entry and entry.get("goal_gap"):
            sup, opp, mix = vote_split(entry)
            goal_gaps.append({"trend_key": c.primary_key, "bucket": key[1],
                              "statement": vocab["trend_keys"].get(c.primary_key, {}).get("statement", ""),
                              "label": entry["label"], "goal_support": entry["goal"]["support"],
                              "support": sup, "oppose": opp, "mixed": mix, "n_votes": entry.get("n_votes", 0)})
    goal_gaps.sort(key=lambda g: (-len(g["goal_support"]), g["trend_key"]))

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
                      "aligned_bucket_v1": ru.get("aligned_bucket_v1"),
                      "bottleneck": ru.get("bottleneck", []), "contested": ru.get("contested", [])})
    mains.sort(key=lambda x: (-(x["hits"].get("メイン", 0) + x["hits"].get("構成", 0)), -sum(x["hits"].values()), x["main"]))

    first = next((row["bucket"] for row in rows if row["n"] >= 2), None)
    seed_keys = [k for k in _as_list(seed.get("trend_keys")) if k in vocab["trend_keys"]]
    key_counts = Counter(k for r in scored for k in r["keys"])
    return {"seed": seed, "functions": fns, "specificity": spec, "seed_keys": seed_keys, "key_counts": dict(key_counts),
            "rows": rows, "period_table": ptable, "region_period": first_period,
            "dissent": dissent, "goal_gaps": goal_gaps, "timing": timing,
            "region_view": {k: dict(v) for k, v in region_view.items()},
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
    return (f"- [{lab}] {c.meta.get('title')}（{c.year}年・{c.certainty}・{c.view or '見方不明'}・{pub}・{c.region}）"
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
                  "部品がそろう年代は、部品のサブシナリオがすべて見込みの票で合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。"
                  "合意に達しない部品があれば「—」。「目標も数えると」は、目標とシナリオも票に数えたときの年代。", "",
                  "| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | 目標も数えると | ボトルネック | 見方が割れる部品 |",
                  "|---|---|---|---|---|---|---|"]
        for mm in result["mains"]:
            h = mm["hits"]
            ab = bucket_label(vocab, mm["aligned_bucket"]) if mm["aligned_bucket"] else "—"
            ab1 = bucket_label(vocab, mm["aligned_bucket_v1"]) if mm.get("aligned_bucket_v1") else "—"
            bn = "、".join(f"`{b['key']}`（{b['reason']}）" for b in mm["bottleneck"]) or "—"
            ct = "、".join(f"`{k}`" for k in mm["contested"]) or "—"
            lines.append(f"| `{mm['main']}` | {mm['statement']} | {h.get('メイン', 0)}・{h.get('構成', 0)}・{h.get('関連', 0)} | "
                         f"{ab} | {ab1} | {bn} | {ct} |")
        lines.append("")

    lines += ["## 年代ごとの需要の見通し", "",
              "得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。"
              "目標の見通しも得点に入るので、見方ごとの件数（見込み・幅・目標）を添えます。", "",
              "| 年代 | 件数 | 見込み・幅・目標 | 得点の合計 | 合意 | 分岐 | 孤立 | 見込みなし | 主な出典の地域 |",
              "|---|---|---|---|---|---|---|---|---|"]
    for row in result["rows"]:
        if row["n"] == 0:
            continue
        cdm = row["cdm"]
        vw = row.get("views", {})
        regions = "、".join(f"{k}{v}" for k, v in sorted(row["regions"].items(), key=lambda x: -x[1]))
        lines.append(f"| {row['label']} | {row['n']} | {vw.get('見込み', 0)}・{vw.get('幅', 0)}・{vw.get('目標', 0)} | "
                     f"{row['demand']} | {cdm.get('合意', 0) + cdm.get('地域内合意', 0)} | "
                     f"{cdm.get('分岐', 0)} | {cdm.get('孤立', 0)} | {cdm.get('見込みなし', 0)} | {regions} |")
    empty = [row["label"] for row in result["rows"] if row["n"] == 0]
    if empty:
        lines += ["", f"合う見通しが無い年代（沈黙）: {'、'.join(empty)}"]

    for row in result["rows"]:
        if not row["top"]:
            continue
        lines += ["", f"## {row['label']}: 上位の見通し", ""]
        lines += [_claim_line(r, table, result.get("period_table"), vocab) for r in row["top"]]

    if result["dissent"]:
        lines += ["", "## 分岐している論点（不確実性。ここが監視する指標の候補）", "",
                  "支持と反対は見込みの票を出した発行元。箱は根拠の量と一致の度合いで、多い側の向きと一緒に読む。", ""]
        for d in result["dissent"][:10]:
            box = f"［箱 {d['box']}・多い側 {d['majority']} {d['share']}］" if d.get("box") and d.get("share") is not None else ""
            mark = "†" if d.get("within_source") else ""
            mixed = f" ／ 混在 {', '.join(d['mixed'])}" if d.get("mixed") else ""
            lines.append(f"- **{d['trend_key']}**{mark}（{bucket_label(vocab, d['bucket'])}）{box}: 主流「{d['statement']}」"
                         f" — 支持 {', '.join(d['support']) or '—'} ／ 反対 {', '.join(d['oppose']) or '—'}{mixed}")
    if result.get("goal_gaps"):
        lines += ["", "## 目標と見込みのずれ（目標はあるのに、見込みが合意に達していない）", "",
                  "目標を掲げる発行元の数が多い順。差を埋める打ち手（政策の上積み・技術の前倒し）の需要がある場所で、"
                  "ずれが続けば目標が見直される側に立つ。", "",
                  "見込みの「混在」は、同じ発行元の見込みに支持と反対の両方があるもの。", "",
                  "| 流れ | 時代 | 判定（見込み） | 目標を掲げる発行元 | 見込みの支持 | 見込みの反対 | 混在 |",
                  "|---|---|---|---|---|---|---|"]
        for g in result["goal_gaps"][:10]:
            lines.append(f"| `{g['trend_key']}` | {bucket_label(vocab, g['bucket'])} | {g['label']} | "
                         f"{len(g['goal_support'])}（{', '.join(g['goal_support'][:6])}{'…' if len(g['goal_support']) > 6 else ''}） | "
                         f"{', '.join(g['support']) or '—'} | {', '.join(g['oppose']) or '—'} | {', '.join(g['mixed']) or '—'} |")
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
              "- 判定は見込みの見通し（中位・基準・現行政策・専門家の見立てなど）を 1 発行元 1 票で数える。目標（計画・目標への道筋）は票にせず、"
              "前提を振った幅のシナリオ（高位・低位・別の未来像）は、同じ発行元の 2 つ以上のシナリオで向きがそろうときだけ 1 票にする。"
              "見通しがあっても票が無い升目は「見込みなし」。",
              "- 「分岐†」は、反対がどれも支持と同じ発行元から出ているもの（対象の地域・範囲の違いなど）で、発行元どうしは割れていない。",
              "- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。",
              "- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、"
              "行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。",
              "- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。"]
    return "\n".join(lines) + "\n"
