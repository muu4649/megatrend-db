---
id: hgss-2800-revised-julian-gregorian-divergence
title: 東方正教会の一部が使う修正ユリウス暦とグレゴリオ暦は、2800年に初めて日付がずれる
title_en: The Revised Julian (Milanković) calendar first diverges from the Gregorian calendar in 2800
kind: 事象
certainty: 確定
target_year: 2800
year_range: null
bucket: 2701-2800
scope: 世界
domain: [技術, 価値観]
direction: 分岐
quantity:
  value: 1
  unit: 日（2800年に生じる両暦の日付の差）
  low: null
  high: null
  baseline: 2800年より前は両暦の閏年の規則が同じ結果になる
conditions: 無条件（暦の規則による）。2800年はグレゴリオ暦では閏年、修正ユリウス暦では平年
scenario: null
trend_keys: [calendar-time]
stance: 支持
trend_keys_proposed: []
needs: [複数の暦を扱う日付の計算の正確さ, 宗教行事の日付の長期の調整]
functions: [time-position]
tech_domains: [計算・AI・ソフトウェア]
source:
  title: The curious case of the Milankovitch calendar（History of Geo- and Space Sciences, 10, 235-243）
  publisher: Nenad Gajić（History of Geo- and Space Sciences, Copernicus Publications）
  publisher_type: 学術
  region: 欧州
  country: null
  year: 2019
  series: null
  url: https://hgss.copernicus.org/articles/10/235/2019/
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# 東方正教会の一部が使う修正ユリウス暦とグレゴリオ暦は、2800年に初めて日付がずれる

## 見通し
学術誌 History of Geo- and Space Sciences に 2019 年に載った論文によると、科学者ミランコビッチが提案した修正ユリウス暦（ミランコビッチ暦）は、2800 年に初めてグレゴリオ暦と食い違う。2800 年はグレゴリオ暦では閏年だが、修正ユリウス暦では平年になるためである。

## 根拠と前提
修正ユリウス暦は、100 で割り切れる年を、900 で割った余りが 200 か 600 の場合だけ閏年とする（900 年に 218 回の閏年）。論文は、グレゴリオ暦が自然の季節から丸 1 日遅れるまでに 3,280 年かかるのに対し、修正ユリウス暦は 28,800 年にわたって季節とそろうとしている。この暦は 1923 年の東方正教会の会議で採択されたが、採用は一部にとどまり、ロシアの教会は今もユリウス暦を使っている。

## 技術・事業への含意
社会への直接の影響は小さいが、正教会の祝日の計算など複数の暦を扱うソフトウェアでは、2800 年以後に日付の換算の規則を分ける必要が出ると考えられる。グレゴリオ暦も数千年で 1 日ずれるため、暦の規則そのものを長い目で見直す議論が、時刻の基準の議論と並んで続くと考えられる。
