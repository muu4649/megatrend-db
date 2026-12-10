---
id: jpl-sentry-2182-bennu
title: 小惑星ベンヌが2182年9月24日に地球に衝突する確率は約2,700分の1（0.037%）と見積もられている
title_en: Asteroid Bennu has an estimated impact probability of about 1 in 2,700 on 24 September 2182
kind: 事象
certainty: モデル予測
target_year: 2182
year_range: null
bucket: 2101-2200
scope: 世界
domain: [宇宙・地球]
direction: 出現
quantity:
  value: 0.037
  unit: "%（2182年9月24日の衝突確率）"
  low: null
  high: null
  baseline: 衝突時のエネルギーはTNT換算で約1,421メガトン
conditions: 1999年9月〜2020年10月の観測による軌道解（2021年7月14日計算）。軌道の不確かさをモンテカルロ法で広げた計算で、観測が加われば確率は変わる
scenario: null
trend_keys: [space-hazards, astronomical-events]
stance: 支持
trend_keys_proposed: []
needs: [小惑星の軌道を長期に精密に予測する観測, 衝突を回避する惑星防衛の手段]
functions: [space-protect, sense-measure]
tech_domains: [宇宙, センサ・計測]
source:
  title: "Sentry: Earth Impact Monitoring - 101955 Bennu (1999 RQ36)（Sentry Data API）"
  publisher: 航空宇宙局 ジェット推進研究所 地球近傍天体研究センター（NASA JPL CNEOS）
  publisher_type: 公的研究機関
  region: 米国
  country: null
  year: 2021
  series: JPL Sentry 衝突リスク表
  url: https://ssd-api.jpl.nasa.gov/sentry.api?des=101955
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# 小惑星ベンヌが2182年9月24日に地球に衝突する確率は約2,700分の1（0.037%）と見積もられている

## 見通し
航空宇宙局（NASA）ジェット推進研究所（JPL）の地球近傍天体研究センター（CNEOS）が運用する衝突監視の仕組み Sentry によると、直径約 0.49 km の小惑星ベンヌ（101955 Bennu）が 2182 年 9 月 24 日に地球に衝突する確率は 3.7×10⁻⁴（約 2,700 分の 1）である。同天体で衝突の可能性がある日付のうち、この日が最も確率が高い。衝突した場合のエネルギーは TNT 換算で約 1,421 メガトン、地球に対する接近速度は秒速約 6 km とされる。

## 根拠と前提
1999 年 9 月から 2020 年 10 月までの観測による軌道解（2021 年 7 月 14 日計算）をもとに、軌道の不確かさをモンテカルロ法で広げ、地球に当たる仮想の軌道を数えた結果である。危険度を背景の危険と比べる対数の尺度（パレルモ・スケール）は −1.58 で、同じ期間に同じ規模の天体が偶然当たる危険より小さい。新しい観測が加われば確率は上がることも下がることもあり、確定した予定ではない。

## 技術・事業への含意
確率は小さいが、22 世紀に向けて監視を続ける対象として残ると考えられる。数百年先までの軌道を詰めるための観測（地上レーダー・宇宙望遠鏡）と、太陽光の熱の放射による軌道のわずかなずれの測定、軌道を変える惑星防衛の手段（体当たりで押す方法など）の需要が続くと考えられる。衝突確率の扱いは、超長期の災害リスクを保険や公共の計画にどう組み込むかの例にもなると考えられる。
