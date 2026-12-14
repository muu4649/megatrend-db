---
id: hfut-commsustain2026-2040-ai-net-saving-130pct-best-case
title: AIによる電力系統の効率化が進み技術も伸びる最良のシナリオでは、中国でAIが節約する電力は2040年に自らの消費の1.3倍（純節約率130.3%）になるが、節約の効率が典型か低いシナリオでは2060年までに消費を上回らない
title_en: In the best scenario (efficient deployment, technology-driven), AI saves 1.3 times the electricity it consumes in China's power system by 2040, but with typical or inefficient deployment net savings are not reached by 2060
kind: 閾値
certainty: シナリオ
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 中国
domain: [技術, 環境]
direction: 到達
quantity:
  value: 130.3
  unit: '%（2040年の純節約率。AIが電力系統で節約する電力÷AIの電力消費。最良のシナリオ）'
  low: null
  high: null
  baseline: 100%（節約と消費が釣り合う点）
conditions: 9つのシナリオ（消費の3つ×節約の3つ）のうち最良の効率的・技術主導（Efficient-TD）。効率的・政策制約は2040年ごろ、効率的・慣性的な発展は2050年に純節約に届く。節約の効率が典型か非効率なら、どの消費のシナリオでも2060年までに届かない。純節約率は2050〜2055年に技術の飽和で約1割下がる
scenario: 効率的・技術主導（Efficient-TD。9つのシナリオの最良）
trend_keys: [compute-demand-growth, electricity-demand-growth, ai-diffusion]
stance: 条件付き
trend_keys_proposed: []
needs: [AIによる発電・送配電・需要の運用の最適化, AIの導入の地域の釣り合い, AIの電力消費の効率化]
functions: [decide-autonomy, energy-efficiency, compute]
tech_domains: [計算・AI・ソフトウェア, 送配電・パワーエレクトロニクス]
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

# 最良のシナリオでは、中国でAIが節約する電力は2040年に自らの消費の1.3倍になる

## 見通し
合肥工業大学の研究班は、人工知能（AI）が中国の電力系統で節約する電力と、AI 自身が使う電力の比（純節約率）を 2025〜2060 年について評価した。節約が効率的で技術主導の最良のシナリオでは、純節約率は 2040 年に 130.3% に達し、AI は使う以上の電力を系統で節約する。純節約率は 2050 年まで上がり、その後は技術の飽和で 2055 年までに約 1 割下がる。

## 根拠と前提
AI の消費の 3 つのシナリオ（技術主導・政策制約・慣性的な発展）と、節約の 3 つの水準（効率的・典型・非効率）を掛け合わせた。純節約に届くのは節約が効率的な 3 つだけで、政策制約は 2040 年ごろ、慣性的な発展は 2050 年に届く。典型か非効率な節約では、どの消費のシナリオでも 2060 年までに届かない。節約の大部分は発電と電力の使用の側で生じ、地域の差が大きいとされる。本文の一部に純節約率の数字の書き誤りとみられる箇所（効率的・政策制約の「23%」）がある。著者は Kaile Zhou・Ziwei Yang・Rong Hu（Communications Sustainability、2026 年 5 月）。

## 技術・事業への含意
（推論）AI の電力の負担が系統の効率化で相殺されるかは導入の質しだいなので、発電の予測、送配電の制御、需要の調整に AI を組み込む技術と、その効果を測る仕組みの需要が増えると考えられる。効率的でなければ消費が節約を上回り続けるため、AI の計算そのものの省電力化の需要も続くと考えられる。
