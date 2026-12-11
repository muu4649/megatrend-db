# 見通しの書き方

このデータベースの 1 件は「1 つの出典が述べる、1 つの未来の見通し」です。報告書を 1 件にまとめず、見通しごとに分けます。同じ報告書から 5 つの見通しを取れば 5 件になります。複数の出典の見通しを突き合わせて、合意・分岐・孤立・沈黙を数えるためです。

`claims/<年代>/<id>.md` に 1 件 1 ファイルの Markdown で置きます。年代のフォルダは `target_year` で決まります（`vocab/buckets.yaml`）。

| フォルダ | 年代 |
|---|---|
| `claims/2040-2049/` | 2040 年代 |
| `claims/2050-2059/` | 2050 年代 |
| `claims/2060-2069/` | 2060 年代 |
| `claims/2070-2079/` | 2070 年代 |
| `claims/2080-2100/` | 2080〜2100 年 |
| `claims/2101-2200/` | 22 世紀 |
| `claims/2201-2300/` 〜 `claims/2901-3000/` | 23〜30 世紀 |
| `claims/3001-/` | 3000 年より先（参考） |

ファイル名は `id` と同じ英小文字のケバブケースにします。`id` は `<出典の略称>-<target_year>-<内容>` の形にします（例: `un-wpp2024-2084-world-population-peak`）。

## front matter

```yaml
---
id: un-wpp2024-2084-world-population-peak
title: 世界人口は2080年代半ばに約103億人でピークを迎える
title_en: World population peaks at about 10.3 billion in the mid-2080s
kind: 閾値
certainty: モデル予測
target_year: 2084
year_range: [2080, 2090]
bucket: 2080-2100
scope: 世界
domain: [社会]
direction: 頂点
quantity:
  value: 10.3
  unit: 十億人
  low: 9.4
  high: 11.4
  baseline: 2024年に82億人
conditions: 中位推計。出生率の低下が続く前提
scenario: null
trend_keys: [population-peak]
stance: 支持
trend_keys_proposed: []
needs: [人口減少地域での労働力の確保, 高齢者の生活支援]
functions: [automate-labor, assist-body]
tech_domains: [ロボット・自動化, 医療機器・診断]
source:
  title: World Population Prospects 2024 - Summary of Results
  publisher: 国連経済社会局 人口部（UN DESA）
  publisher_type: 国際機関
  region: 国際
  country: null
  year: 2024
  series: UN World Population Prospects
  url: https://population.un.org/wpp/
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: intl-a
updated: 2026-12-10
---
```

### 項目の意味

| 項目 | 必須 | 書くこと |
|---|---|---|
| `id` | ○ | ファイル名と同じ。全体で一意 |
| `title` | ○ | 見通しを 1 文で（日本語）。主語・時期・向きを入れる |
| `title_en` | | 英語の 1 文 |
| `kind` | ○ | トレンド（続く変化）／事象（ある時に起きる出来事）／閾値（ある値を越える・頂点を迎える）／状態（ある時点の姿） |
| `certainty` | ○ | 確定／準確定／モデル予測／専門家予測／計画・目標／シナリオ／推測（定義は `vocab/certainty.yaml`） |
| `target_year` | ○ | 見通しの代表の年（整数）。「2050 年までに」なら 2050 |
| `year_range` | | 幅があるときの [始め, 終わり] |
| `bucket` | ○ | `target_year` が入る年代（`vocab/buckets.yaml` の key） |
| `scope` | ○ | 見通しが対象とする地域: 世界／米国／中国／欧州／日本／アジア／アフリカ／中南米／中東／北極・南極／海洋／宇宙／国名 |
| `domain` | ○ | 社会／技術／経済／環境／政治／価値観／宇宙・地球（1〜2 個） |
| `direction` | ○ | 増加／減少／頂点／底／転換／出現／消滅／維持／到達／分岐 |
| `quantity` | | 数値があるとき。`value`・`unit` と、幅（`low`・`high`）、比べる基準（`baseline`） |
| `conditions` | ○ | 前提・条件。無条件なら「無条件」 |
| `scenario` | | `certainty` がシナリオのとき、シナリオの名前（シナリオ集の名前も） |
| `trend_keys` | ○ | `vocab/trend_keys.yaml` の key を 1〜3 個 |
| `stance` | ○ | 最初の `trend_keys` の statement に対して: 支持／反対／条件付き |
| `trend_keys_proposed` | | 当てはまる見出しが無いとき「key: 主流の見方の一文」で提案 |
| `needs` | ○ | この見通しが本当なら生まれる社会・市場のニーズ（短い句を 1〜3 個） |
| `functions` | ○ | 需要が増える要求機能を `vocab/functions.yaml` の key から 1〜4 個 |
| `tech_domains` | | `vocab/tech_domains.yaml` の key |
| `source` | ○ | 出典（下表） |
| `verification` | ○ | 確認済み（出典の本文・公式ページで確かめた）／一部未検証／未検証（検索結果の要約だけ） |
| `collected_by` | ○ | 収集した担当の記号（us-a など） |
| `updated` | ○ | 書いた日 |

### source の項目

| 項目 | 必須 | 書くこと |
|---|---|---|
| `title` | ○ | 報告書・論文・ページの名前 |
| `publisher` | ○ | 発行した組織（日本語名（略称））。個人の著作は著者名。合意を数えるときは末尾の括弧の略称で同じ発行元をそろえるので、括弧の後ろに注記を書かない。同じ機関の別の部署・研究班も同じ名前にする（例: 中国工程院（CAE））。著者や、報道で確かめたことは本文に書く |
| `publisher_type` | ○ | 政府／国際機関／公的研究機関／シンクタンク／企業／学術／財団・市民団体／未来学者・個人 |
| `region` | ○ | 出典の地域: 米国／中国／欧州／日本／国際／その他 |
| `country` | | 欧州・その他のときの国名（英国、フィンランドなど） |
| `year` | ○ | 発行年 |
| `series` | | 版を重ねる出版物の名前（系譜）。単発なら null |
| `url` | ○ | 実際に開いて確かめた URL |
| `accessed` | ○ | 開いた日 |
| `language` | ○ | en／zh／ja／de／fr など |

## 本文

```markdown
# 見通しのタイトル

## 見通し
何が、いつ、どれだけ。数値は出典どおり。2〜4 文。

## 根拠と前提
どういうモデル・調査・計画か。どんな前提が崩れると変わるか。

## 技術・事業への含意
この見通しが本当なら、どんなニーズと要求機能の需要が増える（減る）か。出典に書かれていない推論であることが分かるように書く。
```

- 1 件 300〜800 字。日本語、1 段落 1 論点
- 数値・年・組織名は出典どおり。出典の文章を写さず、自分の言葉で要約する。引用は 1 件 1 か所・15 語未満まで
- 確かめられなかった記述は文末に「（未検証）」を付け、`verification` を `一部未検証` にする
- 英字の略語は初出で「日本語の名前（略語）」にする
- 「技術・事業への含意」は収集した担当の推論であり、出典の主張ではない。`needs`・`functions` は人が見直す前の候補として扱う

## 合意・分岐・孤立・沈黙

`scripts/check.py` は、流れの見出し（`trend_keys`）と年代の組ごとに、見通しを次の 4 つに分けます。

| 判定 | 条件 |
|---|---|
| 合意 | 支持する発行元が 3 つ以上、反対が無く、出典の地域が 2 つ以上 |
| 地域内合意 | 支持する発行元が 3 つ以上、反対が無いが、出典の地域が 1 つだけ |
| 分岐 | 支持と反対の両方がある（同じ出典の別シナリオどうしも含む） |
| 孤立 | 発行元が 1〜2 つで、反対が無い |
| 逆の合意 | 反対する発行元が 3 つ以上で、支持が無い |
| 沈黙 | その年代に見通しが無いが、前後の年代にはある |

合意の根拠が計画・目標・シナリオ・推測だけで、予測（確定・準確定・モデル予測・専門家予測）が 1 件も無いときは、一覧で「*」を付けます。政府や企業の目標がそろっていることと、予測がそろっていることは別だからです。

あわせて、`kind` が事象・閾値の見通しで `target_year` の幅が 20 年以上に開いているものを「時期の分岐」として示します。方向が合っていても、時期は外れやすいためです。
