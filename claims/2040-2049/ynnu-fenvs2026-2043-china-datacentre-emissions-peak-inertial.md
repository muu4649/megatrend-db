---
id: ynnu-fenvs2026-2043-china-datacentre-emissions-peak-inertial
title: 今の立地のまま広がる慣性的な拡大（ラック数が2060年に約3,800万へ増えると置く）では、中国のデータセンターの電力由来の排出は2043年に2億7,460万トンで頂点を迎え、2023年の約2倍になる
title_en: Under inertial expansion (racks assumed to reach about 38 million by 2060), electricity-related emissions from China's data centres peak at 274.6 Mt CO2 in 2043, about twice the 2023 level
kind: 閾値
certainty: モデル予測
target_year: 2043
year_range: null
bucket: 2040-2049
scope: 中国
domain: [技術, 環境]
direction: 頂点
quantity:
  value: 274.6
  unit: 百万トンCO2（2043年の中国全国のデータセンターの電力由来の排出。慣性的な拡大の経路）
  low: null
  high: null
  baseline: 2023年に139.3百万トン（2016年は31.9百万トン）
conditions: 慣性的な拡大（S0）は歴史的な立地の構造のまま広がる経路。ラック数は2023年の810万から2060年に約3,800万へ増えると置く（論文は予測ではなくモデル上の仮定と断る）。ラックあたり2.5kW・負荷率1・電力使用効率（PUE）は一定。省ごとの電力の脱炭素は2030年の頂点・2060年の中立の目標に沿って下がると置く
scenario: 慣性的な拡大（S0。4つの統治の経路の基準）
trend_keys: [compute-demand-growth, ict-emissions-growth, electricity-demand-growth]
stance: 支持
trend_keys_proposed: []
needs: [データセンターの電力の脱炭素, データセンターの冷却と電源の省エネルギー, 西部の電源と東部の需要を結ぶ送電]
functions: [compute, energy-efficiency, heat-manage, energy-transmit]
tech_domains: [計算・AI・ソフトウェア, 送配電・パワーエレクトロニクス]
source:
  title: Spatial governance of China's data-center expansion as a climate-action lever under resource and digital lock-in
  publisher: 雲南師範大学（YNNU）
  publisher_type: 学術
  region: 中国
  country: null
  year: 2026
  series: Frontiers in Environmental Science
  url: https://www.frontiersin.org/journals/environmental-science/articles/10.3389/fenvs.2026.1990264/full
  accessed: 2026-12-14
  language: en
verification: 確認済み
collected_by: hier-digital
updated: 2026-12-14
---

# 慣性的な拡大では、中国のデータセンターの電力由来の排出は2043年に2億7,460万トンで頂点を迎え、2023年の約2倍になる

## 見通し
雲南師範大学の研究班は、中国の省ごとのデータセンターの能力と電力由来の排出を 2016〜2023 年について組み立て直し、2060 年までの 4 つの統治の経路を模擬した。歴史的な立地の構造のまま広がる慣性的な拡大（S0）では、全国の排出は 2023 年の 1 億 3,930 万トン（二酸化炭素）から増え、2043 年に 2 億 7,460 万トンで頂点を迎える。その後は電力の脱炭素が進んで下がるが、2060 年も 1 億 8,430 万トンと 2023 年を上回る。

## 根拠と前提
ラック数は 2023 年の 810 万から 2060 年に約 3,800 万へ増えると置き、論文はこれを予測ではなくモデル上の仮定と断る。ラックあたり 2.5kW、負荷率は 1、電力使用効率（PUE）は一定で、人工知能（AI）の需要は個別に扱わずラック数の伸びに含めた。排出係数は生態環境部の地域の系統の係数を起点に、省ごとに違う速さで下がると置く。2024 年の中国のデータセンターの電力消費は約 166TWh（全国の 1.68%）と引かれている。ラックの伸びと効率の改善の速さで値は大きく変わる。著者は Siyu Chen・Kun Yang ほかで、Frontiers in Environmental Science（2026 年 10 月）に載った。

## 技術・事業への含意
（推論）計算の需要の伸びが電力の脱炭素より速い 2040 年代前半まで排出が増え続けるなら、それまでの時期にデータセンターの冷却と電源の効率化、再生可能エネルギーの直接の調達、西部の電源と東部の需要を結ぶ送電と計算の網の需要が大きいと考えられる。頂点の後も排出が 2023 年を上回るため、効率の改善は長く求められると考えられる。
