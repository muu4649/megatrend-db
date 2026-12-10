---
id: nasa-eclipse-3000-delta-t-uncertainty
title: 3000年には地球の自転のずれ（ΔT）の見積もりの誤差が約31分に広がり、日食の帯の位置は経度で約8度ずれうる
title_en: By the year 3000 the standard error of Delta T grows to about 1,885 seconds, shifting predicted eclipse paths by about 7.9 degrees of longitude
kind: 状態
certainty: モデル予測
target_year: 3000
year_range: null
bucket: 2901-3000
scope: 世界
domain: [宇宙・地球, 技術]
direction: 増加
quantity:
  value: 1885
  unit: 秒（3000年のΔTの標準誤差の推定）
  low: null
  high: null
  baseline: 2500年は612秒（経度で2.6度）
conditions: 2005年を起点にした誤差の模型（Huber 2000）による推定。2150年より後のΔTは −20＋32u²（u＝(年−1820)/100）の放物線で外挿する
scenario: null
trend_keys: [calendar-time, astronomical-events]
stance: 支持
trend_keys_proposed: []
needs: [地球の自転の継続的な観測, 原子時と天文の時刻の差を扱う長期の仕組み]
functions: [time-position, sense-measure]
tech_domains: [センサ・計測]
source:
  title: Uncertainty in Delta T（Five Millennium Canon of Solar Eclipses より）
  publisher: 航空宇宙局 ゴダード宇宙飛行センター（NASA GSFC）、Fred Espenak・Jean Meeus
  publisher_type: 政府
  region: 米国
  country: null
  year: 2007
  series: NASA Eclipse Web Site
  url: https://eclipse.gsfc.nasa.gov/SEhelp/uncertainty2004.html
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# 3000年には地球の自転のずれ（ΔT）の見積もりの誤差が約31分に広がり、日食の帯の位置は経度で約8度ずれうる

## 見通し
航空宇宙局（NASA）の日食の予報の解説は、原子時にもとづく時刻と地球の自転にもとづく時刻の差（ΔT）の見積もりの標準誤差が、2500 年に約 612 秒（日食の帯の位置で経度 2.6 度）、3000 年に約 1,885 秒（約 31 分、経度 7.9 度）に広がると推定している。さらに 4000 年には約 6,068 秒、5000 年には約 12,341 秒に達する。

## 根拠と前提
将来の誤差は、2005 年を起点にした誤差の模型（Huber 2000）による外挿である。同じ解説の別のページは、2150 年より後の ΔT を −20＋32u²（u は 1820 年からの世紀数）の放物線で表し、2050 年の値を約 93 秒と見積もっている。このため、日食や金星の太陽面通過の「日付」は決まっても、「世界時で何時に、どこで見えるか」は遠い将来ほど不確かになると考えられる。

## 技術・事業への含意
地球の自転は前もって計算しきれないため、原子時と天文の時刻の差を観測し続け、配信する仕組みの需要は千年規模で続くと考えられる。衛星の運用、航法、天文観測など地球の向きを必要とする分野では、時刻の基準を決め直す議論（うるう秒の扱いなど）がくり返し起きると考えられる。
