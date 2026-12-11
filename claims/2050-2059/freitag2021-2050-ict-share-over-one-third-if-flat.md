---
id: freitag2021-2050-ict-share-over-one-third-if-flat
title: 情報通信技術の排出が2020年の水準で横ばいのまま他の部門が1.5℃の道筋で減らすと、2050年には情報通信が世界の排出の3分の1を超える
title_en: If ICT emissions stay flat at 2020 levels while other sectors follow a 1.5°C pathway, ICT would account for more than a third of global emissions by 2050
kind: 状態
certainty: シナリオ
target_year: 2050
year_range: null
bucket: 2050-2059
scope: 世界
domain: [技術, 環境]
direction: 増加
quantity:
  value: 33
  unit: "%（1.5℃に沿う経路（SSP2-1.9）の世界の CO2 排出に対する情報通信技術の排出の比、下限）"
  low: 33
  high: null
  baseline: 今の情報通信技術の排出は、世界の温室効果ガスの排出の1.8〜2.8%（査読済みの推計）、サプライチェーンの数え漏れを補うと2.1〜3.9%。将来の比は温室効果ガスではなく CO2 の経路と比べたもの
conditions: 情報通信の排出が2020年の水準（数え漏れを補った値）のまま2050年まで変わらず、他の部門は1.5℃に沿う道筋（SSP2 の経路。2010年の世界の CO2 に対して2030年42%減・2040年72%減・2050年91%減）で減らす場合
scenario: 情報通信の排出が横ばいの場合（Freitag ほか 2021 の図 6）
trend_keys: [compute-demand-growth, carbon-neutrality]
stance: 条件付き
trend_keys_proposed: ["ict-emissions-growth: 情報通信技術（ICT）の温室効果ガスの排出は増え続け、世界の排出に占める割合が上がる"]
needs: [情報通信の排出の絶対量の削減, 排出の上限を設ける制度, 効率の改善が需要の増加に食われる反動の抑制]
functions: [energy-efficiency, govern-trust, compute]
tech_domains: [計算・AI・ソフトウェア, 通信・ネットワーク]
source:
  title: "The real climate and transformative impact of ICT: A critique of estimates, trends, and regulations"
  publisher: Charlotte Freitag・Mike Berners-Lee・Kelly Widdicks・Bran Knowles・Gordon S. Blair・Adrian Friday（ランカスター大学、Small World Consulting）、Patterns
  publisher_type: 学術
  region: 欧州
  country: 英国
  year: 2021
  series: null
  url: https://doi.org/10.1016/j.patter.2021.100340
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# 情報通信技術の排出が2020年の水準で横ばいのまま他の部門が1.5℃の道筋で減らすと、2050年には情報通信が世界の排出の3分の1を超える

## 見通し
Patterns（2 巻 9 号, 2021 年）の論文は、情報通信技術（ICT）の排出が 2020 年の水準のまま 2050 年まで変わらず、他の部門が気温上昇を 1.5℃に抑える道筋で減らすと、情報通信の排出が世界の排出に占める割合は 3 分の 1 を超えると示す。1.5℃に沿うには情報通信も CO2 を 2040 年に 72%、2050 年に 91%（2010 年の世界の排出に対する削減）減らす必要があるとする。

## 根拠と前提
著者は、情報通信の今の排出の割合を 2.1〜3.9% と見積もり直したうえで、将来の主な 3 つの推計を比べた。排出は伸び続けるとみる推計（Belkhir・Elmeligi は指数関数の伸びを最も現実的とする）と、すでに横ばいで 2030 年までに 2020 年の半分にも減らせるとみる見方（Malmodin の私信・講演。Malmodin・Lundén の推計自体は 2020 年より先を見積もっていない）の差は、効率の改善と需要の増加のどちらを重く見るかの違いだとする。著者自身は、反動（リバウンド）の効果やブロックチェーン・モノのインターネット（IoT）・AI の伸びから、手を打たなければ排出は増えるとみて、排出の総量に上限を設ける規制が要ると論じる。横ばいは「増えない」場合の上限の見立てであり、増えれば割合はさらに上がり、減らせば下がる。出版社のページは開けず、PubMed Central の本文を API 経由で確かめた。

## 技術・事業への含意
この見通しが本当なら、効率の改善だけでなく排出の絶対量を減らす取り組み（再生可能エネルギーへの切り替え、端末と設備の長寿命化、使う計算とデータの量そのものの抑制）の需要が増えると考えられる。排出の上限や開示を求める制度が強まれば、計算の量あたりの排出を測る仕組みと、それを下げる素子・冷却・運用の技術への需要が高まると考えられる。いずれも出典にない推論である。
