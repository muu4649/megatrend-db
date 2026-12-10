---
id: jpl-sentry-2290-bennu-cumulative-impact
title: 小惑星ベンヌが2290年までに地球に衝突する累積の確率は約1,750分の1（0.057%）と見積もられている
title_en: Asteroid Bennu has a cumulative impact probability of about 1 in 1,750 through 2290
kind: 事象
certainty: モデル予測
target_year: 2290
year_range: [2178, 2290]
bucket: 2201-2300
scope: 世界
domain: [宇宙・地球]
direction: 出現
quantity:
  value: 0.057
  unit: "%（2178〜2290年の累積衝突確率）"
  low: null
  high: null
  baseline: 衝突の可能性がある日付は157通り
conditions: 1999年9月〜2020年10月の観測による軌道解（2021年7月14日計算）。軌道の不確かさをモンテカルロ法で広げた計算で、観測が加われば確率は変わる
scenario: null
trend_keys: [space-hazards]
stance: 支持
trend_keys_proposed: []
needs: [数百年先までの小惑星の衝突リスクの監視, 衝突を回避する惑星防衛の手段]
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

# 小惑星ベンヌが2290年までに地球に衝突する累積の確率は約1,750分の1（0.057%）と見積もられている

## 見通し
航空宇宙局（NASA）ジェット推進研究所（JPL）の衝突監視の仕組み Sentry は、小惑星ベンヌ（直径約 0.49 km）について、2178 年 9 月から 2290 年 9 月までの 157 通りの衝突の可能性を挙げ、その累積の確率を 5.7×10⁻⁴（約 1,750 分の 1）としている。最も確率が高いのは 2182 年 9 月 24 日だが、2187 年・2192 年など 23 世紀の終わり近くまで、いずれも 9 月下旬の日付に小さな可能性が並ぶ。

## 根拠と前提
1999 年 9 月から 2020 年 10 月までの観測による軌道解（2021 年 7 月 14 日計算）から、軌道の不確かさをモンテカルロ法で広げて求めた値である。累積の危険度（パレルモ・スケール）は −1.40 で、背景の危険より小さい。衝突の可能性のある日付が 9 月下旬に集まるのは、ベンヌの軌道が地球の軌道に近づく時期が決まっているためと考えられる。数百年先の軌道は、太陽の熱による小さな力や他の天体への接近で大きく分かれるため、観測が加われば値は変わる。

## 技術・事業への含意
1 つの天体を 300 年近く先まで見張り続ける必要があることを示す例と考えられる。超長期の軌道計算の精度を上げる観測と、軌道の分かれ目を早く確かめる手段の需要が続くと考えられる。また、確率が小さくても影響が大きい事象を、世代を越えてどう監視・記録し続けるかという、観測データを長く残す仕組みの需要にもつながると考えられる。
