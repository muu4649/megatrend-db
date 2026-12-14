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
| `title` | ○ | 見通しを 1 文で（日本語）。主語・時期・向きと、数値が成り立つ前提（シナリオ・経路・「移住しない場合」・推計の終わりの年など）を入れる |
| `title_en` | | 英語の 1 文 |
| `kind` | ○ | トレンド（続く変化）／事象（ある時に起きる出来事）／閾値（ある値を越える・頂点を迎える）／状態（ある時点の姿） |
| `certainty` | ○ | 確定／準確定／モデル予測／専門家予測／計画・目標／シナリオ／推測（定義は `vocab/certainty.yaml`） |
| `target_year` | ○ | 見通しの代表の年（整数）。「2050 年までに」なら 2050 |
| `year_range` | | 時期に幅があるときの [始め, 終わり]（出来事・閾値の時期の信頼区間、「2040〜2050 年ごろ」、「今後 30 年以内」の窓）。推計の期間（基準の年〜`target_year`）は書かず、基準の年の値は `quantity.baseline` に書く。推計の期間を書いた件もあり、始めが出典の年以前で終わりが `target_year` のものは推計の期間として読む |
| `bucket` | ○ | `target_year` が入る年代（`vocab/buckets.yaml` の key） |
| `scope` | ○ | 見通しが対象とする地域: 世界／米国／中国／欧州／日本／アジア／アフリカ／中南米／中東／北極・南極／海洋／宇宙／国名 |
| `domain` | ○ | 社会／技術／経済／環境／政治／価値観／宇宙・地球（1〜2 個） |
| `direction` | ○ | 増加／減少／頂点／底／転換／出現／消滅／維持／到達／分岐 |
| `quantity` | | 数値があるとき。`value`・`unit` と、幅（`low`・`high`）、比べる基準（`baseline`。基準の年の値か、同じ年の基準のシナリオ・中位の推計の値。途中の年の値や別の結果は本文に書く） |
| `conditions` | ○ | 前提・条件。無条件なら「無条件」 |
| `scenario` | | シナリオの名前（シナリオ集の名前も）。`certainty` がシナリオのときは必ず書く。モデル予測でも、発行元が名前を付けた推計（公表政策シナリオ（STEPS）など）は書いてよい |
| `trend_keys` | ○ | `vocab/trend_keys.yaml` の key を 1〜3 個。最初は、その見通しが直接述べるサブシナリオ（行き先そのものを述べる見通しだけメイン） |
| `stance` | ○ | 最初の `trend_keys` の statement に対して: 支持／反対／条件付き |
| `trend_keys_proposed` | | 当てはまる見出しが無いとき「key: 主流の見方の一文（メイン: メインの key の構成か関連）」で提案 |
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
| `publisher` | ○ | 発行した組織（日本語名（略称））。個人の著作は著者名。合意を数えるときは末尾の括弧の略称で同じ発行元をそろえるので、括弧の後ろに注記を書かない。同じ機関の別の部署・研究班も同じ名前にする（例: 中国工程院（CAE）。世界疾病負荷研究の研究班は保健指標評価研究所（IHME））。報告を出した機関と推計をした機関が違うときは、推計をした機関にして、報告の名前は `series` に書く。掲載誌の名前も `series` に書く。著者や、報道で確かめたことは本文に書く |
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

## 流れの見出しの 2 段（メインとサブシナリオ）

`vocab/trend_keys.yaml` の見出しは 2 段です。

| 段 | 書き方 | 意味 |
|---|---|---|
| メインのメガトレンド | `level: main` と、`parts`・`related` を書く | 行き先。部品のサブシナリオの変化がそろった先にある変化 |
| サブシナリオ | `level` を書かない | 行き先を形づくる変化（`parts`、構成）か、行き先に関わる選択肢・帰結・制約（`related`、関連） |

```yaml
  - key: carbon-neutrality
    level: main
    domain: 環境
    statement: 温室効果ガスの排出が実質ゼロに近づく
    timing_event: true
    parts: [energy-transition, mobility-transformation, heavy-industry-decarbonization, shipping-fuel-transition, carbon-dioxide-removal, ccus-scale-up]
    related: [electricity-demand-growth, hydrogen, nuclear-fission, fusion, storage-batteries]
```

`scripts/check.py` は次を検査します。

- メインには `parts` を 1 つ以上書く。`parts`・`related` に書けるのはサブシナリオだけで、メインの下にメインは置かない
- 同じサブシナリオを、1 つのメインの `parts` と `related` の両方に書かない
- サブシナリオは、少なくとも 1 つのメインの `parts` か `related` に入れる。複数のメインに入ってよい
- `level` に書けるのは `main` だけ

部品がそろう年代は、メインの部品（`parts`）のすべてがどこかの年代で合意に達するとき、合意にいちばん遅く達する部品が最初に合意した年代です。合意に達しない部品があれば決めません。いちばん遅い部品と合意に達しない部品をボトルネックと呼びます。`INDEX.md` の「メインのメガトレンドと部品のサブシナリオ」と、MCP の `mt_tree` が示します。

あわせて、`kind` が事象・閾値の見通しで `target_year` の幅が 20 年以上に開いているものを「時期の分岐」として示します。方向が合っていても、時期は外れやすいためです。
