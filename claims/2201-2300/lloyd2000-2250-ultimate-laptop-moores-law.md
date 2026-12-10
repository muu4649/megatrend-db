---
id: lloyd2000-2250-ultimate-laptop-moores-law
title: ムーアの法則がこのまま続けば、250年後（2250年ごろ）に計算機は物理法則が許す上限（1kgで毎秒10^51回の演算）に届く
title_en: If Moore's law could be extrapolated, computers would reach the physical limit of the "ultimate laptop" (10^51 operations per second per kilogram) in about 250 years, around 2250
kind: 閾値
certainty: 推測
target_year: 2250
year_range: null
bucket: 2201-2300
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 1.0e+51
  unit: 回/秒（質量1kg・体積1リットルの「究極のノートパソコン」の演算の速さの上限。記憶は約10^31ビット）
  low: null
  high: null
  baseline: 2000年ごろの計算機は約10^10ビットに毎秒約10^10回の演算。差は約40桁
conditions: 計算の性能が約2年ごとに倍になる伸び（ムーアの法則）がこの先も続くと置いた場合。著者自身はそれをきわめて起こりにくいとみる
scenario: null
trend_keys: [computing-limits]
stance: 支持
trend_keys_proposed: []
needs: [エネルギーと物質を余さず計算に使う新しい計算の原理, 量子の状態を制御して計算する技術]
functions: [compute, data-store]
tech_domains: [計算・AI・ソフトウェア, 半導体・電子部品]
source:
  title: Ultimate physical limits to computation
  publisher: Seth Lloyd（マサチューセッツ工科大学（MIT））、Nature
  publisher_type: 学術
  region: 米国
  country: null
  year: 2000
  series: null
  url: https://doi.org/10.1038/35023282
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# ムーアの法則がこのまま続けば、250年後（2250年ごろ）に計算機は物理法則が許す上限（1kgで毎秒10^51回の演算）に届く

## 見通し
Nature（406 巻, 2000 年）の論文で Seth Lloyd は、光の速さ・プランク定数・重力定数から、質量 1 kg・体積 1 リットルの計算機が出せる性能の上限を毎秒約 10^51 回の演算と約 10^31 ビットの記憶と見積もった。当時の計算機（約 10^10 ビットに毎秒約 10^10 回）との差は約 40 桁で、ムーアの法則の指数関数の伸びを延ばせば、この差は 250 年（2250 年ごろ）で埋まると述べる。

## 根拠と前提
演算の速さの上限は、量子力学で一つの状態が区別できる別の状態へ移るのに要る時間がエネルギーで決まることから出し、1 kg の質量をすべてエネルギー（約 9×10^16 J）として使う前提を置く。記憶の上限は系の取りうる状態の数（エントロピー）から出す。どちらも物質をすべて放射に近い状態に変えて制御する極端な想定で、著者自身も、ムーアの法則をそこまで延ばすことはきわめて起こりにくいと断っている。したがって、これは 2250 年の予測ではなく、指数関数の伸びの先にある物理の天井までの距離を示したものである。論文は arXiv に載った原稿（2000 年 2 月の版）で確かめた。

## 技術・事業への含意
この見通しは今の技術の延長がいつまでも続かないことを示しており、物理の上限に近づくには、量子の状態を直接に制御して計算する技術や、エネルギーと物質を余さず計算に使う新しい計算の原理が要ると考えられる。逆に言えば、今の計算機と物理の上限の間には数十桁の余地が残っており、計算の効率を高める研究の需要は長く続くと考えられる。いずれも出典にない推論である。
