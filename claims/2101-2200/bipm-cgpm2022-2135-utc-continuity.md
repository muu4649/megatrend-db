---
id: bipm-cgpm2022-2135-utc-continuity
title: 国際度量衡総会は2035年までにうるう秒の基準を広げ、協定世界時を少なくとも1世紀（2130年代まで）途切れさせない方針を決めた
title_en: The CGPM decided to widen the UT1-UTC tolerance by 2035 so that UTC stays continuous for at least a century
kind: 状態
certainty: 計画・目標
target_year: 2135
year_range: null
bucket: 2101-2200
scope: 世界
domain: [技術]
direction: 維持
quantity:
  value: 100
  unit: 年（協定世界時を途切れさせない期間、少なくとも）
  low: null
  high: null
  baseline: 2035年以前に世界時（UT1）と協定世界時（UTC）の差の上限を広げる
conditions: 国際度量衡委員会（CIPM）が新しい上限の値と見直しの期間を提案し、実施されることが前提
scenario: null
trend_keys: [calendar-time, digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [うるう秒に頼らない時刻の配信と同期, 天文の時刻と原子時の差を扱う長期の仕組み]
functions: [time-position, communicate]
tech_domains: [通信・ネットワーク, センサ・計測]
source:
  title: "Resolution 4 of the 27th CGPM (2022): On the use and future development of UTC"
  publisher: 国際度量衡局（BIPM）／国際度量衡総会（CGPM）
  publisher_type: 国際機関
  region: 国際
  country: null
  year: 2022
  series: CGPM Resolutions
  url: https://www.bipm.org/en/cgpm-2022/resolution-4
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# 国際度量衡総会は2035年までにうるう秒の基準を広げ、協定世界時を少なくとも1世紀（2130年代まで）途切れさせない方針を決めた

## 見通し
2022 年の第 27 回国際度量衡総会（CGPM）は決議 4 で、地球の自転にもとづく世界時（UT1）と協定世界時（UTC）の差の上限を 2035 年またはそれ以前に引き上げると決めた。国際度量衡委員会（CIPM）には、少なくとも 1 世紀にわたって UTC の連続を保てる新しい上限の値を提案するよう求めている。実施が 2035 年なら、うるう秒による時刻の不連続は少なくとも 2130 年代まで起きないことになる（年は 2035 年に 100 年を足した目安）。

## 根拠と前提
決議は、うるう秒による時刻の飛びが、衛星測位、電気通信、送電などの重要なデジタル基盤に深刻な誤作動を起こす危険を挙げている。また通信網や衛星測位の運用者が、合意された標準の無いばらばらの方法でうるう秒を処理していること、地球の自転の最近の観測から、想定も試験もされたことのない初めての負のうるう秒が必要になる可能性があることにも触れている。新しい上限の値と見直しの時期は、まだ決まっていない。

## 技術・事業への含意
うるう秒の扱いが不要になれば、通信・金融取引・電力網の時刻同期の運用は単純になると考えられる。一方で、UT1 と UTC の差は 1 世紀のあいだ広がり続けるため、天文観測・衛星の追跡・航法など地球の向きを正確に必要とする分野では、差を補正する情報の配信と処理の需要が増えると考えられる。
