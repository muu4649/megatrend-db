# 見通しとの突き合わせ: 全固体電池

可燃性の電解液を固体の電解質に置き換えた蓄電池。電気自動車と電力網の蓄電に使う。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| エネルギーを貯める（`energy-store`） | 1.0 | 0.85 | 明示、分野:蓄電・電池・水素、語:蓄電・電池 |
| エネルギーを生み出す（`energy-generate`） | 0.7 | 0.65 | 語:再生可能エネルギー |
| エネルギーを運ぶ（`energy-transmit`） | 0.25 | 0.88 | 分野:蓄電・電池・水素 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `energy-transition` | エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る | 59 |
| `mobility-transformation` | 人と物の移動が電動化・自動化し、交通の基盤が作り替えられる | 31 |
| `critical-mineral-demand` | 電化と脱炭素により、リチウム・銅・ニッケル・レアアースなど重要鉱物の需要が大きく増える | 15 |

合う見通しは 117 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 行き先（メインのメガトレンド）

合う見通しの最初の流れの見出しが、どのメインの部品（構成）か関連かを数えた。部品がそろう年代は、部品のサブシナリオがすべて見込みの票で合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば「—」。「目標も数えると」は、目標とシナリオも票に数えたときの年代。

| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | 目標も数えると | ボトルネック | 見方が割れる部品 |
|---|---|---|---|---|---|---|
| `carbon-neutrality` | 温室効果ガスの排出が実質ゼロに近づく | 8・61・43 | — | — | `energy-transition`（発行元の間で見方が割れ、合意に達しない）、`mobility-transformation`（発行元の間で見方が割れ、合意に達しない）、`heavy-industry-decarbonization`（発行元の間で見方が割れ、合意に達しない）、`shipping-fuel-transition`（発行元の間で見方が割れ、合意に達しない）、`carbon-dioxide-removal`（見込みを述べる発行元が足りない（目標はある））、`ccus-scale-up`（見込みを述べる発行元が足りない（目標はある）） | `energy-transition`、`mobility-transformation`、`heavy-industry-decarbonization`、`shipping-fuel-transition` |
| `circular-resource-economy` | 資源の制約が強まり、資源を循環させて使う経済へ移る | 0・14・1 | — | — | `circular-economy`（発行元の間で見方が割れ、合意に達しない）、`critical-mineral-demand`（通しでは合意だが、10 年ごとでは合意に届かない） | `circular-economy` |
| `frontier-science-tech` | 量子・生命工学・新しい材料・核融合などの新しい科学技術が、産業の基盤を作り替える | 0・2・0 | — | 2040年代 | `biotech-genomics`（見込みを述べる発行元が足りない（目標はある））、`materials-revolution`（通しでは合意だが、10 年ごとでは合意に届かない）、`fusion`（見込みを述べる発行元が足りない（目標はある）） | — |
| `digital-infrastructure` | 計算と通信の需要が増え続け、その基盤が電力・資源・物理の限界に合わせて作り替えられる | 0・0・4 | — | — | `data-traffic-growth`（通しでは合意だが、10 年ごとでは合意に届かない）、`connectivity`（通しでは合意だが、10 年ごとでは合意に届かない）、`computing-limits`（見込みを述べる発行元が足りない（目標はある）） | — |
| `beyond-earth` | 人の活動と経済が地球の外へ広がる | 0・0・2 | — | 2040年代 | `space-exploration-spread`（見込みを述べる発行元が足りない（目標はある））、`space-settlement`（見込みを述べる発行元が足りない（目標はある）） | — |
| `geoeconomic-shift` | 世界経済と力の重心がアジアと新興国へ移り、多極化した世界になる | 0・0・2 | — | 2040年代 | `multipolarity`（発行元の間で見方が割れ、合意に達しない）、`china-trajectory`（見込みを述べる発行元が足りない（目標はある）） | `multipolarity`、`china-trajectory` |
| `long-term-stewardship` | 数百年〜千年先まで、廃棄物・記録・暦を管理し続ける営みが社会の仕事になる | 0・0・2 | — | 3000年より先（参考） | `nuclear-waste`（見込みを述べる発行元が足りない（目標はある））、`long-term-archiving`（見込みを述べる発行元が足りない（目標はある）） | — |
| `planetary-and-existential-risks` | 地球と宇宙に由来する大きな危険と、人類の存続を脅かす危険への備えが欠かせなくなる | 0・0・1 | — | — | `existential-risk`（同じ発行元の中で向きが分かれ、合意に達しない）、`geologic-hazards`（通しでは合意だが、10 年ごとでは合意に届かない） | `existential-risk`、`space-hazards` |
| `values-and-governance` | 価値観が多様になり、民主主義と国際協調のあり方が問い直される | 0・0・1 | — | — | `values-shift`（見込みを述べる発行元が足りない（目標はある））、`democracy-governance`（通しでは合意だが、10 年ごとでは合意に届かない）、`global-governance`（発行元が足りず、合意に達しない） | `global-governance` |

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。目標の見通しも得点に入るので、見方ごとの件数（見込み・幅・目標）を添えます。

| 年代 | 件数 | 見込み・幅・目標 | 得点の合計 | 合意 | 分岐 | 孤立 | 見込みなし | 主な出典の地域 |
|---|---|---|---|---|---|---|---|---|
| 2040年代 | 36 | 13・1・22 | 19.16 | 0 | 1 | 30 | 5 | その他7、欧州7、国際7、中国6、米国5、日本4 |
| 2050年代 | 54 | 14・3・37 | 29.49 | 1 | 37 | 15 | 1 | 欧州16、中国13、その他12、米国5、日本4、国際4 |
| 2060年代 | 20 | 7・0・13 | 12.21 | 0 | 8 | 8 | 4 | 中国14、国際4、欧州1、その他1 |
| 2070年代 | 4 | 0・0・4 | 2.22 | 0 | 0 | 0 | 4 | その他3、国際1 |
| 2080〜2100年 | 1 | 0・0・1 | 0.45 | 0 | 0 | 1 | 0 | 国際1 |
| 22世紀（2101〜2200年） | 1 | 1・0・0 | 0.16 | 0 | 0 | 1 | 0 | 米国1 |
| 24世紀（2301〜2400年） | 1 | 1・0・0 | 0.3 | 0 | 0 | 1 | 0 | 米国1 |

合う見通しが無い年代（沈黙）: 23世紀（2201〜2300年）、25世紀（2401〜2500年）、26世紀（2501〜2600年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）、30世紀（2901〜3000年）、3000年より先（参考）

## 2040年代: 上位の見通し

- [孤立／通し分岐] 2040年には世界の乗用車・バン・トラックの新車の3分の2超が電動車になる（2040年・モデル予測・見込み・ブルームバーグNEF（BNEF）・米国） 得点 0.977 — 機能 energy-store, energy-transmit／流れ mobility-transformation — `bnef-evo2026-2040-two-thirds-vehicle-sales-electric`
- [孤立／通し分岐] 韓国政府の長期科学技術戦略は、再生可能エネルギーの比率を2045年までに30%へ引き上げ、長期に宇宙太陽光発電とすべての輸送の水素化を目指す（2045年・計画・目標・目標・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.893 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `innovatekorea2045-2045-renewables-30pct-space-solar`
- [孤立／通し分岐] 日本政府は第7次エネルギー基本計画で、2040年度に再生可能エネルギーを電源構成の4〜5割程度とし、最大の電源にする見通しを示す（2040年・計画・目標・目標・資源エネルギー庁（経済産業省）・日本） 得点 0.889 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `enecho-plan7-2040-renewables-share`
- [孤立／通し分岐] 世界の道路を走る電動の乗用車は2047年にエンジン車を上回るが、2050年にも排ガスを出す乗用車が6億4,500万台残る（2047年・モデル予測・見込み・ブルームバーグNEF（BNEF）・米国） 得点 0.882 — 機能 energy-store／流れ mobility-transformation — `bnef-evo2026-2047-ev-fleet-overtakes-combustion`
- [孤立／通し合意] 韓国は水素の供給を2018年の13万トンから2040年に年526万トン以上へ増やし、価格を1kg当たり3,000ウォン以下に下げることを目標とする（2040年・計画・目標・目標・産業通商資源部（MOTIE）・その他） 得点 0.756 — 機能 energy-store, energy-transmit, energy-generate／流れ energy-transition — `motie-h2roadmap2019-2040-hydrogen-supply-5-26mt`
- [孤立／通し分岐] 台湾は2040年までに乗用車とスクーター（機車）の新車販売をすべて電動車にする計画を示す（2040年・計画・目標・目標・台湾 行政院 国家発展委員会（NDC）・その他） 得点 0.712 — 機能 energy-store, energy-transmit／流れ mobility-transformation — `tw-netzero2050-2040-car-scooter-sales-100pct-electric`
- [孤立／通し分岐] カリフォルニア州は、州内の中・大型車の運行を、可能な範囲で2045年までにすべて排出ゼロにすることを目指す（2045年・計画・目標・目標・カリフォルニア州知事室（Office of the Governor of California）・米国） 得点 0.698 — 機能 energy-store, energy-transmit／流れ mobility-transformation — `ca-eo-n79-20-2045-trucks-zero-emission-operations`
- [孤立／通し分岐] シンガポールは2040年までにすべての車両をクリーンエネルギー車にする構想を掲げ、水素燃料電池は高出力・長距離の車両に限って役割を持つと見る（2040年・計画・目標・目標・シンガポール貿易産業省（MTI）・その他） 得点 0.67 — 機能 energy-store／流れ mobility-transformation — `sg-nhs2022-2040-cleaner-energy-vehicles-100pct`

## 2050年代: 上位の見通し

- [分岐] シンガポールの太陽光の技術的な導入の上限は約8.6GWpで、2050年に予想される電力需要の約10%にとどまる（2050年・モデル予測・見込み・シンガポール貿易産業省（MTI）・その他） 得点 1.212 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `sg-nhs2022-2050-solar-potential-10pct-of-demand`
- [分岐] 米国の発電に占める太陽光・風力・天然ガスの合計は、2050年に約8割へ上がり、石炭はほぼ使われなくなる（2050年・モデル予測・見込み・米国エネルギー情報局（EIA）・米国） 得点 1.199 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `eia-aeo2026-2050-us-solar-wind-gas-generation-share`
- [合意] 世界の電力の需要は2050年までに80%増え、増える分の半分を運輸・AIとデータセンター・グリーン燃料の製造が占める（2050年・モデル予測・見込み・DNV・欧州） 得点 1.1 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `dnv-eto2026-2050-electricity-demand-up-80pct`
- [分岐] 米国の小型車の保有台数に占める電気自動車の割合は、2050年に排出基準が残れば40〜46%、なくなれば約18%にとどまる（2050年・モデル予測・見込み・米国エネルギー情報局（EIA）・米国） 得点 1.015 — 機能 energy-store, energy-transmit／流れ mobility-transformation, energy-transition — `eia-aeo2026-2050-us-ev-share-light-duty-stock`
- [分岐] レファレンスシナリオでは、世界の液化天然ガス（LNG）の需要は2050年まで増え続けて7億トンを超え、既存と建設中の供給だけでは足りなくなる（2050年・モデル予測・見込み・日本エネルギー経済研究所（IEEJ）・日本） 得点 0.882 — 機能 energy-store／流れ energy-transition — `ieej-outlook2026-2050-lng-demand-growth`
- [分岐] 台湾は2050年の電力を排出ゼロにし、発電の60〜70%を再生可能エネルギー、9〜12%を水素、20〜27%を二酸化炭素回収付きのガス火力でまかなう計画を示す（2050年・計画・目標・目標・台湾 行政院 国家発展委員会（NDC）・その他） 得点 0.805 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `tw-netzero2050-2050-power-renewables-60-70pct`
- [分岐] EU の加盟国は 2050 年までに洋上風力を合計 355〜366 GW に増やすことを目標にしている（2050年・計画・目標・目標・欧州委員会 エネルギー総局（DG ENER）・欧州） 得点 0.797 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `ec-offshorere-2050-offshore-wind-capacity`
- [孤立／通し合意] EU は 2050 年に再生可能エネルギー由来の水素でエネルギー需要の約 1 割を賄うことを目指す（2050年・計画・目標・目標・欧州委員会 エネルギー総局（DG ENER）・欧州） 得点 0.774 — 機能 energy-store, energy-transmit, energy-generate／流れ energy-transition — `ec-hydrogen-2050-renewable-hydrogen-10pct`

## 2060年代: 上位の見通し

- [分岐] 2060年には太陽光が世界の電力の46%、風力が31%を供給し、石炭の需要は82%減って30EJになる（2060年・モデル予測・見込み・DNV・欧州） 得点 1.218 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `dnv-eto2026-2060-solar-wind-electricity`
- [孤立／通し合意] 中国の電力需要は2060年に2025年の2倍の20兆kWh超となり、最終エネルギーの電化率は62%に達する（2060年・モデル予測・見込み・中国石油経済技術研究院（CNPC ETRI）・中国） 得点 0.941 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `cnpc-etri2025-2060-china-electricity-20-trillion-kwh`
- [孤立／通し合意] 中国の電力需要は2060年に21.8兆kWhに達し、西部・北部の再生可能エネルギーを遠くへ送る構図が続く（2060年・モデル予測・見込み・国網能源研究院（SGERI）・中国） 得点 0.935 — 機能 energy-transmit, energy-generate, energy-store／流れ energy-transition — `sgeri2025-2060-china-electricity-21p8-trillion-kwh`
- [孤立／通し合意] 2060年に中国の西部・北部の再生可能エネルギーの電気のうち4兆kWh超が水電解で水素に変えられる（2060年・モデル予測・見込み・国網能源研究院（SGERI）・中国） 得点 0.908 — 機能 energy-store, energy-transmit, energy-generate／流れ energy-transition — `sgeri2025-2060-electrolysis-hydrogen-4-trillion-kwh`
- [分岐] 中国は2060年までにエネルギー消費に占める非化石エネルギーの比率を80%以上にすることを目指す（2060年・計画・目標・目標・中国共産党中央委員会・国務院（中共中央・国务院）・中国） 得点 0.898 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `cn-dualcarbon-2060-non-fossil-80pct`
- [孤立] 中国のエネルギー消費は2035〜2040年に頭打ちになり、2060年には標準炭53億トンまで減る（国網能源研究院の2023年の見通し）（2060年・モデル予測・見込み・国網能源研究院（SGERI）・中国） 得点 0.827 — 機能 energy-store, energy-generate／流れ energy-transition — `sgeri2023-2060-china-primary-energy-5p3-billion-tce`
- [分岐] 中国の風力・太陽光の設備は2060年に約10,000GWとなり、発電量の最大94%を担う（2060年・シナリオ・目標・国家発展改革委員会 エネルギー研究所（NDRC ERI）・中国） 得点 0.72 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `eri-ceto2024-2060-wind-solar-10000gw`
- [分岐] 2℃シナリオでは、世界の発電部門の二酸化炭素の排出は2060年に実質ゼロになり、発電量の74%を再生可能エネルギー、15%を原子力が担う（2060年・シナリオ・目標・国際エネルギー機関（IEA）・国際） 得点 0.682 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `iea-etp2017-2060-2ds-power-net-zero-74pct-renewables`

## 2070年代: 上位の見通し

- [見込みなし／通し分岐] インドが2070年に実質ゼロに達する経路では、太陽光の発電設備は5,630GW、風力は1,792GWまで増える（2070年・シナリオ・目標・エネルギー・環境・水評議会（CEEW）・その他） 得点 0.689 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `ceew2022-2070-india-solar-wind-capacity`
- [見込みなし／通し分岐] インドが2070年に実質ゼロに達する経路では、2070年に乗用車の販売の84%、貨物トラックの79%が電気自動車になる（2070年・シナリオ・目標・エネルギー・環境・水評議会（CEEW）・その他） 得点 0.533 — 機能 energy-store／流れ mobility-transformation, energy-transition — `ceew2022-2070-india-electric-vehicle-share`
- [見込みなし／通し合意] 2070年に実質ゼロに達するシナリオでは、水を電気分解して水素をつくる装置が2070年に3,300GWまで増え、今の中国の発電量の2倍の電気を使う（2070年・シナリオ・目標・国際エネルギー機関（IEA）・国際） 得点 0.532 — 機能 energy-store, energy-generate, energy-transmit — `iea-etp2020-2070-electrolysers-3300gw`
- [見込みなし／通し合意] インドが2070年に実質ゼロに達する経路では、産業のエネルギー使用に占める水素の割合が2070年に19%になる（2070年・シナリオ・目標・エネルギー・環境・水評議会（CEEW）・その他） 得点 0.463 — 機能 energy-generate, energy-store — `ceew2022-2070-india-industry-hydrogen-share`

## 2080〜2100年: 上位の見通し

- [孤立／通し分岐] ネットゼロ排出シナリオでは2050年に排出が実質ゼロとなり、数十年1.5℃を超えたあと2100年までに1.5℃未満へ戻る（2100年・シナリオ・目標・国際エネルギー機関（IEA）・国際） 得点 0.452 — 機能 energy-generate, energy-store — `iea-weo2025-2100-nze-warming-back-below-1-5c`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 人類は今後100〜200年（22世紀ごろ）でカルダシェフ尺度のタイプ I 文明に達しうる（2160年・推測・見込み・加来道雄（ニューヨーク市立大学）・米国） 得点 0.158 — 機能 energy-generate, energy-transmit／流れ energy-transition — `kaku2010-2160-kardashev-type1`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 人類がカルダシェフ尺度のタイプ I 文明に達するのは2371年ごろ（幅は2333〜2404年）（2371年・推測・見込み・Jonathan H. Jiang ほか（米航空宇宙局（NASA）ジェット推進研究所（JPL）・北京師範大学ほか）、学術誌 Galaxies・米国） 得点 0.304 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `jiang2022-2371-kardashev-type1`

## 分岐している論点（不確実性。ここが監視する指標の候補）

支持と反対は見込みの票を出した発行元。箱は根拠の量と一致の度合いで、多い側の向きと一緒に読む。

- **energy-transition**（21世紀後半（2040〜2100年））［箱 未決・多い側 支持 0.61］: 主流「エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る」 — 支持 CNPC ETRI, DCDC, DNV, MTI, NISTEP ／ 反対 ExxonMobil, IEA, IEEJ ／ 混在 EIA
- **mobility-transformation**（21世紀後半（2040〜2100年））［箱 確立・多い側 支持 0.8］: 主流「人と物の移動が電動化・自動化し、交通の基盤が作り替えられる」 — 支持 BNEF, EIA, NISTEP, VTPI ／ 反対 EUROCONTROL
- **nuclear-fission**（21世紀後半（2040〜2100年））［箱 確立・多い側 支持 0.83］: 主流「原子力（核分裂）による発電が増える」 — 支持 CGN, CNEA, DNV, IAEA, NISTEP ／ 反対 EIA
- **shipping-fuel-transition**（21世紀後半（2040〜2100年））［箱 未決・多い側 反対 0.67］: 主流「船の燃料は重油から、アンモニア・メタノール・水素・合成メタン・バイオ燃料・電気など、一生を通じて排出の少ないエネルギーへ今世紀半ばまでに移る」 — 支持 DNV ／ 反対 3E, EIA
- **carbon-neutrality**（21世紀後半（2040〜2100年））［箱 確立・多い側 反対 0.85］: 主流「温室効果ガスの排出が実質ゼロに近づく」 — 支持 NISTEP ／ 反対 EC, EIA, ESPAS, ICCSD, IEA, IMO, MLIT, NGFS ／ 混在 DNV
- **heavy-industry-decarbonization**（21世紀後半（2040〜2100年））［箱 未決・多い側 反対 0.75］: 主流「鉄鋼・セメント・化学の製造工程が、水素還元・電炉・CCUS（二酸化炭素の回収・利用・貯留）などの低排出の技術へ置き換わる」 — 支持 TYUT ／ 反対 EIA, IEA, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ
- **conflict-war**（21世紀後半（2040〜2100年））［箱 決め手なし・多い側 拮抗 0.5］: 主流「大国を含む武力紛争の危険が高まる」 — 支持 George Friedman ／ 反対 PRIO
- **urban-air-mobility**（21世紀後半（2040〜2100年））［箱 未決・多い側 反対 0.67］: 主流「電動の垂直離着陸機（空飛ぶクルマ）が都市の旅客の移動の一角を担う」 — 支持 Roland Berger ／ 反対 Rodney Brooks, Valour Consultancy

## 目標と見込みのずれ（目標はあるのに、見込みが合意に達していない）

目標を掲げる発行元の数が多い順。差を埋める打ち手（政策の上積み・技術の前倒し）の需要がある場所で、ずれが続けば目標が見直される側に立つ。

見込みの「混在」は、同じ発行元の見込みに支持と反対の両方があるもの。

| 流れ | 時代 | 判定（見込み） | 目標を掲げる発行元 | 見込みの支持 | 見込みの反対 | 混在 |
|---|---|---|---|---|---|---|
| `carbon-neutrality` | 21世紀後半（2040〜2100年） | 分岐 | 21（Bundesregierung, DfT, EU, FGN, IATA, ICAO…） | NISTEP | EC, EIA, ESPAS, ICCSD, IEA, IMO, MLIT, NGFS | DNV |
| `mobility-transformation` | 21世紀後半（2040〜2100年） | 分岐 | 13（CAE, CALSTART, CEEW, China SAE, EC, IEA…） | BNEF, EIA, NISTEP, VTPI | EUROCONTROL | — |
| `energy-transition` | 21世紀後半（2040〜2100年） | 分岐 | 11（CEEW, EC, ICCSD, IEA, IRENA, METI…） | CNPC ETRI, DCDC, DNV, MTI, NISTEP | ExxonMobil, IEA, IEEJ | EIA |
| `shipping-fuel-transition` | 21世紀後半（2040〜2100年） | 分岐 | 9（3E, CCC, EC, IRENA, MLIT, MPA…） | DNV | 3E, EIA | — |
| `fusion` | 21世紀後半（2040〜2100年） | 孤立 | 8（CAO, DESNZ, DOE, EC, MITEI, NASEM…） | ICL, NISTEP | — | — |
| `heavy-industry-decarbonization` | 21世紀後半（2040〜2100年） | 分岐 | 8（CAE, CCC, DOS・EOP, ESABCC, IEA, MOTIE…） | TYUT | EIA, IEA, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ | — |
| `nuclear-fission` | 21世紀後半（2040〜2100年） | 分岐 | 6（CEEW, METI, RTE, White House, インド原子力庁（DAE）（上院（Rajya Sabha）での政府の答弁）, インド政府 報道情報局（PIB）調査部（原子力庁（DAE）の発表）） | CGN, CNEA, DNV, IAEA, NISTEP | EIA | — |
| `storage-batteries` | 21世紀後半（2040〜2100年） | 見込みなし | 3（CAE, EASE, NDRC） | — | — | — |
| `energy-self-sufficiency` | 21世紀後半（2040〜2100年） | 見込みなし | 1（NDRC） | — | — | — |
| `ocean-economy` | 21世紀後半（2040〜2100年） | 孤立 | 1（CAE） | UCSB | — | — |

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 5 | 3 | 2 |
| 中国 | 30 | 1 | 2 |
| 欧州 | 19 | 3 | 2 |
| 日本 | 7 | 1 | 0 |
| 国際 | 16 | 1 | 0 |
| その他 | 21 | 0 | 2 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| エネルギーを貯める | 定着 | 分岐×定着 52、合意×定着 24、孤立×定着 3、見込みなし×定着 4 | 先行投資（見方は割れているが、技術は既に一方へ賭けている） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 判定は見込みの見通し（中位・基準・現行政策・専門家の見立てなど）を 1 発行元 1 票で数える。目標（計画・目標への道筋）は票にせず、前提を振った幅のシナリオ（高位・低位・別の未来像）は、同じ発行元の 2 つ以上のシナリオで向きがそろうときだけ 1 票にする。見通しがあっても票が無い升目は「見込みなし」。
- 「分岐†」は、反対がどれも支持と同じ発行元から出ているもの（対象の地域・範囲の違いなど）で、発行元どうしは割れていない。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
