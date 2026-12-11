---
id: apple-tn1150-2040-hfsplus-date-limit
title: Macの旧来のファイルシステムHFS Plusの日付は2040年2月6日に上限に達する
title_en: Dates in Apple's HFS Plus file system reach their maximum on 6 February 2040
kind: 閾値
certainty: 確定
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 2040
  unit: 年（表せる最後の時刻は2月6日6時28分15秒 GMT）
  low: null
  high: null
  baseline: 1904年1月1日0時（GMT）からの秒を符号なし32ビットで数える
conditions: HFS Plusの形式で記録された日付の場合
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [古い記録媒体・バックアップの形式の移行, 長期保存のデータの時刻情報の互換性]
functions: [time-position, data-store]
tech_domains: [記録・保存, 計算・AI・ソフトウェア]
source:
  title: "Technical Note TN1150: HFS Plus Volume Format"
  publisher: アップル（Apple）
  publisher_type: 企業
  region: 米国
  country: null
  year: 2004
  series: Apple Developer Documentation Archive
  url: https://developer.apple.com/library/archive/technotes/tn/tn1150.html
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# Macの旧来のファイルシステムHFS Plusの日付は2040年2月6日に上限に達する

## 見通し
アップルの技術文書 TN1150 によると、ファイルシステム HFS Plus はボリュームの見出しやカタログの記録に日付を、1904 年 1 月 1 日 0 時（グリニッジ標準時）からの秒数として符号なし 32 ビットの整数で記録する。このため表せる最大の日時は 2040 年 2 月 6 日 6 時 28 分 15 秒（グリニッジ標準時）である。

## 根拠と前提
形式の仕様から決まる上限で、確定している。文書は、前の形式 HFS が地方時で記録していたのに対し、HFS Plus はグリニッジ標準時で記録する点が違うと説明している。技術文書の日付は 2004 年 3 月である。Mac の標準の形式はその後に移り変わったが、HFS Plus で書かれた外付けの記録媒体や古いバックアップは今も残っていると考えられる。

## 技術・事業への含意
2040 年は 2038 年問題のすぐ後に来る上限で、古い形式の外付けディスク、録画・制作の現場の記録媒体、長期保存のバックアップに影響すると考えられる。HFS Plus の媒体を読み書きする機器やソフトウェアの点検と、別の形式への移行の需要が 2030 年代に増えると考えられる。記録の保存を事業にする分野では、形式ごとの時刻の上限を一覧にして管理する需要が生まれると考えられる。
