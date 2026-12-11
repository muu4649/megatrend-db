# 見通しとの突き合わせ: 放射冷却の建材

日射を反射し、熱を宇宙へ放射して、電力を使わずに屋根や壁を冷やす塗料・建材。 熱波が増える都市で、冷房の電力を減らし、熱中症を防ぐ。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 熱を逃がす・管理する（`heat-manage`） | 1.0 | 1.08 | 明示、分野:材料・化学、分野:防災・気候適応、語:冷却 |
| 気候の変化に適応する（`climate-adapt`） | 1.0 | 0.76 | 明示、分野:建設・土木・都市、分野:防災・気候適応、語:適応・熱波 |
| 軽くする（`lightweight`） | 0.25 | 1.38 | 分野:材料・化学 |
| エネルギーを節約する（`energy-efficiency`） | 0.5 | 0.66 | 明示 |
| 災害から守る（`disaster-protect`） | 0.25 | 0.96 | 分野:建設・土木・都市、分野:防災・気候適応 |
| 物質を置き換える（`material-substitute`） | 0.25 | 0.95 | 分野:材料・化学 |
| 物質を分離・回収する（`material-recover`） | 0.25 | 0.93 | 分野:材料・化学 |
| 構造を支え、長持ちさせる（`structure-durable`） | 0.25 | 0.81 | 分野:材料・化学、分野:建設・土木・都市 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `climate-warming` | 世界の平均気温は上がり続ける | 34 |
| `extreme-weather` | 熱波・豪雨・干ばつなどの極端な気象が増える | 27 |
| `cooling-demand` | 暑さと所得の上昇により、冷房のエネルギー需要が世界で大きく増える | 1 |

合う見通しは 86 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 9 | 4.65 | 4 | 3 | 2 | 米国3、日本3、欧州1、中国1、その他1 |
| 2050年代 | 24 | 13.39 | 10 | 5 | 9 | 欧州9、米国5、国際4、日本3、中国2、その他1 |
| 2060年代 | 2 | 1.17 | 1 | 0 | 1 | 中国1、欧州1 |
| 2070年代 | 1 | 0.39 | 0 | 0 | 1 | 日本1 |
| 2080〜2100年 | 35 | 27.01 | 14 | 19 | 2 | 国際16、欧州11、日本4、中国3、米国1 |
| 22世紀（2101〜2200年） | 6 | 2.8 | 0 | 0 | 6 | 米国4、国際2 |
| 23世紀（2201〜2300年） | 3 | 1.91 | 0 | 0 | 3 | 国際3 |
| 24世紀（2301〜2400年） | 1 | 0.58 | 0 | 0 | 1 | 米国1 |
| 26世紀（2501〜2600年） | 1 | 0.18 | 0 | 0 | 1 | 欧州1 |
| 30世紀（2901〜3000年） | 1 | 1.05 | 0 | 0 | 1 | 国際1 |
| 3000年より先（参考） | 3 | 2.26 | 0 | 0 | 3 | 国際2、欧州1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）

## 2040年代: 上位の見通し

- [合意] 今の主流の計算機のエネルギー効率のままなら、2040年に計算に要るエネルギーが世界のエネルギーの生産量を上回る（2040年・モデル予測・米国半導体工業会（SIA）・半導体研究協会（SRC）・米国） 得点 0.667 — 機能 energy-efficiency, heat-manage — `sia-src-ritr2015-2040-computing-energy-exceeds-world-energy`
- [分岐] 実施済みの政策のままでは、世界の温室効果ガスの年間排出量は 2040 年を過ぎても増え続ける（2040年・モデル予測・欧州戦略・政策分析システム（ESPAS）・欧州） 得点 0.603 — 機能 climate-adapt — `espas2024-2040-ghg-emissions-rise-implemented-policies`
- [孤立／通し合意] 商用の核融合発電炉を可能にする低コストの圧力容器・熱交換器の材料と発電システムは、日本で2047年ごろに社会的に実現すると専門家はみる（2047年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.584 — 機能 heat-manage, structure-durable — `nistep12-2047-fusion-reactor-materials`
- [合意／通し分岐] 中国工程院の航空の研究組は、2040年までに巡航マッハ1.8・航続距離8,000km以上の超音速旅客機の試作機を完成させ、初飛行させる目標を示す（2040年・計画・目標・中国工程院（CAE）・中国） 得点 0.572 — 機能 heat-manage, lightweight — `cae-aero2024-2040-supersonic-airliner-prototype`
- [合意／通し分岐] 韓国政府の長期科学技術戦略は、2045年に向けて極超音速機・再利用型の宇宙往還機・都市間ハイパーループで世界の都市を数時間で結ぶことを長期の課題とする（2045年・計画・目標・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.525 — 機能 lightweight, heat-manage — `innovatekorea2045-2045-ultra-high-speed-transport`
- [合意／通し分岐] 地下5000m程度にある超臨界水を使う地熱発電は、技術的には2038年ごろにできるが、日本で広がるのは2047年ごろになると専門家はみる（2047年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.524 — 機能 heat-manage — `nistep12-2047-supercritical-geothermal`
- [分岐] 水素還元製鉄やカーボンリサイクル高炉など、二酸化炭素を出さない次世代の高炉は、技術的には2033年ごろにできるが、日本で広がるのは2040年ごろになると専門家はみる（2040年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.466 — 機能 material-substitute, heat-manage — `nistep12-2040-co2-free-blast-furnace`
- [孤立] 米国の半導体の研究の側は、計算のエネルギー効率を今後20年（2045年ごろまで）で1,000倍以上に高める目標を掲げる（2045年・計画・目標・半導体研究協会（SRC）・米国） 得点 0.415 — 機能 energy-efficiency, heat-manage — `src-mapt2025-2045-computing-efficiency-1000x`

## 2050年代: 上位の見通し

- [合意] 米国の沿岸の海面は2050年までの30年間に平均10〜12インチ（約25〜30センチ）上がる（2050年・準確定・米国海洋大気庁（NOAA）・米国） 得点 1.0 — 機能 climate-adapt, disaster-protect, structure-durable／流れ extreme-weather — `noaa-slr2022-2050-us-coastal-sea-level`
- [孤立／通し合意] 米国の沿岸の浸水は2050年までに平均で今の10倍を超える頻度で起きるようになる（2050年・モデル予測・米国海洋大気庁（NOAA）・米国） 得点 0.933 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `noaa-slr2022-2050-us-flood-frequency`
- [孤立] 効率の改善策が無ければ、冷房のエネルギー需要は2050年までに3倍を超え、世界の世帯の約3分の2が冷房を持つ（2050年・シナリオ・国際エネルギー機関（IEA）・国際） 得点 0.868 — 機能 heat-manage, energy-efficiency, climate-adapt／流れ cooling-demand, extreme-weather — `iea-futurecooling2018-2050-space-cooling-energy-triples`
- [合意] 2055年までに、西太平洋が気候変動の複合的な影響で国家を失う世界で最初の地域になる可能性がある（2055年・専門家予測・英国国防省 開発・概念・ドクトリンセンター（DCDC）・欧州） 得点 0.679 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `uk-gst2055-2055-western-pacific-state-loss`
- [分岐] 韓国は2050年までにナフサを電気で加熱して分解する炉を商用化し、新設の石油化学プラントの65%に使う研究開発の目標を掲げる（2050年・計画・目標・産業通商資源部（MOTIE）・その他） 得点 0.67 — 機能 energy-efficiency, material-substitute, heat-manage — `motie-cnrnd2021-2050-electric-naphtha-cracker-65pct`
- [分岐] 世界のエネルギー起源の二酸化炭素の排出は、経済成長が低いケースを除き、2050年まで増え続ける（2050年・モデル予測・米国エネルギー情報局（EIA）・米国） 得点 0.667 — 機能 climate-adapt／流れ climate-warming — `eia-ieo2023-2050-global-energy-co2-rise`
- [合意] 中国沿岸の海面は今後30年（2050年代初め）までに68〜170mm上がると自然資源部は見込む（2052年・モデル予測・自然資源部（MNR）・中国） 得点 0.634 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `mnr-sealevel2021-2052-china-coastal-rise`
- [孤立／通し合意] 日本政府は2050年までに、台風や豪雨の強さ・時期・範囲を変える制御で、極端な風水害の被害を大幅に減らす目標を掲げる（2050年・計画・目標・内閣府 総合科学技術・イノベーション会議（CSTI）・日本） 得点 0.623 — 機能 disaster-protect, climate-adapt／流れ extreme-weather, climate-warming — `moonshot-2050-goal8-weather-control`

## 2060年代: 上位の見通し

- [合意／通し分岐] 2045〜2060年に中国では低周波送電や超伝導直流送電が規模を持って使われ、電気とガスを一体で運ぶ「超伝導エネルギー管路」も見込まれると国家能源局の青書は描く（2060年・計画・目標・国家能源局（NEA）・中国） 得点 0.59 — 機能 energy-efficiency, heat-manage — `nea-newpowersystem-2060-superconducting-energy-pipeline`
- [孤立／通し合意] 世界のデータセンターの電力の需要は2040年に2,700TWh、2060年に5,700TWhへ増え、2060年には世界の電力消費の6.8%を占める（2060年・モデル予測・DNV・欧州） 得点 0.585 — 機能 energy-efficiency, heat-manage — `dnv-eto2026-2060-data-centre-electricity`

## 2070年代: 上位の見通し

- [孤立／通し分岐] 先進技術シナリオでも、世界の二酸化炭素排出が実質ゼロになるのは2073年で、1.5℃目標には事実上届かない（2073年・シナリオ・日本エネルギー経済研究所（IEEJ）・日本） 得点 0.392 — 機能 climate-adapt／流れ climate-warming — `ieej-outlook2026-2073-global-co2-net-zero`

## 2080〜2100年: 上位の見通し

- [分岐] パリ協定の2℃目標が達成される2℃上昇シナリオでは、日本の年平均気温の上昇は21世紀末に20世紀末より約1.4℃にとどまる（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.476 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-2c`
- [分岐] 追加の緩和策を取らない4℃上昇シナリオでは、日本の年平均気温は21世紀末に20世紀末より約4.5℃上がり、猛暑日は年に約17.5日増える（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.44 — 機能 climate-adapt, heat-manage, energy-efficiency／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-4c`
- [合意] 気温上昇を1.5°Cの水準に抑えても、50年に1度の猛暑は8.6倍、10年に1度の大雨は1.5倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.419 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-1-5c`
- [合意] 2100 年には、今は「強い」とされる熱波にさらされる欧州の人が年 1 億人超（1.5℃）から約 3 億人（3℃）に増える（2100年・モデル予測・欧州委員会 共同研究センター（JRC）・欧州） 得点 1.33 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `jrc-pesetaiv-2100-heatwave-exposure`
- [分岐] 中国の年平均気温は21世紀を通じて上がり続け、21世紀末（2081〜2100年）には排出の経路によって地域ごとに約1.3〜6.8℃上がると中国の第4次国家報告は予測する（2100年・モデル予測・生態環境部（MEE）・中国） 得点 1.297 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `cn-nc4-2100-china-warming-by-scenario`
- [分岐] 排出が非常に多いシナリオ（SSP5-8.5）では、2081〜2100年の気温上昇は4.4°Cに達する（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.28 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp5-85`
- [合意] 気温上昇が4°Cの水準では、50年に1度の猛暑が39.2倍、10年に1度の干ばつが4.1倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.274 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-4c`
- [分岐] 中間的な排出のシナリオ（SSP2-4.5）では、2081〜2100年の気温上昇は2.7°Cに達し、今世紀中に2°Cを超える可能性が極めて高い（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.19 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp2-45`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 温室効果ガスの排出が非常に少ない場合でも、世界平均海面水位は2150年までに0.37〜0.86m上がる（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.718 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2150-sea-level-very-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2150年までに0.98〜1.88m上がり、5mに迫る上昇も排除できない（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.689 — 機能 climate-adapt, disaster-protect, structure-durable — `ipcc-ar6-wg1-2150-sea-level-high-emissions`
- [孤立] 高位シナリオでは、世界の平均の海面は2150年に2000年比で12.2フィート（約3.7メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.417 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-high-scenario`
- [孤立] 中位シナリオでは、世界の平均の海面は2150年に2000年比で6.2フィート（約1.9メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.414 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-intermediate-scenario`
- [孤立] 低位シナリオでも、世界の平均の海面は2150年に2000年比で1.4フィート（約0.4メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.396 — 機能 climate-adapt, structure-durable — `noaa-slr2022-2150-global-sea-level-low-scenario`
- [孤立] 今後1世紀ほどのうち（2116年ごろ）に人の脳を写した「エム」が現れ、世界経済が数週間ごとに倍になる時代が来る（2116年・推測・Robin Hanson（ジョージ・メイソン大学）、Oxford University Press・米国） 得点 0.166 — 機能 heat-manage — `hanson2016-2116-em-era`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 温室効果ガスの排出が少ない場合でも、世界平均海面水位は2300年までに0.3〜3.1m上がる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.712 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2300年までに1.7〜6.8m上がり、氷崖の崩壊を考えると最大16mに達しうる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.608 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-high-emissions`
- [孤立] 海洋の昇温は、温室効果ガスの排出が少ない場合でも少なくとも2300年まで続き、数百年から数千年は元に戻らない（2300年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.59 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar6-wg1-2300-ocean-warming-continues`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 南極のスウェイツ氷河の崩壊はすでに始まっており、最も可能性が高い200〜500年後（2200年代〜2500年代初め）に進む（2364年・モデル予測・ワシントン大学（University of Washington）、Ian Joughin・米国） 得点 0.578 — 機能 climate-adapt — `uw-2364-thwaites-glacier-collapse`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 人口とエネルギー消費の伸びが続けば、600年以内（2600年ごろ）に地球は住めないほど熱くなる（2600年・推測・Stephen Hawking・欧州） 得点 0.182 — 機能 energy-efficiency, heat-manage — `hawking2017-2600-earth-overheating`

## 30世紀（2901〜3000年）: 上位の見通し

- [孤立] 排出された二酸化炭素の約15〜40%は1000年以上（今世紀の排出なら3000年頃以後も）大気中に残り、排出を止めても気温は数世紀高いままになる（3000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 1.046 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar5-wg1-3000-co2-persistence`

## 3000年より先（参考）: 上位の見通し

- [孤立] 人為的な二酸化炭素の排出により次の氷期の始まりは遅れ、累積1000〜1500ギガトン炭素の排出で少なくとも10万年先送りされる（102000年・モデル予測・ポツダム気候影響研究所（PIK）・欧州） 得点 1.026 — 機能 climate-adapt／流れ climate-warming — `pik-102000-next-ice-age-postponed`
- [孤立] 海面は数千年にわたって上がり続け、温暖化を1.5℃に抑えても今後2000年で約2〜3m上昇する（4000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.671 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-commitment-1p5c`
- [孤立] 温暖化が5℃に達すると、世界平均海面水位は今後2000年で19〜22m上昇する（4000年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.566 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-5c-warming`

## 分岐している論点（不確実性。ここが signpost の候補）

- **climate-warming**（21世紀後半（2040〜2100年））: 主流「世界の平均気温は上がり続ける」 — 支持 DNV, IPCC, MEE, Shell plc, ローマクラブ, 文部科学省・気象庁 ／ 反対 IPCC, Shell plc, ローマクラブ
- **heavy-industry-decarbonization**（21世紀後半（2040〜2100年））: 主流「鉄鋼・セメント・化学の製造工程が、水素還元・電炉・CCUS（二酸化炭素の回収・利用・貯留）などの低排出の技術へ置き換わる」 — 支持 CAE, IEA, MOTIE, NDC, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ ／ 反対 IEA, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ
- **carbon-neutrality**（21世紀後半（2040〜2100年））: 主流「温室効果ガスの排出が実質ゼロに近づく」 — 支持 DNV, DfT, EU, IATA、航空会社の業界団体, ICAO, ICCSD, IEA, IEEJ, IMO, ITU-T, JCER, MOTIE, MPA, Microsoft, NGFS, NISTEP, NYK Line, RITE, Shell plc, 中共中央・国务院, 内閣官房・環境省・経済産業省, 環境省 ／ 反対 DNV, EIA, ESPAS, ICCSD, IEA, IMO, JRC, NGFS, RITE, RTE, 国土交通省・国際海運GHGゼロエミッションプロジェクト
- **energy-transition**（21世紀後半（2040〜2100年））: 主流「エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る」 — 支持 CNPC ETRI, DCDC, DG ENER, DNV, EC, EIA, ICCSD, IEA, IRENA, MSIT, MTI, NDC, NDRC ERI, NDRC・NEA, NEA, NISTEP, SGERI, 中共中央・国务院, 大韓民国 2050 炭素中立委員会, 経済産業省 ／ 反対 EIA, ExxonMobil, IEEJ
- **china-trajectory**（21世紀後半（2040〜2100年））: 主流「中国が世界最大級の経済・技術の大国であり続ける」 — 支持 CAE, CAS, ESPAS, RAND Corporation, 中共中央, 中共中央・国务院, 交通运输部等九部门, 国务院 ／ 反対 CASS, RAND Corporation, SASS
- **urbanization**（21世紀後半（2040〜2100年））: 主流「都市に住む人の割合が上がり続ける」 — 支持 UN DESA, 日立京大ラボ ／ 反対 日立京大ラボ
- **mobility-transformation**（21世紀後半（2040〜2100年））: 主流「人と物の移動が電動化・自動化し、交通の基盤が作り替えられる」 — 支持 BloombergNEF、BNEF, CAE, CALSTART, China SAE, DG CLIMA, DG MOVE, Deutsche Post DHL, MOTIE, MSIT, MTI, NDC, NISTEP, VTPI, カリフォルニア州知事室（Office of the Governor of California）, 中共中央・国务院, 国铁集团 ／ 反対 EUROCONTROL
- **transport-demand-growth**（21世紀後半（2040〜2100年））: 主流「旅客と貨物の移動の量は今世紀半ばまで増え続ける」 — 支持 Airbus, Boeing, COMAC, Deutsche Post DHL, EUROCONTROL, FHWA, IATA、航空会社の業界団体, IEA, MPA, 国連アジア太平洋経済社会委員会（ESCAP）事務局 ／ 反対 Deutsche Post DHL, 味水佑毅
- **global-governance**（21世紀後半（2040〜2100年））: 主流「地球規模の課題に対する国際協調が機能する」 — 支持 DCDC, JRC, NIC ／ 反対 DCDC, JRC, NIC
- **space-mass-settlement**（21世紀後半（2040〜2100年））: 主流「地球の外に、地球から自立した大規模な居住地ができる」 — 支持 SpaceX ／ 反対 Martin Rees（英国王室天文官、ケンブリッジ大学）、The Spectator

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年
- **agi**（世界・出現）: 早い 2040年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））〜 遅い 2070年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））、差 30 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 7 | 2 | 0 |
| 中国 | 6 | 0 | 1 |
| 欧州 | 16 | 5 | 1 |
| 日本 | 8 | 0 | 3 |
| 国際 | 11 | 7 | 2 |
| その他 | 2 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 気候の変化に適応する | 単発 | 分岐×単発 24、合意×単発 24、孤立×単発 17 | 分岐×単発 |
| 熱を逃がす・管理する | 定着 | 分岐×定着 11、合意×定着 12、孤立×定着 4 | 主戦場（差別化が難しい） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
