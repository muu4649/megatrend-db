# 見通しとの突き合わせ: 放射冷却の建材

日射を反射し、熱を宇宙へ放射して、電力を使わずに屋根や壁を冷やす塗料・建材。 熱波が増える都市で、冷房の電力を減らし、熱中症を防ぐ。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 熱を逃がす・管理する（`heat-manage`） | 1.0 | 1.12 | 明示、分野:材料・化学、分野:防災・気候適応、語:冷却 |
| 気候の変化に適応する（`climate-adapt`） | 1.0 | 0.73 | 明示、分野:建設・土木・都市、分野:防災・気候適応、語:適応・熱波 |
| エネルギーを節約する（`energy-efficiency`） | 0.5 | 0.82 | 明示 |
| 軽くする（`lightweight`） | 0.25 | 1.5 | 分野:材料・化学 |
| 物質を置き換える（`material-substitute`） | 0.25 | 0.98 | 分野:材料・化学 |
| 災害から守る（`disaster-protect`） | 0.25 | 0.96 | 分野:建設・土木・都市、分野:防災・気候適応 |
| 物質を分離・回収する（`material-recover`） | 0.25 | 0.91 | 分野:材料・化学 |
| 構造を支え、長持ちさせる（`structure-durable`） | 0.25 | 0.81 | 分野:材料・化学、分野:建設・土木・都市 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `climate-warming` | 世界の平均気温は上がり続ける | 34 |
| `extreme-weather` | 熱波・豪雨・干ばつなどの極端な気象が増える | 25 |
| `cooling-demand` | 暑さと所得の上昇により、冷房のエネルギー需要が世界で大きく増える | 1 |

合う見通しは 82 件。需要が 2 件以上の見通しで示される最初の年代: 21世紀後半（2040〜2100年）。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 21世紀後半（2040〜2100年） | 67 | 43.87 | 29 | 31 | 7 | 国際23、欧州18、日本11、米国8、中国6、その他1 |
| 22世紀（2101〜2200年） | 6 | 2.75 | 0 | 0 | 6 | 米国4、国際2 |
| 23世紀（2201〜2300年） | 3 | 1.86 | 0 | 0 | 3 | 国際3 |
| 24世紀（2301〜2400年） | 1 | 0.56 | 0 | 0 | 1 | 米国1 |
| 26世紀（2501〜2600年） | 1 | 0.2 | 0 | 0 | 1 | 欧州1 |
| 30世紀（2901〜3000年） | 1 | 1.03 | 0 | 0 | 1 | 国際1 |
| 3000年より先（参考） | 3 | 2.21 | 0 | 0 | 3 | 国際2、欧州1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）

### 21 世紀後半の 10 年ごと

| 10 年 | 得点の合計 |
|---|---|
| 2040年代 | 3.88 |
| 2050年代 | 11.88 |
| 2060年代 | 1.26 |
| 2070年代 | 0.39 |
| 2090年代 | 0.5 |
| 2100年代 | 25.97 |

## 21世紀後半（2040〜2100年）: 上位の見通し

- [分岐] パリ協定の2℃目標が達成される2℃上昇シナリオでは、日本の年平均気温の上昇は21世紀末に20世紀末より約1.4℃にとどまる（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.481 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-2c`
- [分岐] 追加の緩和策を取らない4℃上昇シナリオでは、日本の年平均気温は21世紀末に20世紀末より約4.5℃上がり、猛暑日は年に約17.5日増える（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.479 — 機能 climate-adapt, heat-manage, energy-efficiency／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-4c`
- [合意] 気温上昇を1.5°Cの水準に抑えても、50年に1度の猛暑は8.6倍、10年に1度の大雨は1.5倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.424 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-1-5c`
- [合意] 2100 年には、今は「強い」とされる熱波にさらされる欧州の人が年 1 億人超（1.5℃）から約 3 億人（3℃）に増える（2100年・モデル予測・欧州委員会 共同研究センター（JRC）・欧州） 得点 1.334 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `jrc-pesetaiv-2100-heatwave-exposure`
- [分岐] 中国の年平均気温は21世紀を通じて上がり続け、21世紀末（2081〜2100年）には排出の経路によって地域ごとに約1.3〜6.8℃上がると中国の第4次国家報告は予測する（2100年・モデル予測・生態環境部（MEE）・中国） 得点 1.301 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `cn-nc4-2100-china-warming-by-scenario`
- [分岐] 排出が非常に多いシナリオ（SSP5-8.5）では、2081〜2100年の気温上昇は4.4°Cに達する（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.284 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp5-85`
- [合意] 気温上昇が4°Cの水準では、50年に1度の猛暑が39.2倍、10年に1度の干ばつが4.1倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.277 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-4c`
- [分岐] 中間的な排出のシナリオ（SSP2-4.5）では、2081〜2100年の気温上昇は2.7°Cに達し、今世紀中に2°Cを超える可能性が極めて高い（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.194 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp2-45`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 温室効果ガスの排出が非常に少ない場合でも、世界平均海面水位は2150年までに0.37〜0.86m上がる（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.702 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2150-sea-level-very-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2150年までに0.98〜1.88m上がり、5mに迫る上昇も排除できない（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.676 — 機能 climate-adapt, disaster-protect, structure-durable — `ipcc-ar6-wg1-2150-sea-level-high-emissions`
- [孤立] 高位シナリオでは、世界の平均の海面は2150年に2000年比で12.2フィート（約3.7メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.41 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-high-scenario`
- [孤立] 中位シナリオでは、世界の平均の海面は2150年に2000年比で6.2フィート（約1.9メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.406 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-intermediate-scenario`
- [孤立] 低位シナリオでも、世界の平均の海面は2150年に2000年比で1.4フィート（約0.4メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.387 — 機能 climate-adapt, structure-durable — `noaa-slr2022-2150-global-sea-level-low-scenario`
- [孤立] 今後1世紀ほどのうち（2116年ごろ）に人の脳を写した「エム」が現れ、世界経済が数週間ごとに倍になる時代が来る（2116年・推測・Robin Hanson（ジョージ・メイソン大学）、Oxford University Press・米国） 得点 0.172 — 機能 heat-manage — `hanson2016-2116-em-era`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 温室効果ガスの排出が少ない場合でも、世界平均海面水位は2300年までに0.3〜3.1m上がる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.696 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2300年までに1.7〜6.8m上がり、氷崖の崩壊を考えると最大16mに達しうる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.595 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-high-emissions`
- [孤立] 海洋の昇温は、温室効果ガスの排出が少ない場合でも少なくとも2300年まで続き、数百年から数千年は元に戻らない（2300年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.574 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar6-wg1-2300-ocean-warming-continues`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 南極のスウェイツ氷河の崩壊はすでに始まっており、最も可能性が高い200〜500年後（2200年代〜2500年代初め）に進む（2364年・モデル予測・ワシントン大学（University of Washington）、Ian Joughin・米国） 得点 0.562 — 機能 climate-adapt — `uw-2364-thwaites-glacier-collapse`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 人口とエネルギー消費の伸びが続けば、600年以内（2600年ごろ）に地球は住めないほど熱くなる（2600年・推測・Stephen Hawking（ケンブリッジ大学。Tencent WE Summit での講演、The Week の報道）・欧州） 得点 0.197 — 機能 energy-efficiency, heat-manage — `hawking2017-2600-earth-overheating`

## 30世紀（2901〜3000年）: 上位の見通し

- [孤立] 排出された二酸化炭素の約15〜40%は1000年以上（今世紀の排出なら3000年頃以後も）大気中に残り、排出を止めても気温は数世紀高いままになる（3000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 1.027 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar5-wg1-3000-co2-persistence`

## 3000年より先（参考）: 上位の見通し

- [孤立] 人為的な二酸化炭素の排出により次の氷期の始まりは遅れ、累積1000〜1500ギガトン炭素の排出で少なくとも10万年先送りされる（102000年・モデル予測・ポツダム気候影響研究所（PIK）・欧州） 得点 1.004 — 機能 climate-adapt／流れ climate-warming — `pik-102000-next-ice-age-postponed`
- [孤立] 海面は数千年にわたって上がり続け、温暖化を1.5℃に抑えても今後2000年で約2〜3m上昇する（4000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.652 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-commitment-1p5c`
- [孤立] 温暖化が5℃に達すると、世界平均海面水位は今後2000年で19〜22m上昇する（4000年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.55 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-5c-warming`

## 分岐している論点（不確実性。ここが signpost の候補）

- **climate-warming**（21世紀後半（2040〜2100年））: 主流「世界の平均気温は上がり続ける」 — 支持 DNV, IPCC, MEE, Shell plc, ローマクラブの取り組み。Stoknes ほか, 文部科学省・気象庁 ／ 反対 IPCC, Shell plc, ローマクラブの取り組み。Stoknes ほか
- **carbon-neutrality**（21世紀後半（2040〜2100年））: 主流「温室効果ガスの排出が実質ゼロに近づく」 — 支持 EU, IATA、航空会社の業界団体, ICAO, ICCSD, IEA, IEEJ, IMO, JCER, Microsoft, NGFS, NISTEP, RITE, Shell plc, 中共中央・国务院, 内閣官房・環境省・経済産業省, 閣議決定。概要は内閣官房・環境省・経済産業省 ／ 反対 DNV, EIA, ESPAS, ICCSD, IEA, JRC, NGFS, RITE, RTE
- **energy-transition**（21世紀後半（2040〜2100年））: 主流「エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る」 — 支持 CCA, CNPC ETRI, DCDC, DG ENER, DNV, EC, EIA, ICCSD, IEA, IRENA, JST APRC, NDRC ERI, NDRC・NEA, NEA, NISTEP, SGERI, シンガポール政府（公表は貿易産業省（MTI）、現在はエネルギー・貿易産業省（METI）のサイトに掲載）。太陽光の上限はシンガポール太陽エネルギー研究所（SERIS）の見積もり, 中共中央・国务院, 経済産業省 ／ 反対 EIA, ExxonMobil, IEEJ
- **mobility-transformation**（21世紀後半（2040〜2100年））: 主流「人と物の移動が電動化・自動化し、交通の基盤が作り替えられる」 — 支持 BloombergNEF、BNEF, CCA, China SAE, JST APRC, NISTEP, シンガポール政府（公表は貿易産業省（MTI）、現在はエネルギー・貿易産業省（METI）のサイトに掲載）。2040 年の構想は陸上交通庁（LTA）の陸上交通マスタープラン 2040, ビクトリア交通政策研究所（Victoria Transport Policy Institute、VTPI）。著者は Todd Litman, 中共中央・国务院 ／ 反対 EUROCONTROL
- **urbanization**（21世紀後半（2040〜2100年））: 主流「都市に住む人の割合が上がり続ける」 — 支持 UN DESA, 日立京大ラボ ／ 反対 日立京大ラボ
- **circular-economy**（21世紀後半（2040〜2100年））: 主流「資源を循環させて使うことが経済の前提になる」 — 支持 IAI, IEA, IRP, JST APRC, UNEP, World Bank, ピュー慈善財団（The Pew Charitable Trusts）・SYSTEMIQ, 中共中央・国务院 ／ 反対 UNEP IETC, World Bank, ピュー慈善財団（The Pew Charitable Trusts）・SYSTEMIQ
- **global-governance**（21世紀後半（2040〜2100年））: 主流「地球規模の課題に対する国際協調が機能する」 — 支持 DCDC, JRC, NIC ／ 反対 DCDC, JRC, NIC
- **space-mass-settlement**（21世紀後半（2040〜2100年））: 主流「地球の外に、地球から自立した大規模な居住地ができる」 — 支持 Elon Musk（SpaceX）。論文は学術誌 New Space 5巻2号に掲載、Fortune の報道 ／ 反対 Martin Rees（英国王室天文官、ケンブリッジ大学）、The Spectator

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年
- **agi**（世界・出現）: 早い 2040年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））〜 遅い 2070年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））、差 30 年

## 出典の地域ごとの見方（21 世紀後半）

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 6 | 2 | 0 |
| 中国 | 5 | 0 | 1 |
| 欧州 | 12 | 5 | 1 |
| 日本 | 8 | 0 | 3 |
| 国際 | 14 | 7 | 2 |
| その他 | 1 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 気候の変化に適応する | 単発 | 分岐×単発 23、合意×単発 22、孤立×単発 17 | 分岐×単発 |
| 熱を逃がす・管理する | 定着 | 分岐×定着 9、合意×定着 9、孤立×定着 4 | 先行投資（見方は割れているが、技術は既に一方へ賭けている） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
