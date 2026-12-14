---
id: hfut-commsustain2026-2060-china-ai-electricity-2513twh
title: 追加の政策も技術の介入も無い慣性的な発展のシナリオでは、中国のAIの電力消費は2060年に2,513TWhに達する（技術主導のシナリオで1,905TWh、政策で抑えるシナリオで2,199TWh）
title_en: Under an inertia-development (business-as-usual) scenario, China's AI electricity consumption reaches 2,513 TWh in 2060 (1,905 TWh technology-driven, 2,199 TWh policy-constrained)
kind: 状態
certainty: モデル予測
target_year: 2060
year_range: null
bucket: 2060-2069
scope: 中国
domain: [技術]
direction: 増加
quantity:
  value: 2513
  unit: TWh/年（2060年の中国のAIの電力消費。慣性的な発展（ID）のシナリオ）
  low: 1905
  high: 2513
  baseline: null
conditions: 推計の期間は2025〜2060年。慣性的な発展（ID）は追加の政策も技術の介入も無い今の延長。技術主導（TD）は計算の需要の伸びと効率の向上を、政策制約（PC）は計算の能力と電力使用効率（PUE）の拡大を政策で強く抑えることを置く。2025年の値と途中の年の総量は本文に示されていない
scenario: 慣性的な発展（ID。技術主導（TD）・政策制約（PC）と並ぶ3つの消費のシナリオ）
trend_keys: [compute-demand-growth, electricity-demand-growth, ai-diffusion]
stance: 支持
trend_keys_proposed: []
needs: [AIの計算の電力効率の向上, データセンター向けの電源と送電の増強, 計算の能力の伸びを抑える政策の設計]
functions: [compute, energy-efficiency, energy-generate]
tech_domains: [計算・AI・ソフトウェア, 半導体・電子部品]
source:
  title: Net electricity savings from artificial intelligence depend on deployment efficiency in China's power system
  publisher: 合肥工業大学（HFUT）
  publisher_type: 学術
  region: 中国
  country: null
  year: 2026
  series: Communications Sustainability
  url: https://www.nature.com/articles/s44458-026-00080-4
  accessed: 2026-12-14
  language: en
verification: 確認済み
collected_by: hier-digital
updated: 2026-12-14
---

# 慣性的な発展のシナリオでは、中国のAIの電力消費は2060年に2,513TWhに達する

## 見通し
合肥工業大学の研究班は、中国の電力系統での人工知能（AI）の電力の消費と節約を 2025〜2060 年について動的に評価した。消費の側の 3 つのシナリオでは、2060 年の中国の AI の電力消費は、追加の政策も技術の介入も無い慣性的な発展（ID）で 2,513TWh、政策で計算の能力の拡大を抑える政策制約（PC）で 2,199TWh、需要の伸びと効率の向上が並ぶ技術主導（TD）で 1,905TWh になる。

## 根拠と前提
消費の 3 つのシナリオと、AI による電力系統の節約の 3 つの水準（効率的・典型・非効率）を掛け合わせた 9 つのシナリオで分析した。TD では学習の計算の消費が 2050 年ごろに 812TWh で頂点を迎えるとされる。2060 年に AI が節約する電力は効率的な場合 2,936TWh（全国の消費の 15.6%）、非効率な場合 1,093TWh（5.8%）と示されており、この割合から逆算すると全国の消費は約 18.8 兆 kWh で、ID の消費はその 1 割強にあたる（収集担当の計算）。2025 年の値と途中の年の総量は本文に無い。著者は Kaile Zhou・Ziwei Yang・Rong Hu（同大学 管理学院）で、Communications Sustainability（2026 年 5 月）に載った。

## 技術・事業への含意
（推論）今の延長で AI の電力消費が全国の 1 割強に達するなら、推論と学習の電力あたりの性能を上げる半導体と冷却、データセンター向けの電源と送電の増強の需要が大きく増えると考えられる。政策で抑えた場合との差（約 300TWh）は、計算の能力の配分と電力使用効率の規制が電力の計画に効くことを示すと考えられる。
