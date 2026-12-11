---
id: jst-lcs2023-2050-japan-network-power-100-600twh
title: 日本の通信網の消費電力は、省エネの技術を入れても2050年に100〜600TWhになり、その大半を無線基地局が占める
title_en: Even with energy-saving technologies, Japan's network power consumption reaches 100-600 TWh in 2050, mostly from wireless base stations
kind: トレンド
certainty: モデル予測
target_year: 2050
year_range: null
bucket: 2050-2059
scope: 日本
domain: [技術, 環境]
direction: 増加
quantity:
  value: 100
  unit: TWh（2050年の日本の通信網の消費電力。光電融合などが大きく効く楽観的なケースの値）
  low: 100
  high: 600
  baseline: 2030年は8〜20TWh（楽観〜控えめ）
conditions: 通信量の増加が続く前提で、控えめなケース（Modest）は2030年までと同じ改善の速さが続くと置き、楽観的なケース（Optimistic）は光電融合などの効果を大きく見込む。ルータと無線基地局の部品と、網の作り・ソフトウェアの効果を積み上げた推計。2050年は予測の信頼性は高くないと出典が断る
scenario: null
trend_keys: [compute-demand-growth, electricity-demand-growth, connectivity]
stance: 支持
trend_keys_proposed: ["network-energy-growth: 通信量の増加で通信網（特に無線基地局）の消費電力が大きく増え、省電力の技術が通信の伸びの前提になる"]
needs: [無線基地局の省電力化, 通信網の電力を織り込んだ電源の計画, 光と電子をつなぐ部品の低電力化]
functions: [energy-efficiency, communicate, energy-generate]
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

# 日本の通信網の消費電力は、省エネの技術を入れても2050年に100〜600TWhになり、その大半を無線基地局が占める

## 見通し
科学技術振興機構 低炭素社会戦略センター（JST LCS）は 2023 年 2 月の提案書で、日本の通信網の消費電力は 2050 年に、2030 年までと同じ速さで省エネが進む控えめなケースで 600 テラワット時（TWh）、光電融合などが大きく効く楽観的なケースで 100TWh になると推計した。このうち無線基地局が 340TWh（控えめ）、70TWh（楽観）を占める。2030 年は 20TWh（控えめ）、8TWh（楽観）にとどまる。

## 根拠と前提
同じシリーズの前の提案書が示した通信量の増加が続くことを前提に、電力の大きいルータと無線基地局の部品（光と電気の変換器、増幅器、アンテナ）の改良と、網の作り・ソフトウェアによる省電力の効果を積み上げた。無線基地局の増幅器は単体での省電力が難しく、ルータと基地局の電力の 8 割を待機の電力が占めるため、システムとソフトウェアの対策の寄与を大きく見込む。控えめなケースでは 2030 年から 2050 年に 30 倍に増え、通信量の伸びに省エネが追いつかない姿になる。2050 年の値は信頼性が高くないと出典は断っている。

## 技術・事業への含意
シリーズの最初の提案書が示した 2015 年度の日本の総電力使用量（911.4TWh）と比べると、控えめなケースの 600TWh はその約 3 分の 2 に当たる。この見通しが本当なら、国内の電源の計画に通信網の電力を織り込む必要が生じ、無線基地局の省電力化、光と電子をつなぐ部品の低電力化、通信の少ない時間帯に基地局を止める制御の需要が増えると考えられる。
