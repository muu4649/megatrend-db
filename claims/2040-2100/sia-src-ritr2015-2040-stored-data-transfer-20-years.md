---
id: sia-src-ritr2015-2040-stored-data-transfer-20-years
title: 2040年には世界に蓄えたデータを通信で送りきるのに少なくとも20年かかり、記憶の量と通信の能力の差が広がる
title_en: By 2040 it would take at least 20 years to transmit all the world's stored data, as storage outgrows communication capacity
kind: 状態
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2100
scope: 世界
domain: [技術]
direction: 増加
quantity:
  value: 20
  unit: 年（世界に蓄えたデータをすべて送るのに要る年数、下限）
  low: 20
  high: null
  baseline: 2014年には1年未満で送れた。2040年の世界の通信の能力は年約10^23ビット（図では年2×10^23ビット）
conditions: 記憶の量は保守的な推計（2040年に約3×10^24ビット）、通信の能力は Hilbert・López（2011）の推計の伸びの延長とした場合
scenario: null
trend_keys: [compute-demand-growth, connectivity]
stance: 支持
trend_keys_proposed: []
needs: [データを生まれた場所で処理して送る量を減らす仕組み, 通信の容量の大幅な拡大, 送らずに保管・選別するデータの管理]
functions: [communicate, data-store, compute]
tech_domains: [通信・ネットワーク, 記録・保存]
source:
  title: "Rebooting the IT Revolution: A Call to Action"
  publisher: 米国半導体工業会（SIA）・半導体研究協会（SRC）
  publisher_type: シンクタンク
  region: 米国
  country: null
  year: 2015
  series: null
  url: https://www.semiconductors.org/wp-content/uploads/2018/06/RITR-WEB-version-FINAL.pdf
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# 2040年には世界に蓄えたデータを通信で送りきるのに少なくとも20年かかり、記憶の量と通信の能力の差が広がる

## 見通し
米国半導体工業会（SIA）と半導体研究協会（SRC）の報告（2015 年）の付録は、世界の放送と通信で情報を送る能力が 2040 年に年約 10^23 ビットに増えるものの、記憶の量の伸びに追いつかないと見る。2014 年には世界に蓄えたデータを 1 年未満で送れたが、2040 年には記憶の量を保守的に見積もっても、すべて送るのに少なくとも 20 年かかるとする。

## 根拠と前提
記憶と通信の能力は、どちらも Hilbert・López（2011, Science）による世界の機器ごとの推計を延ばしたもので、記憶の伸びが通信の伸びより速いために差が開く。報告の本文も、データの伸びが通信の帯域の伸びをおよそ 2 倍上回っていると述べる。記憶の量を上限の推計（2040 年に 7×10^28 ビット）にすれば差はさらに大きい。通信の能力が光通信や衛星の網で予想以上に伸びれば、年数は縮むと考えられる。

## 技術・事業への含意
この見通しが本当なら、データをすべて中央に送るのではなく、生まれた場所（センサー・端末・基地局）で処理して要点だけを送る仕組みの需要が増えると考えられる。送られないまま保管されるデータが増えるため、保管の場所での検索・選別・削除の技術と、通信の容量そのものを広げる技術の需要も増えると考えられる。いずれも出典にない推論である。
