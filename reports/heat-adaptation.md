# 見通しとの突き合わせ: 放射冷却の建材

日射を反射し、熱を宇宙へ放射して、電力を使わずに屋根や壁を冷やす塗料・建材。 熱波が増える都市で、冷房の電力を減らし、熱中症を防ぐ。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 熱を逃がす・管理する（`heat-manage`） | 1.0 | 1.03 | 明示、分野:材料・化学、分野:防災・気候適応、語:冷却 |
| 気候の変化に適応する（`climate-adapt`） | 1.0 | 0.76 | 明示、分野:建設・土木・都市、分野:防災・気候適応、語:適応・熱波 |
| 軽くする（`lightweight`） | 0.25 | 1.49 | 分野:材料・化学 |
| エネルギーを節約する（`energy-efficiency`） | 0.5 | 0.7 | 明示 |
| 災害から守る（`disaster-protect`） | 0.25 | 0.98 | 分野:建設・土木・都市、分野:防災・気候適応 |
| 物質を分離・回収する（`material-recover`） | 0.25 | 0.96 | 分野:材料・化学 |
| 物質を置き換える（`material-substitute`） | 0.25 | 0.95 | 分野:材料・化学 |
| 構造を支え、長持ちさせる（`structure-durable`） | 0.25 | 0.8 | 分野:材料・化学、分野:建設・土木・都市 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `heat-exposure` | 人の暮らす土地の暑さが増し、健康を損なうほどの暑さにさらされる人が大きく増える | 4 |
| `climate-warming` | 世界の平均気温は上がり続ける | 48 |
| `extreme-weather` | 熱波・豪雨・干ばつなどの極端な気象が増える | 34 |
| `cooling-demand` | 暑さと所得の上昇により、冷房のエネルギー需要が世界で大きく増える | 5 |

合う見通しは 120 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 21 | 13.4 | 5 | 3 | 13 | 欧州7、米国5、日本4、国際3、中国1、その他1 |
| 2050年代 | 33 | 18.8 | 10 | 10 | 13 | 国際11、欧州10、米国5、日本3、その他2、中国2 |
| 2060年代 | 7 | 4.43 | 0 | 2 | 5 | 国際4、欧州2、中国1 |
| 2070年代 | 9 | 8.55 | 1 | 0 | 8 | 欧州5、日本2、米国1、国際1 |
| 2080〜2100年 | 35 | 27.74 | 13 | 19 | 3 | 国際16、欧州11、日本4、中国3、米国1 |
| 22世紀（2101〜2200年） | 6 | 2.8 | 0 | 0 | 6 | 米国4、国際2 |
| 23世紀（2201〜2300年） | 3 | 1.91 | 0 | 0 | 3 | 国際3 |
| 24世紀（2301〜2400年） | 1 | 0.58 | 0 | 0 | 1 | 米国1 |
| 26世紀（2501〜2600年） | 1 | 0.18 | 0 | 0 | 1 | 欧州1 |
| 30世紀（2901〜3000年） | 1 | 1.05 | 0 | 0 | 1 | 国際1 |
| 3000年より先（参考） | 3 | 2.26 | 0 | 0 | 3 | 国際2、欧州1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）

## 2040年代: 上位の見通し

- [孤立] 世界の冷房に使う電力の需要は2040年までに80%増え、インド亜大陸で3倍、東南アジアで4倍になる（2040年・モデル予測・デット・ノルスケ・ベリタス（DNV）・欧州） 得点 1.427 — 機能 heat-manage, energy-efficiency, climate-adapt／流れ cooling-demand — `dnv-eto2026-2040-cooling-electricity-demand-plus-80pct`
- [孤立／通し合意] 2003年の欧州の熱波ほどの厳しい暑さの夏は、2040年代にはありふれたものになりうる（2040年・モデル予測・英国気象庁（Met Office）・欧州） 得点 1.375 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `metoffice-christidis2014-2040-2003-heatwave-commonplace`
- [孤立／通し分岐†] 排出が最も多い経路（SSP5-8.5）では、世界の平均気温の上昇は2043年ごろ（2034〜2052年）に2℃を超える（2043年・モデル予測・カーボン・ブリーフ（Carbon Brief）・欧州） 得点 1.375 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming — `carbonbrief2020-2043-2c-exceeded-ssp585`
- [孤立] 東南アジアのエアコンは2040年に3億台へ増え、冷房が地域の電力需要の山の最大3割を占めうる（2040年・モデル予測・国際エネルギー機関（IEA）・国際） 得点 1.104 — 機能 heat-manage, energy-efficiency／流れ cooling-demand — `iea-coolingsea2019-2040-southeast-asia-300-million-acs`
- [孤立] 冷房の機器と建物の効率を政策で高めれば、東南アジアで冷房が電力需要の山に占める割合は2040年に2割未満に抑えられる（2040年・シナリオ・国際エネルギー機関（IEA）・国際） 得点 0.743 — 機能 energy-efficiency, heat-manage／流れ cooling-demand — `iea-coolingsea2019-2040-efficient-cooling-peak-below-20pct`
- [合意] 今の主流の計算機のエネルギー効率のままなら、2040年に計算に要るエネルギーが世界のエネルギーの生産量を上回る（2040年・モデル予測・米国半導体工業会（SIA）・半導体研究協会（SRC）・米国） 得点 0.654 — 機能 energy-efficiency, heat-manage — `sia-src-ritr2015-2040-computing-energy-exceeds-world-energy`
- [分岐] 実施済みの政策のままでは、世界の温室効果ガスの年間排出量は 2040 年を過ぎても増え続ける（2040年・モデル予測・欧州戦略・政策分析システム（ESPAS）・欧州） 得点 0.603 — 機能 climate-adapt — `espas2024-2040-ghg-emissions-rise-implemented-policies`
- [孤立／通し合意] 商用の核融合発電炉を可能にする低コストの圧力容器・熱交換器の材料と発電システムは、日本で2047年ごろに社会的に実現すると専門家はみる（2047年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.566 — 機能 heat-manage, structure-durable — `nistep12-2047-fusion-reactor-materials`

## 2050年代: 上位の見通し

- [孤立] 効率の改善策が無ければ、冷房のエネルギー需要は2050年までに3倍を超え、世界の世帯の約3分の2が冷房を持つ（2050年・モデル予測・国際エネルギー機関（IEA）・国際） 得点 1.433 — 機能 heat-manage, energy-efficiency, climate-adapt／流れ cooling-demand, extreme-weather — `iea-futurecooling2018-2050-space-cooling-energy-triples`
- [分岐†] 中間的な排出のシナリオでは、2041〜2060年の世界の平均気温は産業革命前より2.0℃高くなり、2℃を超える可能性のほうが高い（2050年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.369 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming, extreme-weather — `ipcc-ar6-2050-ssp245-mid-term-warming-2c`
- [合意] 米国の沿岸の海面は2050年までの30年間に平均10〜12インチ（約25〜30センチ）上がる（2050年・準確定・米国海洋大気庁（NOAA）・米国） 得点 1.001 — 機能 climate-adapt, disaster-protect, structure-durable／流れ extreme-weather — `noaa-slr2022-2050-us-coastal-sea-level`
- [孤立／通し合意] 米国の沿岸の浸水は2050年までに平均で今の10倍を超える頻度で起きるようになる（2050年・モデル予測・米国海洋大気庁（NOAA）・米国） 得点 0.935 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `noaa-slr2022-2050-us-flood-frequency`
- [分岐†] エネルギーの移行が最も起こりそうな道筋で進むと、気温上昇を2℃に抑えるための炭素予算は2052年に使い果たされる（2052年・モデル予測・DNV・欧州） 得点 0.823 — 機能 climate-adapt／流れ climate-warming — `dnv-eto2026-2052-2c-carbon-budget-exhausted`
- [孤立／通し分岐] 生態系の脅威により、2050年までに推計12億人が住む場所を追われる危険にさらされる（2050年・モデル予測・経済平和研究所（IEP）・その他） 得点 0.702 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `iep-etr2020-2050-1-2b-at-risk-of-displacement`
- [合意] 2055年までに、西太平洋が気候変動の複合的な影響で国家を失う世界で最初の地域になる可能性がある（2055年・専門家予測・英国国防省 開発・概念・ドクトリンセンター（DCDC）・欧州） 得点 0.681 — 機能 climate-adapt, disaster-protect／流れ extreme-weather — `uk-gst2055-2055-western-pacific-state-loss`
- [分岐] 世界のエネルギー起源の二酸化炭素の排出は、経済成長が低いケースを除き、2050年まで増え続ける（2050年・モデル予測・米国エネルギー情報局（EIA）・米国） 得点 0.667 — 機能 climate-adapt／流れ climate-warming — `eia-ieo2023-2050-global-energy-co2-rise`

## 2060年代: 上位の見通し

- [孤立／通し分岐†] 各国の排出削減の約束が守られなければ、世界の気温は早ければ2060年代に産業革命前より4℃高くなりうる（2060年・シナリオ・世界銀行（World Bank）・国際） 得点 0.825 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming, extreme-weather — `worldbank-tdth2012-2060-4c-warming-as-early-as-2060s`
- [分岐†] 各国の今の約束を織り込んだ基準のシナリオでは、2060年でも最終エネルギーに占める電気の割合は26%にとどまり、気候の目標に届かない（2060年・モデル予測・国際エネルギー機関（IEA）・国際） 得点 0.779 — 機能 energy-efficiency, heat-manage — `iea-etp2017-2060-rts-electricity-share-26pct`
- [孤立／通し分岐] 大西洋の南北の循環（AMOC）は、今の排出の道筋が続けば2065年ごろ（95%の幅は2037〜2109年）に崩壊する（2065年・モデル予測・コペンハーゲン大学（UCPH）・欧州） 得点 0.728 — 機能 climate-adapt／流れ climate-warming — `ditlevsen2023-2065-amoc-collapse`
- [孤立／通し分岐†] 新しい政策が無ければ、世界の温室効果ガスの排出は2060年に750億トン（CO2換算）に増え、そのうち約500億トンを物質の採掘・加工・利用に関わる排出が占める（2060年・モデル予測・経済協力開発機構（OECD）・国際） 得点 0.654 — 機能 material-recover, material-substitute／流れ climate-warming — `oecd-gmro2019-2060-materials-ghg-50gt`
- [分岐†] 2045〜2060年に中国では低周波送電や超伝導直流送電が規模を持って使われ、電気とガスを一体で運ぶ「超伝導エネルギー管路」も見込まれると国家能源局の青書は描く（2060年・計画・目標・国家能源局（NEA）・中国） 得点 0.58 — 機能 energy-efficiency, heat-manage — `nea-newpowersystem-2060-superconducting-energy-pipeline`
- [孤立／通し合意] 世界のデータセンターの電力の需要は2040年に2,700TWh、2060年に5,700TWhへ増え、2060年には世界の電力消費の6.8%を占める（2060年・モデル予測・DNV・欧州） 得点 0.574 — 機能 energy-efficiency, heat-manage — `dnv-eto2026-2060-data-centre-electricity`
- [孤立／通し合意] 二酸化炭素の濃度が550ppm前後に達する2060年代には、多くの海域でサンゴ礁が溶け始める（2060年・シナリオ・世界銀行（World Bank）・国際） 得点 0.295 — 機能 climate-adapt — `worldbank-tdth2012-2060-coral-reefs-start-dissolving`

## 2070年代: 上位の見通し

- [孤立／通し合意] 2070年代の8月、東京・大阪・名古屋の平均気温は2000年代より約2.3℃高くなり、東京では日中の62%が激しい運動を控えるべき暑さになる（2075年・モデル予測・筑波大学（筑波大）・日本） 得点 1.34 — 機能 heat-manage, climate-adapt, energy-efficiency／流れ heat-exposure, climate-warming, cooling-demand — `tsukuba-kusaka2012-2075-tokyo-osaka-nagoya-heat-stress`
- [孤立／通し分岐†] 排出が多い場合、英国の夏の平均気温は2070年に1.3〜5.1℃、冬は0.6〜3.8℃上がり、2070年代の暑い夏の日は3.8〜6.8℃高くなる（2070年・モデル予測・英国気象庁（Met Office）・欧州） 得点 1.337 — 機能 climate-adapt, heat-manage, structure-durable／流れ climate-warming, extreme-weather — `metoffice-ukcp18-2070-uk-summer-warming`
- [孤立／通し合意] 排出が多い場合、英国で最高気温30℃超が2日以上続く熱波は、今の年0.2回から2070年に年4.1回へ増え、夏は乾き冬は雨が増える（2070年・モデル予測・英国気象庁（Met Office）・欧州） 得点 1.269 — 機能 climate-adapt, disaster-protect, heat-manage／流れ extreme-weather, climate-warming — `metoffice-ukcp18-2070-uk-hot-spells`
- [孤立／通し合意] 排出を強く抑える経路なら、2070年に人の住む気候の範囲の外に出る人は約15億人（世界人口の約13%）にとどまる（2070年・モデル予測・ワーゲニンゲン大学（WUR）・欧州） 得点 1.256 — 機能 climate-adapt, heat-manage／流れ heat-exposure, climate-warming — `xu2020-2070-human-climate-niche-rcp26-1-5-billion`
- [孤立／通し合意] 排出が多く、人が移住しないままなら、2070年には約35億人（世界人口の約3分の1）が年平均気温29℃以上の土地に暮らすことになる（2070年・モデル予測・ワーゲニンゲン大学（WUR）・欧州） 得点 1.238 — 機能 climate-adapt, heat-manage／流れ heat-exposure, climate-warming — `xu2020-2070-human-climate-niche-3-5-billion`
- [孤立／通し分岐] 調べた538種の動植物のうち、2070年までに調査地の範囲で絶滅するのは中程度の排出で16%、多い排出で30%と推計される（2070年・モデル予測・アリゾナ大学（UA）・米国） 得点 0.642 — 機能 climate-adapt／流れ climate-warming — `uarizona-romanpalacios2020-2070-species-loss`
- [孤立／通し合意] 海面上昇で今のテムズ・バリアは2070年ごろに高潮から守りきれなくなるため、新しい防潮堰などの今世紀末の対策を2070年までに動かす計画である（2070年・計画・目標・英国環境庁（EA）・欧州） 得点 0.574 — 機能 disaster-protect, structure-durable, climate-adapt／流れ extreme-weather — `ea-te2100-2070-thames-barrier-replacement`
- [孤立／通し合意] 排出が中程度に抑えられても、世界のサンゴ礁の75%超は2070年より前に毎年の深刻な白化の状態に入る（2070年・モデル予測・国連環境計画（UNEP）・国際） 得点 0.498 — 機能 climate-adapt — `noaa-vanhooidonk2016-2070-coral-annual-severe-bleaching`

## 2080〜2100年: 上位の見通し

- [分岐†] パリ協定の2℃目標が達成される2℃上昇シナリオでは、日本の年平均気温の上昇は21世紀末に20世紀末より約1.4℃にとどまる（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.449 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-2c`
- [分岐†] 追加の緩和策を取らない4℃上昇シナリオでは、日本の年平均気温は21世紀末に20世紀末より約4.5℃上がり、猛暑日は年に約17.5日増える（2100年・モデル予測・文部科学省・気象庁・日本） 得点 1.427 — 機能 climate-adapt, heat-manage, energy-efficiency／流れ climate-warming, extreme-weather — `jma-ccj2025-2100-temperature-4c`
- [合意] 気温上昇を1.5°Cの水準に抑えても、50年に1度の猛暑は8.6倍、10年に1度の大雨は1.5倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.4 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-1-5c`
- [孤立／通し合意] 2100 年には、今は「強い」とされる熱波にさらされる欧州の人が年 1 億人超（1.5℃）から約 3 億人（3℃）に増える（2100年・モデル予測・欧州委員会 共同研究センター（JRC）・欧州） 得点 1.313 — 機能 climate-adapt, heat-manage, disaster-protect／流れ heat-exposure, extreme-weather, climate-warming — `jrc-pesetaiv-2100-heatwave-exposure`
- [分岐†] 中国の年平均気温は21世紀を通じて上がり続け、21世紀末（2081〜2100年）には排出の経路によって地域ごとに約1.3〜6.8℃上がると中国の第4次国家報告は予測する（2100年・モデル予測・生態環境部（MEE）・中国） 得点 1.275 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `cn-nc4-2100-china-warming-by-scenario`
- [分岐†] 排出が非常に多いシナリオ（SSP5-8.5）では、2081〜2100年の気温上昇は4.4°Cに達する（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.263 — 機能 climate-adapt, heat-manage, disaster-protect／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp5-85`
- [合意] 気温上昇が4°Cの水準では、50年に1度の猛暑が39.2倍、10年に1度の干ばつが4.1倍の頻度で起きる（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.257 — 機能 climate-adapt, heat-manage, disaster-protect／流れ extreme-weather, climate-warming — `ipcc-ar6-2100-extremes-at-4c`
- [分岐†] 中間的な排出のシナリオ（SSP2-4.5）では、2081〜2100年の気温上昇は2.7°Cに達し、今世紀中に2°Cを超える可能性が極めて高い（2100年・モデル予測・気候変動に関する政府間パネル（IPCC）・国際） 得点 1.171 — 機能 climate-adapt, heat-manage／流れ climate-warming, extreme-weather — `ipcc-ar6-2100-warming-ssp2-45`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 温室効果ガスの排出が非常に少ない場合でも、世界平均海面水位は2150年までに0.37〜0.86m上がる（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.72 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2150-sea-level-very-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2150年までに0.98〜1.88m上がり、5mに迫る上昇も排除できない（2150年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.691 — 機能 climate-adapt, disaster-protect, structure-durable — `ipcc-ar6-wg1-2150-sea-level-high-emissions`
- [孤立] 高位シナリオでは、世界の平均の海面は2150年に2000年比で12.2フィート（約3.7メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.418 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-high-scenario`
- [孤立] 中位シナリオでは、世界の平均の海面は2150年に2000年比で6.2フィート（約1.9メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.414 — 機能 climate-adapt, disaster-protect, structure-durable — `noaa-slr2022-2150-global-sea-level-intermediate-scenario`
- [孤立] 低位シナリオでも、世界の平均の海面は2150年に2000年比で1.4フィート（約0.4メートル）上がる（2150年・シナリオ・米国海洋大気庁（NOAA）・米国） 得点 0.395 — 機能 climate-adapt, structure-durable — `noaa-slr2022-2150-global-sea-level-low-scenario`
- [孤立] 今後1世紀ほどのうち（2116年ごろ）に人の脳を写した「エム」が現れ、世界経済が数週間ごとに倍になる時代が来る（2116年・推測・Robin Hanson（ジョージ・メイソン大学）、Oxford University Press・米国） 得点 0.159 — 機能 heat-manage — `hanson2016-2116-em-era`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 温室効果ガスの排出が少ない場合でも、世界平均海面水位は2300年までに0.3〜3.1m上がる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.714 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-low-emissions`
- [孤立] 温室効果ガスの排出が非常に多い場合、世界平均海面水位は2300年までに1.7〜6.8m上がり、氷崖の崩壊を考えると最大16mに達しうる（2300年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.61 — 機能 climate-adapt, disaster-protect — `ipcc-ar6-wg1-2300-sea-level-high-emissions`
- [孤立] 海洋の昇温は、温室効果ガスの排出が少ない場合でも少なくとも2300年まで続き、数百年から数千年は元に戻らない（2300年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.59 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar6-wg1-2300-ocean-warming-continues`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 南極のスウェイツ氷河の崩壊はすでに始まっており、最も可能性が高い200〜500年後（2200年代〜2500年代初め）に進む（2364年・モデル予測・ワシントン大学（University of Washington）、Ian Joughin・米国） 得点 0.578 — 機能 climate-adapt — `uw-2364-thwaites-glacier-collapse`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 人口とエネルギー消費の伸びが続けば、600年以内（2600年ごろ）に地球は住めないほど熱くなる（2600年・推測・Stephen Hawking・欧州） 得点 0.178 — 機能 energy-efficiency, heat-manage — `hawking2017-2600-earth-overheating`

## 30世紀（2901〜3000年）: 上位の見通し

- [孤立] 排出された二酸化炭素の約15〜40%は1000年以上（今世紀の排出なら3000年頃以後も）大気中に残り、排出を止めても気温は数世紀高いままになる（3000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 1.046 — 機能 climate-adapt／流れ climate-warming — `ipcc-ar5-wg1-3000-co2-persistence`

## 3000年より先（参考）: 上位の見通し

- [孤立] 人為的な二酸化炭素の排出により次の氷期の始まりは遅れ、累積1000〜1500ギガトン炭素の排出で少なくとも10万年先送りされる（102000年・モデル予測・ポツダム気候影響研究所（PIK）・欧州） 得点 1.026 — 機能 climate-adapt／流れ climate-warming — `pik-102000-next-ice-age-postponed`
- [孤立] 海面は数千年にわたって上がり続け、温暖化を1.5℃に抑えても今後2000年で約2〜3m上昇する（4000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.671 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-commitment-1p5c`
- [孤立] 温暖化が5℃に達すると、世界平均海面水位は今後2000年で19〜22m上昇する（4000年・モデル予測・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.566 — 機能 climate-adapt — `ipcc-ar6-wg1-4000-sea-level-5c-warming`

## 分岐している論点（不確実性。ここが signpost の候補）

- **climate-warming**（21世紀後半（2040〜2100年））: 主流「世界の平均気温は上がり続ける」 — 支持 Carbon Brief, DNV, IPCC, MEE, Met Office, OECD, Shell plc, World Bank, ローマクラブ, 文部科学省・気象庁 ／ 反対 IPCC, Shell plc, ローマクラブ
- **energy-transition**（21世紀後半（2040〜2100年））: 主流「エネルギーの中心が化石燃料から再生可能エネルギーと電化へ移る」 — 支持 CEEW, CNPC ETRI, DCDC, DG ENER, DNV, EC, EIA, ICCSD, IEA, IRENA, MSIT, MTI, NDC, NDRC ERI, NDRC・NEA, NEA, NISTEP, SGERI, 中共中央・国务院, 大韓民国 2050 炭素中立委員会, 経済産業省 ／ 反対 EIA, ExxonMobil, IEA, IEEJ
- **carbon-neutrality**（21世紀後半（2040〜2100年））: 主流「温室効果ガスの排出が実質ゼロに近づく」 — 支持 Bundesregierung, DNV, DfT, EU, FGN, IATA、航空会社の業界団体, ICAO, ICCSD, IEA, IEEJ, IMO, IPCC, ITU-T, JCER, MOTIE, MPA, Microsoft, MoEFCC, NGFS, NISTEP, NYK Line, RITE, RTG, SGI, Shell plc, 中共中央・国务院, 内閣官房・環境省・経済産業省, 環境省 ／ 反対 DNV, EIA, ESPAS, ICCSD, IEA, IMO, JRC, NGFS, RITE, RTE, 国土交通省・国際海運GHGゼロエミッションプロジェクト
- **climate-tipping**（21世紀後半（2040〜2100年））: 主流「気候の転換点（氷床・海洋の循環・永久凍土など）を越える」 — 支持 Flores et al., UCPH ／ 反対 IPCC
- **migration**（21世紀後半（2040〜2100年））: 主流「国境を越える人の移動（気候による移動を含む）が増える」 — 支持 Census Bureau, IEP, ONS, Pew Research Center, World Bank ／ 反対 OECD
- **heavy-industry-decarbonization**（21世紀後半（2040〜2100年））: 主流「鉄鋼・セメント・化学の製造工程が、水素還元・電炉・CCUS（二酸化炭素の回収・利用・貯留）などの低排出の技術へ置き換わる」 — 支持 CAE, CCC, IEA, MOTIE, NDC, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ ／ 反対 IEA, 国際エネルギー機関（IEA）・持続可能な開発のための世界経済人会議（WBCSD）セメント持続可能性イニシアティブ
- **biodiversity-loss**（21世紀後半（2040〜2100年））: 主流「生物多様性の損失が続く」 — 支持 ESPAS, IPBES, UA ／ 反対 EU, IIASA
- **china-trajectory**（21世紀後半（2040〜2100年））: 主流「中国が世界最大級の経済・技術の大国であり続ける」 — 支持 CAE, CAS, ESPAS, RAND Corporation, 中共中央, 中共中央・国务院, 交通运输部等九部门, 国务院 ／ 反対 CASS, RAND Corporation, SASS
- **urbanization**（21世紀後半（2040〜2100年））: 主流「都市に住む人の割合が上がり続ける」 — 支持 ADB, UN DESA, 日立京大ラボ ／ 反対 日立京大ラボ
- **mobility-transformation**（21世紀後半（2040〜2100年））: 主流「人と物の移動が電動化・自動化し、交通の基盤が作り替えられる」 — 支持 BloombergNEF、BNEF, CAE, CALSTART, CEEW, China SAE, DG CLIMA, DG MOVE, Deutsche Post DHL, IEA, MOTIE, MSIT, MTI, NDC, NISTEP, VTPI, カリフォルニア州知事室（Office of the Governor of California）, 中共中央・国务院, 国铁集团 ／ 反対 EUROCONTROL

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年
- **agi**（世界・出現）: 早い 2040年（FHI）〜 遅い 2070年（FHI）、差 30 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 10 | 2 | 0 |
| 中国 | 6 | 0 | 1 |
| 欧州 | 28 | 5 | 2 |
| 日本 | 10 | 0 | 3 |
| 国際 | 23 | 9 | 3 |
| その他 | 3 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 気候の変化に適応する | 単発 | 分岐×単発 35、孤立×単発 16、合意×単発 36 | 合意×単発 |
| 熱を逃がす・管理する | 定着 | 分岐×定着 17、孤立×定着 7、合意×定着 18 | 主戦場（差別化が難しい） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。前提しだいで向きが変わることを出典自身が示している。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
