---
id: microsoft-sqlserver-2079-smalldatetime-limit
title: SQL Serverの日時の型smalldatetimeは2079年6月6日より後の日付を表せない
title_en: SQL Server's smalldatetime type cannot represent dates after 6 June 2079
kind: 閾値
certainty: 確定
target_year: 2079
year_range: null
bucket: 2070-2079
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 2079
  unit: 年（表せる最後の日は6月6日）
  low: null
  high: null
  baseline: 表せる範囲は1900年1月1日〜2079年6月6日
conditions: smalldatetime型（4バイト固定、精度1分）を使う場合。date・datetime2などの型では範囲が広い
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [業務システムのデータベースの日時の型の移行, 長期の契約・保守期限のデータの点検]
functions: [time-position, data-store]
tech_domains: [計算・AI・ソフトウェア, 金融・サービス・ビジネス方法]
source:
  title: smalldatetime (Transact-SQL)
  publisher: マイクロソフト（Microsoft）
  publisher_type: 企業
  region: 米国
  country: null
  year: 2026
  series: Microsoft Learn - SQL Server documentation
  url: https://learn.microsoft.com/en-us/sql/t-sql/data-types/smalldatetime-transact-sql
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# SQL Serverの日時の型smalldatetimeは2079年6月6日より後の日付を表せない

## 見通し
マイクロソフトのデータベース SQL Server の公式文書によると、日時の型 smalldatetime が表せる範囲は 1900 年 1 月 1 日から 2079 年 6 月 6 日までである。この型を使った列には、2079 年 6 月 7 日以後の日付を入れられない。

## 根拠と前提
smalldatetime は 4 バイト固定の型で、精度は 1 分、秒は常に 0 になる。範囲は型の仕様で決まっており確定している。文書はこの型が米国国家規格協会（ANSI）の SQL の標準や、国際標準化機構（ISO）の日時の表記の規格（ISO 8601）に沿っていないことを示し、新しい作業では date・time・datetime2・datetimeoffset の型を使うよう勧めている。対象は SQL Server のほか、Azure SQL Database、Azure Synapse Analytics などのクラウドの製品にも及ぶ（2026 年 10 月更新）。

## 技術・事業への含意
上限は 2079 年だが、30 年の住宅ローンや長期の保守契約、設備の更新計画など、2050 年代にはすでに上限を越える日付を入れる場面が出てくると考えられる。古い業務システムの型の点検と移行、日付の範囲の検査の需要が、2038 年問題と同じように上限より前から増えると考えられる。古いデータベースを持つ金融・公共の分野で影響が大きいと考えられる。
