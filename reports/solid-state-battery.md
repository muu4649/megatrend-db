# 見通しとの突き合わせ: 全固体電池

可燃性の電解液を固体の電解質に置き換えた蓄電池。電気自動車と電力網の蓄電に使う。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| エネルギーを貯める（`energy-store`） | 1.0 | 0.79 | 明示、分野:蓄電・電池・水素、語:蓄電・電池 |
| エネルギーを生み出す（`energy-generate`） | 0.7 | 0.6 | 語:再生可能エネルギー |
| エネルギーを運ぶ（`energy-transmit`） | 0.25 | 0.81 | 分野:蓄電・電池・水素 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `energy-transition` | エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る | 50 |
| `mobility-transformation` | 人と物の移動が電動化・自動化し、交通の基盤が作り替えられる | 24 |
| `critical-mineral-demand` | 電化と脱炭素により、リチウム・銅・ニッケル・レアアースなど重要鉱物の需要が大きく増える | 6 |

合う見通しは 88 件。需要が 2 件以上の見通しで示される最初の年代: 21世紀後半（2040〜2100年）。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 21世紀後半（2040〜2100年） | 86 | 46.89 | 13 | 65 | 8 | 中国27、その他20、国際12、欧州11、米国9、日本7 |
| 22世紀（2101〜2200年） | 1 | 0.15 | 0 | 0 | 1 | 米国1 |
| 24世紀（2301〜2400年） | 1 | 0.29 | 0 | 0 | 1 | 米国1 |

合う見通しが無い年代（沈黙）: 23世紀（2201〜2300年）、25世紀（2401〜2500年）、26世紀（2501〜2600年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）、30世紀（2901〜3000年）、3000年より先（参考）

### 21 世紀後半の 10 年ごと

| 10 年 | 得点の合計 |
|---|---|
| 2040年代 | 14.56 |
| 2050年代 | 22.58 |
| 2060年代 | 9.32 |
| 2100年代 | 0.43 |

## 21世紀後半（2040〜2100年）: 上位の見通し

- [分岐] 2060年には太陽光が世界の電力の46%、風力が31%を供給し、石炭の需要は82%減って30EJになる（2060年・モデル予測・DNV・欧州） 得点 1.17 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `dnv-eto2026-2060-solar-wind-electricity`
- [分岐] シンガポールの太陽光の技術的な導入の上限は約8.6GWpで、2050年に予想される電力需要の約10%にとどまる（2050年・モデル予測・シンガポール貿易産業省（MTI）・その他） 得点 1.163 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `sg-nhs2022-2050-solar-potential-10pct-of-demand`
- [分岐] 米国の発電に占める太陽光・風力・天然ガスの合計は、2050年に約8割へ上がり、石炭はほぼ使われなくなる（2050年・モデル予測・米国エネルギー情報局（EIA）・米国） 得点 1.151 — 機能 energy-generate, energy-store, energy-transmit／流れ energy-transition — `eia-aeo2026-2050-us-solar-wind-gas-generation-share`
- [分岐] 米国の小型車の保有台数に占める電気自動車の割合は、2050年に排出基準が残れば40〜46%、なくなれば約18%にとどまる（2050年・モデル予測・米国エネルギー情報局（EIA）・米国） 得点 0.981 — 機能 energy-store, energy-transmit／流れ energy-transition — `eia-aeo2026-2050-us-ev-share-light-duty-stock`
- [分岐] 2040年には世界の乗用車・バン・トラックの新車の3分の2超が電動車になる（2040年・モデル予測・ブルームバーグNEF（BloombergNEF、BNEF）・米国） 得点 0.943 — 機能 energy-store, energy-transmit／流れ mobility-transformation — `bnef-evo2026-2040-two-thirds-vehicle-sales-electric`
- [分岐] 中国のエネルギー消費は2035〜2040年に頭打ちになり、2060年には標準炭53億トンまで減る（国網能源研究院の2023年の見通し）（2060年・モデル予測・国網能源研究院（SGERI）・中国） 得点 0.92 — 機能 energy-store, energy-generate／流れ energy-transition — `sgeri2023-2060-china-primary-energy-5p3-billion-tce`
- [分岐] 中国の電力需要は2060年に2025年の2倍の20兆kWh超となり、最終エネルギーの電化率は62%に達する（2060年・モデル予測・中国石油経済技術研究院（CNPC ETRI）・中国） 得点 0.899 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `cnpc-etri2025-2060-china-electricity-20-trillion-kwh`
- [分岐] 中国の電力需要は2060年に21.8兆kWhに達し、西部・北部の再生可能エネルギーを遠くへ送る構図が続く（2060年・モデル予測・国網能源研究院（SGERI）・中国） 得点 0.894 — 機能 energy-transmit, energy-generate, energy-store／流れ energy-transition — `sgeri2025-2060-china-electricity-21p8-trillion-kwh`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 人類は今後100〜200年（22世紀ごろ）でカルダシェフ尺度のタイプ I 文明に達しうる（2160年・推測・加来道雄（ニューヨーク市立大学）・米国） 得点 0.15 — 機能 energy-generate, energy-transmit／流れ energy-transition — `kaku2010-2160-kardashev-type1`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 人類がカルダシェフ尺度のタイプ I 文明に達するのは2371年ごろ（幅は2333〜2404年）（2371年・推測・Jonathan H. Jiang ほか（米航空宇宙局（NASA）ジェット推進研究所（JPL）・北京師範大学ほか）、学術誌 Galaxies・米国） 得点 0.288 — 機能 energy-generate, energy-transmit, energy-store／流れ energy-transition — `jiang2022-2371-kardashev-type1`

## 分岐している論点（不確実性。ここが signpost の候補）

- **energy-transition**（21世紀後半（2040〜2100年））: 主流「エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る」 — 支持 CNPC ETRI, DCDC, DG ENER, DNV, EC, EIA, ICCSD, IEA, IRENA, MSIT, MTI, NDC, NDRC ERI, NDRC・NEA, NEA, NISTEP, SGERI, 中共中央・国务院, 大韓民国 2050 炭素中立委員会, 経済産業省 ／ 反対 EIA, ExxonMobil, IEEJ
- **mobility-transformation**（21世紀後半（2040〜2100年））: 主流「人と物の移動が電動化・自動化し、交通の基盤が作り替えられる」 — 支持 BloombergNEF、BNEF, CAE, CALSTART, China SAE, DG CLIMA, DG MOVE, Deutsche Post DHL, MOTIE, MSIT, MTI, NDC, NISTEP, VTPI, カリフォルニア州知事室（Office of the Governor of California）, 中共中央・国务院, 国铁集团 ／ 反対 EUROCONTROL
- **electricity-demand-growth**（21世紀後半（2040〜2100年））: 主流「電化が進み、電力の需要は今世紀半ばまで増え続ける」 — 支持 CNPC ETRI, IEEJ, RTE, SGERI ／ 反対 NEA
- **nuclear-fission**（21世紀後半（2040〜2100年））: 主流「原子力（核分裂）による発電が増える」 — 支持 CGN, CNEA, IAEA, NISTEP, RTE, White House, インド原子力庁（DAE）（上院（Rajya Sabha）での政府の答弁）, インド政府 報道情報局（PIB）調査部（原子力庁（DAE）の発表）, 経済産業省 ／ 反対 EIA, RTE
- **shipping-fuel-transition**（21世紀後半（2040〜2100年））: 主流「船の燃料は重油から、アンモニア・メタノール・水素・合成メタン・バイオ燃料・電気など、一生を通じて排出の少ないエネルギーへ今世紀半ばまでに移る」 — 支持 DG MOVE, DNV, IRENA, MPA, 国土交通省・国際海運GHGゼロエミッションプロジェクト ／ 反対 EIA
- **carbon-neutrality**（21世紀後半（2040〜2100年））: 主流「温室効果ガスの排出が実質ゼロに近づく」 — 支持 DNV, DfT, EU, IATA、航空会社の業界団体, ICAO, ICCSD, IEA, IEEJ, IMO, ITU-T, JCER, MOTIE, MPA, Microsoft, NGFS, NISTEP, NYK Line, RITE, Shell plc, 中共中央・国务院, 内閣官房・環境省・経済産業省, 環境省 ／ 反対 DNV, EIA, ESPAS, ICCSD, IEA, IMO, JRC, NGFS, RITE, RTE, 国土交通省・国際海運GHGゼロエミッションプロジェクト
- **heavy-industry-decarbonization**（21世紀後半（2040〜2100年））: 主流「鉄鋼・セメント・化学の製造工程が、水素還元・電炉・CCUS（二酸化炭素の回収・利用・貯留）などの低排出の技術へ置き換わる」 — 支持 CAE, IEA, MOTIE, NDC, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ ／ 反対 IEA, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年

## 出典の地域ごとの見方（21 世紀後半）

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 5 | 2 | 2 |
| 中国 | 26 | 0 | 1 |
| 欧州 | 9 | 2 | 0 |
| 日本 | 6 | 1 | 0 |
| 国際 | 12 | 0 | 0 |
| その他 | 18 | 0 | 2 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| エネルギーを貯める | 定着 | 分岐×定着 44、合意×定着 12、孤立×定着 3 | 先行投資（見方は割れているが、技術は既に一方へ賭けている） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
