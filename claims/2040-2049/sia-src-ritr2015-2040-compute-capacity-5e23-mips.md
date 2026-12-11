---
id: sia-src-ritr2015-2040-compute-capacity-5e23-mips
title: 世界の計算の能力は2040年に約5×10^23 MIPSに増え、そのうち汎用の計算機は約5×10^19 MIPSにとどまる
title_en: The world's effective capacity to compute information rises to about 5×10^23 MIPS by 2040, of which general-purpose computing is only about 5×10^19 MIPS
kind: トレンド
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 世界
domain: [技術]
direction: 増加
quantity:
  value: 5.0e+23
  unit: MIPS（世界の計算の能力の合計。100万命令/秒が単位）
  low: null
  high: null
  baseline: 汎用の計算機の分は2040年に約5×10^19 MIPS。1986〜2007年の実績の推計（Hilbert・López）の延長
conditions: Hilbert・López（2011）による世界の情報処理の能力の推計の伸びを2040年まで延ばした場合
scenario: null
trend_keys: [compute-demand-growth]
stance: 支持
trend_keys_proposed: []
needs: [専用の計算機（画像処理・AI・制御）の大量の供給, 計算の能力に見合う電力と冷却, 計算を分散して受け持つ機器の設計]
functions: [compute, energy-efficiency]
tech_domains: [半導体・電子部品, 計算・AI・ソフトウェア]
source:
  title: "Rebooting the IT Revolution: A Call to Action"
  publisher: 米国半導体工業会（SIA）・半導体研究協会（SRC）
  publisher_type: シンクタンク
  region: 米国
  country: null
  year: 2015
  series: null
  url: https://www.semiconductors.org/wp-content/uploads/2018/06/RITR-WEB-version-FINAL.pdf
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# 世界の計算の能力は2040年に約5×10^23 MIPSに増え、そのうち汎用の計算機は約5×10^19 MIPSにとどまる

## 見通し
米国半導体工業会（SIA）と半導体研究協会（SRC）の報告（2015 年）の付録は、世界の技術が実際に情報を計算できる能力が 2040 年に約 5×10^23 MIPS（1 秒に 100 万命令を 1 とする単位）に増えると見込む。そのうち汎用の計算機（パソコンやサーバーの中央処理装置など）が受け持つのは約 5×10^19 MIPS で、大部分は特定の用途に向けた計算の機器が担う形になる。

## 根拠と前提
Hilbert・López（2011, Science）が 1986〜2007 年の世界の情報処理の能力を機器ごとに数えた推計を、同じ伸びのまま 2040 年まで延ばした値である。数値は伸びの率の仮定に強く左右され、計算の需要の伸びが鈍れば下がり、AI の計算のように速く伸びる分野が加われば上がりうる。報告はこの計算の量から必要なビットの反転の数と計算のエネルギーを見積もっており、効率が今のままなら 2040 年に計算のエネルギーが世界のエネルギーの生産を上回るという見通しの土台になっている。

## 技術・事業への含意
この見通しが本当なら、計算の大部分を担う専用の回路（画像処理・AI・通信・制御など）とその製造の需要が増えると考えられる。計算の能力の伸びに見合う電力と冷却、計算を端末・基地局・データセンターに分けて受け持たせる設計の需要も増えると考えられる。いずれも出典にない推論である。
