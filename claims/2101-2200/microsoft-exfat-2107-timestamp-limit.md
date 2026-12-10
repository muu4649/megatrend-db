---
id: microsoft-exfat-2107-timestamp-limit
title: ファイルシステムexFATの日付は2107年までしか記録できず、2108年以後の時刻を表せない
title_en: The exFAT file system can record years only up to 2107
kind: 閾値
certainty: 確定
target_year: 2107
year_range: null
bucket: 2101-2200
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 2107
  unit: 年（年の欄で表せる最後の年）
  low: null
  high: null
  baseline: 年の欄は1980年を0とする7ビット（0〜127）
conditions: exFATの仕様（改訂1.00）の時刻の欄を使う場合
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [持ち運ぶ記録媒体の時刻の形式の更新, 機器の組み込みソフトウェアの長期の保守]
functions: [time-position, data-store]
tech_domains: [記録・保存, 計算・AI・ソフトウェア]
source:
  title: exFAT File System Specification（Revision 1.00）
  publisher: マイクロソフト（Microsoft）
  publisher_type: 企業
  region: 米国
  country: null
  year: 2025
  series: Microsoft Learn - Win32 apps
  url: https://learn.microsoft.com/en-us/windows/win32/fileio/exfat-specification
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# ファイルシステムexFATの日付は2107年までしか記録できず、2108年以後の時刻を表せない

## 見通し
マイクロソフトが公開する exFAT の仕様書（改訂 1.00）は、ファイルの作成・変更・アクセスの時刻を記録する欄のうち、年の欄を 1980 年からの差で表し、値 0 を 1980 年、値 127 を 2107 年と定めている。このため exFAT の時刻の欄は 2107 年 12 月 31 日より後の日付を表せない。

## 根拠と前提
年の欄は 7 ビットで、0〜127 のすべての値が有効とされる。時刻は 2 秒単位の欄に 10 ミリ秒単位の補いの欄を足し、協定世界時（UTC）からのずれを 15 分刻みで記録する欄も持つ。仕様の改訂で欄の幅を広げない限り、上限は動かない。仕様書のページは 2025 年 7 月に更新されている。

## 技術・事業への含意
exFAT はメモリーカードや USB メモリなど、機器の間でデータを受け渡す媒体で広く使われていると考えられる。カメラ・計測器・車載機器のように一度出荷すると長く使われる機器では、22 世紀初めに日付が記録できなくなる問題が残るため、時刻の形式を更新できる設計や、ファイルの時刻に頼らない記録の仕組みの需要が生まれると考えられる。上限より前でも、保守の期限や保存期間の計算で 2108 年以後の日付を扱う場面で不具合が表に出ると考えられる。
