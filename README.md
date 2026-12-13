# メガトレンド・データベース（2040〜3000年）

米国・中国・欧州・国際機関・日本の公開資料から、2040 年以降の未来の見通しを「1 つの出典の 1 つの見通し」ごとに集めたデータベースです。年代は 2080 年までを 10 年単位、その先を 100 年単位で分け、見通しごとに確度・立場・要求機能をつけてあります。

使い道は、いまの技術・シーズ・ニーズから、どの年代のどの見通しと結びつくかを引き（フォアキャスト）、その見通しがどれだけ確かで、どこで割れているかを読むことです。

- 一覧と集計: [INDEX.md](INDEX.md)
- 年代別の一覧: [docs/buckets/](docs/buckets/)
- 使い方の考え方: [docs/method.md](docs/method.md)
- 書式: [SCHEMA.md](SCHEMA.md)
- Claude から使う（MCP）: [MCP で使う](#mcp-で使うclaude-から引く)

## 年代の区分

| フォルダ | 年代 |
|---|---|
| `claims/2040-2049/` | 2040 年代 |
| `claims/2050-2059/` | 2050 年代 |
| `claims/2060-2069/` | 2060 年代 |
| `claims/2070-2079/` | 2070 年代 |
| `claims/2080-2100/` | 2080〜2100 年 |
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

2040〜2100 年の 5 つの区分は、合意・分岐の判定を 21 世紀後半（2040〜2100 年）にまとめても行います（一覧の「通し」）。10 年ごとに分けると、同じ流れを述べる出典が別々の 10 年に散り、方向は一致しているのに孤立と出るためです。10 年ごとの判定は「その 10 年を述べる出典がどれだけあるか」、通しの判定は「方向がそろっているか」を読みます。

## 1 件の中身

```yaml
id: un-wpp2024-2084-world-population-peak
title: 世界人口は2080年代半ばに約103億人でピークを迎える
kind: 閾値            # トレンド／事象／閾値／状態
certainty: モデル予測   # 確定／準確定／モデル予測／専門家予測／計画・目標／シナリオ／推測
target_year: 2084
bucket: 2080-2100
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
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt pytest

.venv/bin/python scripts/check.py --index        # 検査して一覧を作り直す
.venv/bin/python scripts/mtdb.py stats           # 年代・地域・確度の件数

# 機能・特許分類・自由文で見通しを引く
.venv/bin/python scripts/mtdb.py match --functions energy-store --top 15
.venv/bin/python scripts/mtdb.py match --ipc H01M10,C08G59 --bucket 2060-2069   # 2040-2100 なら 21 世紀後半のすべて
.venv/bin/python scripts/mtdb.py match --text "介護の人手不足を補う見守りロボット"

# シーズの記述から年代ごとの報告を作る
.venv/bin/python scripts/mtdb.py forecast --seed examples/seeds/care-robot.yaml --out reports/care-robot.md

# 提案された流れの見出しを語彙に採ったあと、見通しの見出しと立場を付け替える（1 行 1 件、タブ区切り）
.venv/bin/python scripts/retag.py < mapping.tsv
```

シーズの記述（`examples/seeds/*.yaml`）には、名前・説明・ニーズ・機能（重みもつけられる）・特許分類（IPC）・需要を直接生む流れの見出しと、機能ごとの技術の状態（定着／単発／空白U／空白IK）を書きます。報告には、年代ごとの需要の得点、上位の見通し、分岐している論点、時期の分岐、出典の地域ごとの見方、見通しの型と技術の状態の組み合わせ（二重型付け）が出ます。報告の例は [reports/](reports/) にあります。

`dist/` に全件の JSON Lines（`claims.jsonl`）、CSV（`claims.csv`。表計算ソフトで文字化けしないよう BOM（バイト順マーク）つき）、合意・分岐の判定（`cdm.json`）を置いています。

## MCP で使う（Claude から引く）

MCP（Model Context Protocol）のサーバーを入れてあります。Claude Code や Claude Desktop に登録すると、会話の中で見通しを探し、シーズと突き合わせられます。サーバーは手元のパソコンで動き、ネットにはつなぎません。

### 準備（最初の 1 回）

Python 3.10 以上と Git が要ります。`python3 --version` が 3.10 より古いときは、`python3.12 -m venv .venv` のように新しい Python で仮想環境を作ります。

```bash
git clone https://github.com/muu4649/megatrend-db.git
cd megatrend-db
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/mcp_server.py --check
```

最後の行で「見通し …… 件」「道具 8 個を登録できました」と出れば準備できています。Windows では `python3` を `py`、`.venv/bin/` を `.venv\Scripts\` に読み替えます。

### Claude Code に登録する

リポジトリのフォルダで次を実行し、Claude Code を開き直します。`--scope user` を付けると、どのフォルダで開いても使えます。`/mcp` で `megatrend-db` がつながっていれば使えます。

```bash
claude mcp add --scope user megatrend-db -- "$PWD/.venv/bin/python" "$PWD/scripts/mcp_server.py"
```

### Claude Desktop に登録する

設定ファイル（macOS は `~/Library/Application Support/Claude/claude_desktop_config.json`、Windows は `%APPDATA%\Claude\claude_desktop_config.json`）の `mcpServers` に足し、Claude Desktop を開き直します。`/絶対パス/` は、このリポジトリを置いた場所に置き換えます（Windows は `.venv\\Scripts\\python.exe`）。

```json
{
  "mcpServers": {
    "megatrend-db": {
      "command": "/絶対パス/megatrend-db/.venv/bin/python",
      "args": ["/絶対パス/megatrend-db/scripts/mcp_server.py"]
    }
  }
}
```

[uv](https://docs.astral.sh/uv/) を使っているなら、仮想環境を作らずに `uv run --script /絶対パス/megatrend-db/scripts/mcp_server.py` を起動の命令にできます（要るものはファイルの先頭に書いてあります）。

### 道具

| 道具 | すること |
|---|---|
| `mt_overview` | 件数・判定の数・シーズの例・使い方の順番。最初に呼ぶ |
| `mt_match` | 自由文・要求機能・特許分類（IPC）から、結びつく見通しを得点の順に返す |
| `mt_forecast` | シーズの記述から、年代ごとの報告を Markdown で返す |
| `mt_search` | 年代・地域・流れの見出し・確度・立場・語で見通しを探す |
| `mt_get_claim` | 見通し 1 件の全文 |
| `mt_cdm` | 流れ×年代の合意・分岐の判定 |
| `mt_timing_dissent` | 時期の分岐（同じ出来事の時期が、出典の間で 20 年以上ずれる組） |
| `mt_vocab` | 流れの見出し・要求機能・年代・確度・技術分野の key |

どの道具も読むだけで、データを書き換えません。頼み方の例:

- 「メガトレンド DB で、全固体電池に結びつく 2050〜2070 年代の見通しを、分岐しているものから挙げて」
- 「介護ロボットのシーズで、年代ごとの報告を作って。人の作業を代わる機能は定着、体の働きを補う機能は単発」
- 「世界人口のピークの時期は、出典の間でどれだけ割れている？」

見通しを新しくするときは `git pull` します。サーバーは次の呼び出しでファイルを読み直します。

## 読み方の注意

- **確度の重みは起こる確率ではありません。** 根拠の強さです。政府の目標（計画・目標）を予測として読まないでください
- **合意は差がつかない前提**です。事業の判断に効くのは分岐と、合意なのに技術が空いているところです
- **時期は外れやすい**ので、時期の分岐を必ず見てください。時期の分岐は、世界人口のピークのような 1 つの出来事を表す流れだけで数えています
- 要求機能（`functions`）と「技術・事業への含意」は、収集した担当の推論で、出典の主張ではありません
- 見通しは出典の資料をもとに要約・加工したもので、発行元の資料そのものではありません。抜き取りで出典と照らしていますが全件ではないので、使う前に出典で確かめてください（[NOTICE.md](NOTICE.md)）
- 2101 年以降はほとんどが確定事象と推測です。遠い年代の件数の少なさは、それ自体を情報として読んでください

## 集め方

6 つの区分（米国・中国・欧州・国際機関・超長期・日本）をそれぞれ 2 つの担当に分けて集め、そのあと技術の見通しを 5 つの担当（日本の科学技術予測、アジアの技術予測、病気と医療、資源・材料・循環、計算・通信・ロボット・移動）で足しました。さらに、薄かった 3 つの区分（通信と記憶、中国と韓国の技術予測、海運・鉄道・物流）を、それぞれ 2 つの担当で足し、2080 年までを 10 年ごとに 2 つの担当（社会・経済と、技術・環境）で足しました。分担とまだ薄いところは [collect/segments.md](collect/segments.md)、担当への指示は [templates/_brief.md](templates/_brief.md)、足し方は [collect/README.md](collect/README.md) にあります。

2026 年 12 月からは、毎週 1 回、新しく出た見通しと、まだ薄いところの見通しを足しています。回ごとの記録は [CHANGELOG.md](CHANGELOG.md)、足し方は [collect/README.md](collect/README.md) の「定期収集（毎週）」にあります。

## ライセンス

- このデータベースが作った部分（`claims/` の要約の文と判定、`vocab/`、`docs/`、`reports/`、`dist/`、文書）は [クリエイティブ・コモンズ 表示 4.0 国際（CC BY 4.0）](LICENSE) です。使うときは、名前（megatrend-db）とこのリポジトリの URL を示してください。
- スクリプト（`scripts/`・`tests/`）は [MIT ライセンス](LICENSE-CODE) です。
- 見通しの数値・年、報告書の名前、短い引用は、各出典のものです。出典の資料の文・図・表は載せていません。要約・加工のしかた、出典の利用条件、正確さ、誤りの指摘と削除の依頼の窓口は [NOTICE.md](NOTICE.md) にあります。
