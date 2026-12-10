---
id: gpsgov-2137-cnav-week-number-rollover
title: GPSの新しい民間用の航法メッセージ（CNAV）の13ビットの週番号は2137年に初めて一巡する
title_en: The 13-bit week number in GPS's modernized civil navigation message (CNAV) will not roll over until 2137
kind: 閾値
certainty: 確定
target_year: 2137
year_range: null
bucket: 2101-2200
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 13
  unit: ビット（CNAVの週番号の幅）
  low: null
  high: null
  baseline: 従来の信号（C/Aコード・LNAV）は10ビットで約19.7年ごとに一巡し、次は2038年11月20日
conditions: 新しい民間用の信号のCNAVを使う受信機の場合
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [測位の受信機の新しい信号への移行, 時刻の同期に衛星測位を使う設備の長期の保守]
functions: [time-position, communicate]
tech_domains: [通信・ネットワーク, 宇宙, センサ・計測]
source:
  title: GPS Week Number Rollover（GPS.gov、アーカイブ版）
  publisher: 宇宙を使う測位・航法・時刻の国家調整室（National Coordination Office for Space-Based PNT）
  publisher_type: 政府
  region: 米国
  country: null
  year: 2025
  series: GPS.gov
  url: https://archive.gps.gov/support/user/rollover/
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# GPSの新しい民間用の航法メッセージ（CNAV）の13ビットの週番号は2137年に初めて一巡する

## 見通し
米国政府の全地球測位システム（GPS）の公式サイト（宇宙を使う測位・航法・時刻の国家調整室が運営）によると、新しい民間用の信号は、週番号を 13 ビットで表す航法メッセージ（CNAV）を使っており、この週番号は 2137 年まで一巡しない。一方、従来の C/A コードと航法メッセージ（LNAV）だけを使う機器では、次の一巡が 2038 年 11 月 20 日に来る。

## 根拠と前提
従来の信号は週番号を 10 ビットで送るため、約 19.7 年ごとに 0 に戻り、1999 年 8 月と 2019 年 4 月 6 日に一巡が起きた。一巡を正しく扱えない受信機では、日付を誤るおそれがあると考えられる。新しい信号では週番号の幅が 13 ビットに広がり、一巡までの期間が大きく延びる。サイトは 2025 年 2 月以後、人手不足のため更新されていないと注記している。

## 技術・事業への含意
衛星測位は位置だけでなく、通信網・電力網・金融の取引の時刻の同期にも広く使われていると考えられる。2038 年の一巡を避けるため、新しい信号に対応した受信機への置き換えと、組み込みのソフトウェアの更新の需要が 2030 年代に増えると考えられる。新しい信号でも 22 世紀に一巡が来るため、長く使う基盤の設備には、週番号の一巡を前提にした設計が求められると考えられる。
