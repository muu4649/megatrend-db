# メガトレンド・データベース（2040〜3000年）

米国・中国・欧州・国際機関・日本の公開資料から、2040 年以降の未来の見通しを「1 つの出典の 1 つの見通し」ごとに集めたデータベースです。年代を 100 年単位で分け、見通しごとに確度・立場・要求機能をつけてあります。

使い道は、いまの技術・シーズ・ニーズから、どの年代のどの見通しと結びつくかを引き（フォアキャスト）、その見通しがどれだけ確かで、どこで割れているかを読むことです。

- 一覧と集計: [INDEX.md](INDEX.md)
- 年代別の一覧: [docs/buckets/](docs/buckets/)
- 使い方の考え方: [docs/method.md](docs/method.md)
- 書式: [SCHEMA.md](SCHEMA.md)

## 年代の区分

| フォルダ | 年代 |
|---|---|
| `claims/2040-2100/` | 21 世紀後半（2040〜2100 年） |
| `claims/2101-2200/` | 22 世紀 |
| `claims/2201-2300/` | 23 世紀 |
| `claims/2301-2400/` | 24 世紀 |
| `claims/2401-2500/` | 25 世紀 |
| `claims/2501-2600/` | 26 世紀 |
| `claims/2601-2700/` | 27 世紀 |
| `claims/2701-2800/` | 28 世紀 |
| `claims/2801-2900/` | 29 世紀 |
| `claims/2901-3000/` | 30 世紀 |
| `claims/3001-/` | 3000 年より先（参考） |

「2100 年までに」という見通しが多いため、2100 年は 21 世紀に入れています。

## 1 件の中身

```yaml
id: un-wpp2024-2084-world-population-peak
title: 世界人口は2080年代半ばに約103億人でピークを迎える
kind: 閾値            # トレンド／事象／閾値／状態
certainty: モデル予測   # 確定／準確定／モデル予測／専門家予測／計画・目標／シナリオ／推測
target_year: 2084
bucket: 2040-2100
trend_keys: [population-peak]
stance: 支持          # 流れの見出しの「主流の見方」に対して 支持／反対／条件付き
needs: [人口減少地域での労働力の確保]
functions: [automate-labor, assist-body]   # 需要が増える要求機能（42 個から）
source: {publisher: 国連経済社会局 人口部（UN DESA）, region: 国際, year: 2024, url: ..., accessed: 2026-12-10}
verification: 確認済み
```

本文は「見通し」「根拠と前提」「技術・事業への含意」の 3 節です。詳しくは [SCHEMA.md](SCHEMA.md)。

## 使い方

```bash
uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python pyyaml pytest

.venv/bin/python scripts/check.py --index        # 検査して一覧を作り直す
.venv/bin/python scripts/mtdb.py stats           # 年代・地域・確度の件数

# 機能・特許分類・自由文で見通しを引く
.venv/bin/python scripts/mtdb.py match --functions energy-store --top 15
.venv/bin/python scripts/mtdb.py match --ipc H01M10,C08G59 --bucket 2040-2100
.venv/bin/python scripts/mtdb.py match --text "介護の人手不足を補う見守りロボット"

# シーズの記述から年代ごとの報告を作る
.venv/bin/python scripts/mtdb.py forecast --seed examples/seeds/care-robot.yaml --out reports/care-robot.md

# 提案された流れの見出しを語彙に採ったあと、見通しの見出しと立場を付け替える（1 行 1 件、タブ区切り）
.venv/bin/python scripts/retag.py < mapping.tsv
```

シーズの記述（`examples/seeds/*.yaml`）には、名前・説明・ニーズ・機能（重みもつけられる）・特許分類（IPC）・需要を直接生む流れの見出しと、機能ごとの技術の状態（定着／単発／空白U／空白IK）を書きます。報告には、年代ごとの需要の得点、上位の見通し、分岐している論点、時期の分岐、出典の地域ごとの見方、見通しの型と技術の状態の組み合わせ（二重型付け）が出ます。報告の例は [reports/](reports/) にあります。

`dist/` に全件の JSON Lines（`claims.jsonl`）、CSV（`claims.csv`。表計算ソフトで文字化けしないよう BOM（バイト順マーク）つき）、合意・分岐の判定（`cdm.json`）を置いています。

## 読み方の注意

- **確度の重みは起こる確率ではありません。** 根拠の強さです。政府の目標（計画・目標）を予測として読まないでください
- **合意は差がつかない前提**です。事業の判断に効くのは分岐と、合意なのに技術が空いているところです
- **時期は外れやすい**ので、時期の分岐を必ず見てください。時期の分岐は、世界人口のピークのような 1 つの出来事を表す流れだけで数えています
- 要求機能（`functions`）と「技術・事業への含意」は、収集した担当の推論で、出典の主張ではありません
- 2101 年以降はほとんどが確定事象と推測です。遠い年代の件数の少なさは、それ自体を情報として読んでください

## 集め方

6 つの区分（米国・中国・欧州・国際機関・超長期・日本）をそれぞれ 2 つの担当に分けて集め、そのあと技術の見通しを 5 つの担当（日本の科学技術予測、アジアの技術予測、病気と医療、資源・材料・循環、計算・通信・ロボット・移動）で足しました。さらに、薄かった 3 つの区分（通信と記憶、中国と韓国の技術予測、海運・鉄道・物流）を、それぞれ 2 つの担当で足しました。分担とまだ薄いところは [collect/segments.md](collect/segments.md)、担当への指示は [templates/_brief.md](templates/_brief.md)、足し方は [collect/README.md](collect/README.md) にあります。

## ライセンス

データと文書は [クリエイティブ・コモンズ 表示 4.0 国際（CC BY 4.0）](LICENSE)。見通しの数値・主張の権利は各出典にあります。引用元を確かめてから使ってください。
