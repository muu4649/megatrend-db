# データの形

このデータベースは 3 段でできています。

| 段 | 置き場所 | 1 件の単位 |
|---|---|---|
| 出典 | `sources/<出典の id>.yaml` | 1 つの報告書・論文・計画・データベース。その中のシナリオの一覧を持つ |
| 見通し | `claims/<年代>/<見通しの id>.md` | 1 つの出典が、1 つのシナリオで述べる、1 つの未来の見通し |
| 判定 | `dist/cdm.json`・`dist/cdm.csv`（生成物） | 流れの見出し×年代の升目ごとの合意・分岐と、根拠の量・一致の度合い |

見通しは `source_id` で出典を、`scenario_id` で出典の中のシナリオを指します。報告書を 1 件にまとめず、見通しごとに分けます。同じ報告書から 5 つの見通しを取れば、出典は 1 つ、見通しは 5 件です。複数の出典の見通しを突き合わせて、合意・分岐・孤立・沈黙を数えるためです。

シナリオの型（`vocab/scenario_types.yaml`）から、見通しの見方が決まります。

| 見方 | シナリオの型 | 判定での扱い |
|---|---|---|
| 見込み | 中位・基準、現行政策、見立て、法則・慣性、シナリオの幅 | 合意・分岐の票に数える（1 発行元 1 票） |
| 幅 | 変種、別の未来像、ストレス | 1 つだけでは票にしない。同じ発行元の 2 つ以上のシナリオが同じ向きなら 1 票 |
| 目標 | 約束の実現、目標への道筋、計画・目標 | 票にせず、目標の側に数える。目標と見込みのずれを出す |

## 出典（sources/）

`sources/<id>.yaml` に 1 出典 1 ファイルで置きます。`id` はファイル名と同じ英小文字のケバブケースで、見通しの `id` の頭（出典の略称）と同じにします（例: `un-wpp2024`）。

```yaml
id: iea-weo2025
title: World Energy Outlook 2025 - Executive Summary
publisher: 国際エネルギー機関（IEA）
publisher_type: 国際機関
region: 国際
country: null
year: 2025
series: IEA World Energy Outlook
edition: null
url: https://www.iea.org/reports/world-energy-outlook-2025/executive-summary
other_urls: []
archive_url: null
accessed: '2026-12-10'
language: en
license: null
supersedes: null
scenarios:
- id: cps
  type: 現行政策
  name: IEA World Energy Outlook 2025 の現行政策シナリオ（Current Policies Scenario, CPS）
- id: nze
  type: 目標への道筋
  name: IEA World Energy Outlook 2025 の2050年ネットゼロ排出シナリオ（Net Zero Emissions by 2050 Scenario, NZE）
- id: steps
  type: 現行政策
  name: IEA World Energy Outlook 2025 の公表政策シナリオ（Stated Policies Scenario, STEPS）
```

| 項目 | 必須 | 書くこと |
|---|---|---|
| `id` | ○ | ファイル名と同じ。全体で一意 |
| `title` | ○ | 報告書・論文・ページの名前 |
| `publisher` | ○ | 発行した組織（日本語名（略称））。個人の著作は著者名。合意を数えるときは末尾の括弧の略称で同じ発行元をそろえるので、括弧の後ろに注記を書かない。同じ機関の別の部署・研究班も同じ名前にする（例: 中国工程院（CAE）。世界疾病負荷研究の研究班は保健指標評価研究所（IHME））。報告を出した機関と推計をした機関が違うときは、推計をした機関にして、報告の名前は `series` に書く。共同の発行は 1 つの発行元として書く |
| `publisher_type` | ○ | 政府／国際機関／公的研究機関／シンクタンク／企業／学術／財団・市民団体／未来学者・個人 |
| `region` | ○ | 出典の地域: 米国／中国／欧州／日本／国際／その他 |
| `country` | | 欧州・その他のときの国名（英国、フィンランドなど） |
| `year` | ○ | 発行年（整数） |
| `series` | | 版を重ねる出版物の名前（系譜）、掲載誌の名前。単発なら null |
| `edition` | | 版の注記。複数の年の頁をまとめた出典はそのことを書く |
| `url` | ○ | 実際に開いて確かめた代表の URL |
| `other_urls` | | 同じ出典の別の頁・別の形（PDF・報道発表など） |
| `archive_url` | | 保管先の URL（Internet Archive など）。出典の URL は数年で動くため、分かれば書く |
| `accessed` | ○ | 開いた日（YYYY-MM-DD） |
| `language` | ○ | en／zh／ja／de／fr など |
| `license` | | 出典の利用条件（分かるとき）。数値を大量に写さない判断に使う |
| `supersedes`・`superseded_by` | | 前の版・次の版の出典の id |
| `note` | | 出典についての注記 |
| `scenarios` | ○ | 出典の中のシナリオの一覧（下表）。見通しが指すものだけを書く |

### scenarios の項目

| 項目 | 必須 | 書くこと |
|---|---|---|
| `id` | ○ | 出典の中で一意の英小文字のケバブケース（例: `steps`・`nze`・`high`）。名前の無い見通しは確度から決める既定の id を使う（下表） |
| `type` | ○ | シナリオの型（`vocab/scenario_types.yaml`） |
| `name` | ○ | 出典でのシナリオの名前と、何を置いたシナリオか |
| `note` | | 注記 |

出典がシナリオに名前を付けていない見通しは、確度から型を決め、次の id を使います。

| 確度 | シナリオの id | 型 |
|---|---|---|
| モデル予測 | `main` | 中位・基準 |
| 専門家予測 | `expert` | 見立て |
| 推測 | `view` | 見立て |
| 確定・準確定 | `fixed` | 法則・慣性 |
| 計画・目標 | `plan` | 計画・目標 |

### シナリオの型

| 型 | 見方 | 当てはまるもの | Börjeson の型 | IPBES の型 |
|---|---|---|---|---|
| 中位・基準 | 見込み | 中位推計、Reference・Baseline の中心のケース | forecast | exploratory |
| 現行政策 | 見込み | 今の政策・表明済みの政策が続く推計（STEPS・CPS・Current Policies・BAU） | what-if | exploratory |
| 見立て | 見込み | 専門家への調査・デルファイ・論者の見立て | forecast | exploratory |
| 法則・慣性 | 見込み | 物理の法則・軌道計算・仕様・人口の慣性 | forecast | exploratory |
| シナリオの幅 | 見込み | 複数のシナリオにわたる記述（どの経路でも上がる、シナリオの平均・幅） | what-if | exploratory |
| 変種 | 幅 | 高位・低位・感度の変種（高位推計、移民の変種、出生率の仮定違い） | what-if | exploratory |
| 別の未来像 | 幅 | 並べた未来像の 1 つ（語りのシナリオ、SSP の 1 つの経路） | external | exploratory |
| ストレス | 幅 | 移行の遅れ・分断・失敗のケース | external | exploratory |
| 約束の実現 | 目標 | 表明した目標・公約が満たされると置いたシナリオ（APS・NDCs） | what-if | policy-screening |
| 目標への道筋 | 目標 | 目標に届く道筋を逆算したシナリオ（NZE・Net Zero 2050・1.5℃ の経路） | transforming | target-seeking |
| 計画・目標 | 目標 | 政府・機関・企業が掲げる計画・目標そのもの | — | — |

Börjeson は Börjeson ほか（2006）の 6 種（forecast・what-if・external・strategic・preserving・transforming）、IPBES は生物多様性及び生態系サービスに関する政府間科学政策プラットフォーム（IPBES）の 2016 年の評価の 4 種です。対応はこのデータベースの判断で、出典がそう名乗っているとは限りません。

## 見通し（claims/）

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

ファイル名は `id` と同じ英小文字のケバブケースにします。`id` は `<出典の id>-<target_year>-<内容>` の形にします（例: `un-wpp2024-2084-world-population-peak`）。

### front matter

```yaml
---
id: un-wpp2024-2084-world-population-peak
title: 世界人口は2080年代半ばに約103億人でピークを迎え、2100年には102億人に減る
title_en: World population peaks at about 10.3 billion in the mid-2080s and falls to 10.2 billion by 2100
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
  baseline: 2024年に82億人
conditions: 中位推計（確率推計の中央値）。今世紀中にピークを迎える確率は80%
trend_keys: [population-peak]
stance: 支持
trend_keys_proposed: []
needs: [人口減少国での働き手の確保, 高齢者の生活と介護の支援]
functions: [automate-labor, assist-body]
tech_domains: [ロボット・自動化, 医療機器・診断]
source_id: un-wpp2024
scenario_id: main
verification: 確認済み
collected_by: intl-a
updated: 2026-12-10
---
```

| 項目 | 必須 | 書くこと |
|---|---|---|
| `id` | ○ | ファイル名と同じ。全体で一意 |
| `title` | ○ | 見通しを 1 文で（日本語）。主語・時期・向きと、数値が成り立つ前提（シナリオ・経路・「移住しない場合」・推計の終わりの年など）を入れる |
| `title_en` | | 英語の 1 文 |
| `kind` | ○ | トレンド（続く変化）／事象（ある時に起きる出来事）／閾値（ある値を越える・頂点を迎える）／状態（ある時点の姿） |
| `certainty` | ○ | 確定／準確定／モデル予測／専門家予測／計画・目標／シナリオ／推測（定義は `vocab/certainty.yaml`）。根拠の強さで、突き合わせの得点の重みに使う。判定の票にするかは、確度ではなくシナリオの型で決まる |
| `target_year` | ○ | 見通しの代表の年（整数）。「2050 年までに」なら 2050 |
| `year_range` | | 時期に幅があるときの [始め, 終わり]（出来事・閾値の時期の信頼区間、「2040〜2050 年ごろ」、「今後 30 年以内」の窓）。推計の期間（基準の年〜`target_year`）は書かず、基準の年の値は `quantity.baseline` に書く |
| `bucket` | ○ | `target_year` が入る年代（`vocab/buckets.yaml` の key） |
| `scope` | ○ | 見通しが対象とする地域: 世界／米国／中国／欧州／日本／アジア／アフリカ／中南米／中東／北極・南極／海洋／宇宙／国名 |
| `domain` | ○ | 社会／技術／経済／環境／政治／価値観／宇宙・地球（1〜2 個） |
| `direction` | ○ | 増加／減少／頂点／底／転換／出現／消滅／維持／到達／分岐 |
| `quantity` | | 数値があるとき。`value`・`unit` と、幅（`low`・`high`）、比べる基準（`baseline`。基準の年の値か、同じ年の基準のシナリオ・中位の推計の値） |
| `conditions` | ○ | 前提・条件。無条件なら「無条件」 |
| `trend_keys` | ○ | `vocab/trend_keys.yaml` の key を 1〜3 個。最初は、その見通しが直接述べるサブシナリオ（行き先そのものを述べる見通しだけメイン） |
| `stance` | ○ | 最初の `trend_keys` の statement に対して: 支持／反対／条件付き |
| `trend_keys_proposed` | | 当てはまる見出しが無いとき「key: 主流の見方の一文（メイン: メインの key の構成か関連）」で提案 |
| `needs` | ○ | この見通しが本当なら生まれる社会・市場のニーズ（短い句を 1〜3 個） |
| `functions` | ○ | 需要が増える要求機能を `vocab/functions.yaml` の key から 1〜4 個 |
| `tech_domains` | | `vocab/tech_domains.yaml` の key |
| `source_id` | ○ | 出典の id（`sources/<id>.yaml`） |
| `scenario_id` | ○ | 出典の `scenarios` の id |
| `locator` | | 見通しを取った頁が出典の代表と違うとき、その頁の `title`・`url`・`year`・`page` |
| `verification` | ○ | 確認済み（出典の本文・公式ページで確かめた）／一部未検証／未検証（検索結果の要約だけ） |
| `collected_by` | ○ | 収集した担当の記号（us-a など） |
| `updated` | ○ | 書いた日 |

確度とシナリオの型は、次の組み合わせを誤りにします。

- 確度が計画・目標なのに、シナリオの型が目標の見方ではない
- 確度がシナリオなのに、シナリオの型が見込みの側（シナリオの幅を除く）。中心の推計・現行政策なら確度はモデル予測にする

### 本文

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

## 判定（合意・分岐・孤立・見込みなし・沈黙）

`scripts/check.py` は、流れの見出し（見通しの最初の `trend_keys`）と年代の組（升目）ごとに判定します。規則の版は `vocab` ではなく `scripts/mtlib.py` の `RULE_VERSION` で、`dist/cdm.json` の各升目に書きます。決め方の理由は `docs/method.md` の 3 節です。

### 票

1. 1 発行元 1 票。票は見込みの見通しから作る。同じ発行元の見込みに支持と反対の両方があれば、その発行元の票は「混在」
2. 見込みの見通しが無い発行元は、幅の見通しが 2 つ以上のシナリオにあり、向きがそろうときだけ「シナリオの幅で一致」として 1 票にする
3. 目標の見通しは票にせず、目標の側に数える
4. 条件付きは支持の側に数える

### 判定

| 判定 | 条件 |
|---|---|
| 合意 | 支持の票が 3 発行元以上、反対の票が無く、支持の出典の地域が 2 つ以上 |
| 地域内合意 | 支持の票が 3 発行元以上、反対の票が無いが、出典の地域が 1 つだけ |
| 分岐 | 支持と反対の両方の票がある |
| 孤立 | 票が 1〜2 発行元で、向きが 1 つ |
| 逆の合意 | 反対の票が 3 発行元以上で、支持の票が無い |
| 見込みなし | 見通しはあるが、目標か、票にならない幅の見通しだけ |
| 沈黙 | その年代に見通しが無いが、前後の年代にはある |

- 分岐のうち、反対がどれも支持と同じ発行元（対象の地域・範囲の違いなど）で、発行元どうしは割れていないものに「†」を付ける
- 合意の根拠が推測とシナリオだけで、予測（確定・準確定・モデル予測・専門家予測）が 1 件も無いときは「*」を付ける

### 根拠の量・一致の度合い・箱

合意・分岐とは別の 2 つの軸で、向きの強さを見ます。1 発行元の反対で分岐になる判定だけでは、9 対 1 と 5 対 5 の違いが見えないためです。

| 軸 | 値と条件 |
|---|---|
| 根拠の量（`evidence`） | 十分: 票 5 以上・地域 3 以上・予測の確度を含む／中程度: 票 3 以上・地域 2 以上／限られる: それ以外 |
| 一致の度合い（`agreement`） | 多い側の票の割合（`share`。混在は両側に 0.5）が 0.8 以上で高い、0.6 以上で中程度、それ未満で低い。票が 1 つなら測らない |
| 箱（`box`） | 確立: 一致が高く根拠が十分／暫定: 一致が高く根拠が足りない／未決: 一致が高くなく根拠が中程度以上／決め手なし: それ以外 |

多い側の向きは `majority`（支持・反対・拮抗）です。閾値は試案で、見直したら規則の版を上げます。

### 目標と幅

| 項目 | 意味 |
|---|---|
| `goal` | 目標の見通しを持つ発行元（支持・反対） |
| `goal_gap` | 目標と見込みのずれ。目標を掲げる発行元があるのに、見込みが合意（地域内合意を含む）に達していない |
| `range` | 幅の見通しを持つ発行元と、向きが割れているか（`split`。割れていれば「シナリオしだい」） |
| `label_v1` | 目標とシナリオも 1 発行元 1 票に数える v1 の規則での判定。比べるために残す |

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

部品がそろう年代は、メインの部品（`parts`）のすべてがどこかの年代で合意に達するとき、合意にいちばん遅く達する部品が最初に合意した年代です。合意は見込みの票で数えます。合意に達しない部品があれば決めません。いちばん遅い部品と合意に達しない部品をボトルネックと呼びます。目標とシナリオも票に数える v1 の規則で同じ決め方をした年代も添えます（`aligned_bucket_v1`）。見込みでは決まらず v1 では決まるメインは、目標に頼ってそろって見えています。`INDEX.md` の「メインのメガトレンドと部品のサブシナリオ」と、MCP の `mt_tree` が示します。

あわせて、`kind` が事象・閾値の見通しで、1 つの出来事を表す流れ（`timing_event`）の時期が発行元の間で 20 年以上開いているものを「時期の分岐」として示します。方向が合っていても、時期は外れやすいためです。

## 配布の形（dist/）

`scripts/check.py --index` が作る生成物です。手で直しません。`datapackage.json`（Data Package v2）が表と列を記述し、`schema/` の JSON Schema で出典と見通しの形を検査できます。

| ファイル | 中身 |
|---|---|
| `dist/claims.jsonl` | 見通し 1 件 1 行。出典とシナリオを展開し、判定（`cdm`・`cdm_period`・`cdm_v1`）を添える |
| `dist/claims.csv` | 見通しの表 |
| `dist/sources.csv` | 出典の表（シナリオの id と見通しの件数つき） |
| `dist/scenarios.csv` | シナリオの表（型・見方・見通しの件数） |
| `dist/quantities.csv` | 数値のある見通しの縦長の表（1 行 1 値。単位は出典の書き方のまま） |
| `dist/cdm.json` | 判定の升目（票・根拠の量・一致の度合い・箱・目標・幅・規則の版） |
| `dist/cdm.csv` | 判定の升目の平らな表 |
| `dist/main_trends.json` | メインと部品のサブシナリオの木 |
