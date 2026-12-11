---
id: jst-lcs2023-2050-network-power-3000-14000twh
title: 省エネの技術を入れても、世界の通信網の消費電力は2050年に3,000〜14,000TWhに増え、大半を無線基地局が占める
title_en: Even with energy-saving technologies, global network power consumption grows to 3,000-14,000 TWh in 2050, mostly from wireless base stations
kind: トレンド
certainty: モデル予測
target_year: 2050
year_range: null
bucket: 2050-2059
scope: 世界
domain: [技術, 環境]
direction: 増加
quantity:
  value: 3000
  unit: TWh（2050年の世界の通信網の消費電力。光電融合などが大きく効く楽観的なケースの値）
  low: 3000
  high: 14000
  baseline: 今の技術のまま省エネをしなければ2050年に400PWh（同じシリーズの前の提案書）
conditions: 控えめなケース（Modest）は2030年までと同じ改善の速さが続くと置き、楽観的なケース（Optimistic）は光電融合などの効果を大きく見込む。ルータと無線基地局の部品と、網の作り・ソフトウェアの効果を積み上げた推計。2050年は遠い将来で予測の信頼性は高くないと出典が断る
scenario: null
trend_keys: [compute-demand-growth, electricity-demand-growth, connectivity]
stance: 支持
trend_keys_proposed: ["network-energy-growth: 通信量の増加で通信網（特に無線基地局）の消費電力が大きく増え、省電力の技術が通信の伸びの前提になる"]
needs: [無線基地局の省電力化, 光と電子をつなぐ部品の低電力化, 通信の少ない時間に機器を止める制御]
functions: [energy-efficiency, communicate]
tech_domains: [通信・ネットワーク, 光・フォトニクス, 半導体・電子部品]
source:
  title: 情報化社会の進展がエネルギー消費に与える影響（Vol.5）―ネットワーク関連消費エネルギー低減の技術課題とその解決手段―（LCS-FY2022-PP-05）
  publisher: 科学技術振興機構 低炭素社会戦略センター（JST LCS）
  publisher_type: 公的研究機関
  region: 日本
  country: null
  year: 2023
  series: 情報化社会の進展がエネルギー消費に与える影響
  url: https://www.jst.go.jp/lcs/pdf/fy2022-pp-05.pdf
  accessed: 2026-12-10
  language: ja
verification: 確認済み
collected_by: comm-a
updated: 2026-12-10
---

# 省エネの技術を入れても、世界の通信網の消費電力は2050年に3,000〜14,000TWhに増え、大半を無線基地局が占める

## 見通し
科学技術振興機構 低炭素社会戦略センター（JST LCS）は 2023 年 2 月の提案書で、世界の通信網の消費電力は 2050 年に、2030 年までと同じ速さで省エネが進む控えめなケースで 14,000 テラワット時（TWh）、光電融合などが大きく効く楽観的なケースでも 3,000TWh になると推計した。このうち無線基地局が 11,000TWh（控えめ）、2,500TWh（楽観）と大半を占める。日本では 600TWh（控えめ）、100TWh（楽観）とする。

## 根拠と前提
同じシリーズの前の提案書は、通信量が増え続け今の技術のまま省エネをしなければ、世界の通信網の消費電力が 2030 年に 2,400TWh、2050 年に 400 ペタワット時（PWh）に達するとしていた。本提案書は、電力の大きいルータと無線基地局の部品（光と電気の変換器、増幅器、アンテナ）と、網の作り・ソフトウェアの効果を積み上げて、抑えられる幅を見積もった。2030 年は控えめで 640TWh、楽観で 170TWh にとどまり、許容できない水準には届かないとする。待機の電力がルータと基地局の電力の 8 割を占め、増幅器だけの省電力は難しいため、網の作りとソフトウェアの対策が鍵になるとする。2050 年の値は信頼性が高くないと断っている。

## 技術・事業への含意
控えめなケースの 14,000TWh は、シリーズの最初の提案書が示した今の世界の消費電力（約 24PWh）の半分を超え、通信の需要の伸びを電力が縛る可能性を示す。この見通しが本当なら、無線基地局の省電力化、光と電子をつなぐ部品（光電融合）の低電力化、通信の少ない時間に機器を止める制御の需要が大きく増えると考えられる。
