---
id: vopson2020-2305-information-power-exceeds-planetary-power
title: デジタル情報の生産が年20%で伸び続けると、約285年後（2300年ごろ）には書き込みに要る電力だけで今の世界の消費電力を上回る
title_en: If digital information production keeps growing 20% a year, in about 285 years (around 2305) the power needed just to write it at the Landauer limit would exceed today's total planetary power consumption
kind: 閾値
certainty: 推測
target_year: 2305
year_range: null
bucket: 2301-2400
scope: 世界
domain: [技術, 環境]
direction: 到達
quantity:
  value: 285
  unit: 年（2020年から数えて、デジタル情報の書き込みに要る電力が今の世界の消費電力を上回るまで。年20%の伸び）
  low: null
  high: null
  baseline: 2020年ごろのデジタル情報の生産は年約7.3×10^21ビット。今の世界の消費電力は論文の表記で18.5 TW
conditions: デジタル情報の生産が年20%で伸び続け、1ビットの書き込みに要るエネルギーが熱力学の下限（ランダウアーの原理による k_B T ln2、室温で約18 meV）まで下がったと置いた場合
scenario: null
trend_keys: [compute-demand-growth, computing-limits]
stance: 支持
trend_keys_proposed: []
needs: [書き込みと保存のエネルギーを熱力学の下限に近づける記憶の技術, 残す情報を選んで不要な情報を消す管理の仕組み]
functions: [data-store, energy-efficiency, compute]
tech_domains: [記録・保存, 半導体・電子部品]
source:
  title: The information catastrophe
  publisher: Melvin M. Vopson（ポーツマス大学）、AIP Advances
  publisher_type: 学術
  region: 欧州
  country: 英国
  year: 2020
  series: null
  url: https://doi.org/10.1063/5.0019941
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# デジタル情報の生産が年20%で伸び続けると、約285年後（2300年ごろ）には書き込みに要る電力だけで今の世界の消費電力を上回る

## 見通し
AIP Advances（10 巻, 2020 年）の論文で Vopson は、地球で毎年作られるデジタル情報が年 20% で伸び続けると、約 285 年後（2300 年ごろ）には、その書き込みだけに要る電力が今の世界の消費電力を上回ると見積もった（要旨では約 300 年）。伸びが年 5% なら約 1060 年後、年 50% なら約 130 年後になる。

## 根拠と前提
1 日に約 2.5×10^18 バイトが作られるという推計から年間の生産を約 7.3×10^21 ビットと置き、1 ビットの書き込みに要るエネルギーが熱力学の下限（ランダウアーの原理）まで下がったと仮定して積み上げた。今の機器は下限よりはるかに多くのエネルギーを使うため、著者はこの見積もりを控えめなものとみる。一方で、古い情報が消されることや、人口の伸びと普及が鈍れば生産が頭打ちになりうることも断っている。出版された版は今の世界の消費電力を 18.5 TW と書きつつ 18.5×10^15 W として計算しており、arXiv の原稿（18.5×10^12 W で計算）では約 246 年（2266 年ごろ）となる。指数関数の伸びをそのまま延ばした外挿である。

## 技術・事業への含意
この見通しは、情報の量の伸びがいずれエネルギーの制約に当たることを示しており、書き込みと保存のエネルギーを下限に近づける記憶の技術への需要が長い目で増えると考えられる。あわせて、すべてを残すのではなく、残す情報を選んで不要な情報を消す管理の仕組みの重みが増すと考えられる。いずれも出典にない推論である。
