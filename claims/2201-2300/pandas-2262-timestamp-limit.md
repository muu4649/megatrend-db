---
id: pandas-2262-timestamp-limit
title: ナノ秒単位の64ビット時刻は2262年4月11日に上限に達し、pandasの既定の精度ではそれより後の日時を表せない
title_en: Nanosecond-resolution 64-bit timestamps reach their maximum on 11 April 2262, the upper bound of pandas' default Timestamp
kind: 閾値
certainty: 確定
target_year: 2262
year_range: null
bucket: 2201-2300
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 584
  unit: 年（ナノ秒精度で表せる期間の幅、約）
  low: null
  high: null
  baseline: 表せる範囲は1677年9月21日〜2262年4月11日23時47分16.854775807秒
conditions: 1970年を起点に64ビット整数でナノ秒を数える表現の場合。秒・ミリ秒・マイクロ秒の単位を選べば範囲は広がる
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [長期の日時を扱うデータ形式への移行, 超長期のシミュレーション・計画データの日時の扱い]
functions: [time-position, data-store]
tech_domains: [計算・AI・ソフトウェア]
source:
  title: "pandas documentation: Time series / date functionality - Timestamp limitations"
  publisher: pandas 開発チーム（pandas development team）
  publisher_type: 財団・市民団体
  region: 国際
  country: null
  year: 2026
  series: pandas documentation（3.1.2）
  url: https://pandas.pydata.org/docs/user_guide/timeseries.html
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# ナノ秒単位の64ビット時刻は2262年4月11日に上限に達し、pandasの既定の精度ではそれより後の日時を表せない

## 見通し
データ分析のライブラリ pandas の公式文書（3.1.2 版）は、時刻の型 Timestamp が 64 ビットの整数で時刻を表すため、既定のナノ秒の精度では表せる範囲が約 584 年に限られ、最大値は 2262 年 4 月 11 日 23 時 47 分 16.854775807 秒、最小値は 1677 年 9 月 21 日であると説明している。

## 根拠と前提
1970 年 1 月 1 日からのナノ秒を符号付き 64 ビット整数で数える表現の仕様から決まる上限で、確定している。文書によると、秒など粗い単位を選べば範囲は前後約 2.9×10¹¹ 年まで広がり、3.0 版からは文字列の解析が常にナノ秒になるわけではなくなり、範囲の外の日付（例として 3000 年）は粗い単位で読み込まれる。つまりライブラリ側は上限を避ける改修をすでに進めているが、ナノ秒の精度で保存されたデータや、同じ表現を使う他のソフトウェアには上限が残る。

## 技術・事業への含意
2262 年は遠いが、満期の長い契約、インフラの寿命の計算、気候や放射性廃棄物の数百年のシミュレーションなど、すでに 23 世紀の日付を扱う場面はある。日時の単位を明示したデータ形式への移行や、範囲の外の値の検査の需要が増えると考えられる。2038 年問題と同じく、上限より前に計算の上で先の日付を扱う時点で不具合が表に出ると考えられる。
