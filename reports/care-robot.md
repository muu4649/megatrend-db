# 見通しとの突き合わせ: 介護・見守りのロボット

高齢者の移乗・見守りを支えるロボット。人手不足の介護の現場で、介護職員の負担を減らす。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 体の働きを補う（`assist-body`） | 1.0 | 0.77 | 明示、分野:医療機器・診断、語:介護 |
| 人の作業を代わる（`automate-labor`） | 1.0 | 0.67 | 明示、分野:ロボット・自動化、語:ロボット・人手不足 |
| 病気を見つける（`diagnose`） | 0.25 | 1.0 | 分野:医療機器・診断、分野:センサ・計測 |
| 災害から守る（`disaster-protect`） | 0.25 | 0.98 | 分野:センサ・計測 |
| 判断・自律制御する（`decide-autonomy`） | 0.25 | 0.96 | 分野:ロボット・自動化 |
| 病気を治す・防ぐ（`treat-prevent`） | 0.25 | 0.91 | 分野:医療機器・診断 |
| 感知・計測する（`sense-measure`） | 0.25 | 0.68 | 分野:センサ・計測 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `ageing` | 世界的に高齢化が進み、高齢者の割合が上がり続ける | 78 |
| `labor-shortage` | 人口の減少と高齢化により、働き手の不足が長く続く | 17 |
| `single-person-households` | 一人で暮らす人と小さな世帯が増え、世帯の人数は減り続ける | 1 |
| `health-spending-growth` | 高齢化と医療の高度化により、医療・介護の費用が経済の伸びを上回って増える | 1 |

合う見通しは 135 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 35 | 23.13 | 14 | 10 | 11 | 日本14、欧州12、その他4、米国3、中国2 |
| 2050年代 | 30 | 20.88 | 14 | 3 | 13 | 米国7、国際5、欧州5、日本5、中国4、その他4 |
| 2060年代 | 19 | 14.26 | 6 | 1 | 12 | 日本9、米国5、欧州3、中国1、国際1 |
| 2070年代 | 25 | 20.21 | 11 | 9 | 5 | 日本7、その他7、欧州6、中国4、国際1 |
| 2080〜2100年 | 20 | 15.62 | 6 | 13 | 1 | 米国9、欧州4、国際4、中国2、日本1 |
| 22世紀（2101〜2200年） | 3 | 1.76 | 0 | 1 | 2 | 米国2、日本1 |
| 23世紀（2201〜2300年） | 2 | 1.2 | 0 | 1 | 1 | 国際2 |
| 24世紀（2301〜2400年） | 1 | 0.49 | 0 | 0 | 1 | 米国1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、26世紀（2501〜2600年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）、30世紀（2901〜3000年）、3000年より先（参考）

## 2040年代: 上位の見通し

- [孤立／通し分岐] 日本の 65 歳以上の人口は 2043 年に 3,953 万人で頂点を迎えて減りはじめるが、高齢化率はその後も上がり続ける（2043年・モデル予測・内閣府（CAO）・日本） 得点 1.149 — 機能 assist-body, automate-labor／流れ ageing — `cao-kourei2025-2043-japan-65plus-peak`
- [孤立／通し分岐] EU では 2045 年までに、65 歳以上の人 1 人に対する 20〜64 歳の人が 2 人を下回る（2045年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）・欧州） 得点 1.149 — 機能 assist-body, automate-labor／流れ ageing, labor-shortage — `ec-ar2024-2045-eu-fewer-than-two-workers-per-older-person`
- [合意／通し分岐] フランスの人口は 2044 年に 6,930 万人でピークを迎え、その後は減りに転じる（2044年・モデル予測・フランス国立統計経済研究所（INSEE）・欧州） 得点 1.122 — 機能 assist-body, automate-labor／流れ ageing — `insee-proj2021-2044-france-population-peak`
- [分岐] 2040年の日本では介護・ドライバー・建設・販売などの生活維持サービスで、需要の2割以上の働き手が足りなくなる（2040年・モデル予測・リクルートワークス研究所・日本） 得点 1.09 — 機能 assist-body, automate-labor／流れ labor-shortage, ageing — `works-mirai2040-2040-essential-services-shortage`
- [孤立／通し分岐] 英国では 2049 年までの 25 年間に死亡が出生を 250 万人上回り、人口の増加は国外からの純移入だけが支える（2049年・モデル予測・英国国家統計局（ONS）・欧州） 得点 0.999 — 機能 assist-body, automate-labor／流れ ageing — `ons-npp2024-2049-uk-growth-only-from-migration`
- [分岐†] 日本の社会保障給付費は 2040 年度に GDP の 23.8〜24.0%（188〜190 兆円）へ上がり、公費の負担は GDP 比で約 2 ポイント増える（2040年・モデル予測・厚生労働省（MHLW）・日本） 得点 0.99 — 機能 automate-labor, assist-body／流れ ageing — `mhlw-ss2040-2040-japan-social-security-24pct-gdp`
- [合意／通し分岐†] 韓国の総人口は 2041 年に約 4,985 万人と 5,000 万人を割り、2072 年には 3,622 万人まで減る（2041年・モデル予測・韓国統計庁（KOSTAT）・その他） 得点 0.982 — 機能 automate-labor, assist-body／流れ ageing — `kostat-proj2023-2041-korea-population-below-50m`
- [分岐†] EU の高齢化に伴う公的支出（年金・医療・介護・教育）は 2045 年までに GDP 比で 1.0 ポイント増え、2070 年までの増加の大半がこの時期に起きる（2045年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）・欧州） 得点 0.965 — 機能 assist-body, automate-labor／流れ ageing — `ec-ar2024-2045-eu-ageing-costs-rise`

## 2050年代: 上位の見通し

- [合意／通し分岐] 中国の65歳以上の人口は2050年に約3.95億人となり、高齢者の扶養比率は2019年の約3倍の0.55に上がる（2050年・準確定・北京大学・ランセット 中国の健康な高齢化委員会（PKU-Lancet Commission）・中国） 得点 1.19 — 機能 assist-body, diagnose／流れ ageing — `pku-lancet2022-2050-china-65plus-395-million`
- [孤立／通し分岐] 世界の合計特殊出生率は2050年に1.83まで下がり、人口を保てる水準を上回る国・地域は49（24%）だけになる（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.13 — 機能 automate-labor, assist-body／流れ ageing — `gbd2021fert-2050-global-tfr-1-83`
- [合意] 腰痛を抱える人は2020年の6億1,900万人から2050年に8億4,300万人へ36.4%増える（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.105 — 機能 assist-body, treat-prevent, automate-labor／流れ ageing — `gbd2021-2050-low-back-pain-843m`
- [合意／通し分岐] 2050年に世界の60歳以上は21億人と2020年の2倍になり、80歳以上は4億2,600万人と3倍になる（2050年・モデル予測・世界保健機関（WHO）・国際） 得点 0.992 — 機能 assist-body, diagnose／流れ ageing — `who-ageing-2050-older-population-double`
- [合意] 世界の認知症の人は2019年の5,740万人から2050年に1億5,280万人へ約2.7倍に増える（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 0.965 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `gbd2019-2050-dementia-153m`
- [孤立／通し合意] 人口の高齢化などにより、2025〜2050年の世界の経済成長率は2016〜2018年の平均より1.1ポイント低くなる（2050年・モデル予測・国際通貨基金（IMF）・国際） 得点 0.965 — 機能 automate-labor, assist-body／流れ ageing — `imf-weo2025apr-2050-ageing-cuts-world-growth-1-1pt`
- [合意] 脳卒中の死亡は2050年に年970万人へ50%増え、その91%が低・中所得国に集中する（2050年・モデル予測・世界脳卒中機構・Lancet Neurology 委員会（WSO-Lancet Neurology Commission）、The Lancet Neurology・国際） 得点 0.94 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `wso-lancetneurol2023-2050-stroke-deaths-9-7m`
- [合意] パーキンソン病の人は2050年に世界で2,520万人へ倍以上に増え、年齢調整の有病率も55%上がる（2050年・モデル予測・Su ほか（首都医科大学 北京天壇医院）、BMJ・中国） 得点 0.899 — 機能 treat-prevent, diagnose, assist-body／流れ ageing — `su-bmj2025-2050-parkinsons-25m`

## 2060年代: 上位の見通し

- [合意／通し分岐] 米国の65歳以上は2016年の4,920万人から2060年に9,470万人へほぼ倍増して人口の23%を占め、2034年には高齢者が子どもを上回る（2060年・モデル予測・国勢調査局（Census Bureau）・米国） 得点 1.307 — 機能 assist-body, automate-labor, diagnose／流れ ageing — `census-turningpoints2020-2060-us-65plus-95-million`
- [合意／通し分岐] 英国の65歳以上の人口は2066年に2,040万人と人口の26%になり、85歳以上は510万人と3倍に増える（2066年・モデル予測・英国国家統計局（ONS）・欧州） 得点 1.174 — 機能 assist-body, automate-labor／流れ ageing — `ons-livinglonger2018-2066-uk-65plus-26pct`
- [合意／通し分岐] 日本の高齢化率は2065年に38.4%となり、65歳以上の人数が減り始めても割合は上がり続ける（2065年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 1.157 — 機能 assist-body, automate-labor／流れ ageing — `ipss2023-2065-ageing-rate-38pct`
- [孤立／通し分岐] 世界人口は2064年に約97億人でピークを迎え、2100年には約88億人に減る（2064年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.13 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2020-2064-world-population-peak`
- [合意] 日本の認知症の高齢者は2060年に645.1万人（有病率17.7%）に増え、軽度認知障害の632.2万人と合わせて約1,277万人になる（2060年・モデル予測・厚生労働省（MHLW）・日本） 得点 0.982 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `mhlw-dementia2024-2060-dementia-mci-12-million`
- [合意] 米国のアルツハイマー病と関連する認知症の人は2060年に1,390万人と、2014年の約500万人から約2.8倍に増える（2060年・モデル予測・疾病対策センター（CDC）・米国） 得点 0.974 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `cdc-adrd2018-2060-us-dementia-13p9-million`
- [孤立／通し分岐] ドイツで働ける人の数（労働力の潜在的な供給）は、移民と女性・高齢者の就業の伸びを見込んでも2060年に3,830万人と、2020年の4,742万人から約900万人減る（2060年・モデル予測・労働市場・職業研究所（IAB）・欧州） 得点 0.872 — 機能 automate-labor／流れ labor-shortage — `iab-kb2021-2060-germany-labour-force-38-million`
- [孤立／通し分岐] 日本の15〜64歳人口は2065年に4,809万人と2020年の約64%に減り、減少を和らげる主な要因は外国人の流入になる（2065年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.864 — 機能 automate-labor／流れ labor-shortage, ageing — `ipss2023-2065-working-age-population-48-million`

## 2070年代: 上位の見通し

- [合意／通し分岐] 日本の高齢化率は2070年に38.7%まで上がり、65歳以上人口は2043年に3,953万人で頂点を迎える（2070年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 1.224 — 機能 assist-body, automate-labor／流れ ageing — `ipss2023-2070-ageing-rate`
- [合意／通し分岐] 韓国の65歳以上の割合は2072年に47.7%となり、働く年齢の人口は全体の半分を下回る（2072年・モデル予測・韓国 統計庁（KOSTAT）・その他） 得点 1.199 — 機能 assist-body, automate-labor／流れ ageing, labor-shortage — `kostat-popproj2023-2072-korea-elderly-share`
- [合意／通し分岐] 中国の65歳以上の割合は2070年に中位で41.3%となり、働く年齢の人1人がほぼ1人を支える（2070年・モデル予測・北京大学（PKU）・中国） 得点 1.187 — 機能 assist-body, automate-labor, sense-measure／流れ ageing, labor-shortage — `pku-qiao2024-2070-china-ageing-dependency`
- [合意／通し分岐] 移民で人口が増えても、オーストラリアの65歳以上の割合は2071年に25〜27%へ上がり、85歳以上は2.5〜3倍の割合になる（2071年・モデル予測・オーストラリア統計局（ABS）・その他） 得点 1.157 — 機能 assist-body, automate-labor／流れ ageing — `abs-popproj2023-2071-australia-ageing`
- [合意／通し分岐] 2070年代後半に世界の65歳以上は22億人となり、18歳未満の子どもの数を上回る（2078年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.082 — 機能 assist-body, automate-labor／流れ ageing — `un-wpp2024-2078-older-persons-outnumber-children`
- [孤立／通し分岐] 中国では2077年に65歳以上の人口が生産年齢人口を上回る（2077年・モデル予測・上海社会科学院（SASS）・中国） 得点 1.049 — 機能 assist-body, automate-labor／流れ ageing — `sass2024-2077-china-elderly-outnumber-working-age`
- [孤立／通し合意] 家庭用ヒューマノイドロボットは2075〜2080年ごろに日本の全世帯の約半分に行き渡り、国内の稼働台数は約2400万台になる（2075年・モデル予測・三菱総合研究所（MRI）・日本） 得点 1.002 — 機能 automate-labor, assist-body, decide-autonomy — `mri-humanoid2026-2075-household-humanoid-half`
- [分岐†] フランスの人口は2044年の6,930万人を頂点に減り始め、2070年に6,810万人となる（2070年・モデル予測・フランス国立統計経済研究所（INSEE）・欧州） 得点 0.974 — 機能 assist-body, automate-labor／流れ ageing — `insee-proj2021-2070-france-population-after-peak`

## 2080〜2100年: 上位の見通し

- [分岐] EU の老年人口指数は 2025 年の 34.4% から 2100 年に 61.9% へ上がり、65 歳以上が人口の 3 分の 1 になる（2100年・モデル予測・欧州連合統計局（Eurostat）・欧州） 得点 1.165 — 機能 assist-body, automate-labor／流れ ageing — `eurostat-europop2025-2100-old-age-dependency`
- [分岐] 米国のメディケア（高齢者医療保険）の支出はGDP比で2024年の3.8%から2049年に6.2%へ上がり、今世紀の終わりの25年は約6.7%で横ばいになる（2099年・モデル予測・メディケア信託基金理事会（Medicare Trustees）・米国） 得点 1.04 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `medicare-tr2025-2099-medicare-cost-share-gdp`
- [分岐] 世界人口は2080年代半ばに約103億人でピークを迎え、2100年には102億人に減る（2084年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.014 — 機能 automate-labor, assist-body — `un-wpp2024-2084-world-population-peak`
- [合意／通し分岐†] 中国の人口は2100年に6億3,300万人まで減り、2024年の半分以下になる（2100年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 0.999 — 機能 automate-labor, assist-body／流れ ageing — `un-wpp2024-2100-china-population`
- [分岐] 2100年には204の国と地域のうち198で出生率が人口置換水準を下回り、世界の合計特殊出生率は1.59になる（2100年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 0.99 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2024-2100-fertility-below-replacement`
- [分岐] 中国の人口減少が速まるため、世界人口のピークは1年早まって2083年になる（2083年・モデル予測・上海社会科学院（SASS）・中国） 得点 0.98 — 機能 automate-labor, assist-body — `sass2024-2083-world-population-peak`
- [分岐] 米国の65歳以上の割合は2100年に29.1%、年齢の中央値は47.9歳に上がる（2100年・モデル予測・米国勢調査局（Census Bureau）・米国） 得点 0.958 — 機能 assist-body, diagnose／流れ ageing — `census2023-2100-us-ageing-65plus-share`
- [分岐] 世界人口は2080年に約101億3,000万人で頂点を迎え、2100年には約98億8,000万人へゆるやかに減る（ウィトゲンシュタイン・センター 2023年版の最も確からしいシナリオ）（2080年・モデル予測・国際応用システム分析研究所（IIASA）・ウィトゲンシュタイン人口・世界人的資本センター（WIC）・欧州） 得点 0.957 — 機能 automate-labor, assist-body／流れ ageing — `iiasa-wic2023-2080-world-population-peak`

## 22世紀（2101〜2200年）: 上位の見通し

- [分岐†] 日本の総人口は2120年に4,973万人と、2020年の4割ほどに減る（長期参考推計）（2120年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.672 — 機能 automate-labor／流れ ageing — `ipss2023-2120-long-range`
- [孤立] 出生率の人口置換水準への回復が2125年に始まれば世界人口は約80億人で落ち着くが、2175年まで遅れると20億〜40億人になる（2125年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.609 — 機能 assist-body, automate-labor／流れ ageing — `spears-pwi2023-2125-fertility-rebound-stationary-population`
- [孤立] AI 研究者の集計では、人のすべての職業が機械で完全に代われるようになる確率は2116年に50%に達する（2116年・専門家予測・AI インパクツ（AI Impacts）・米国） 得点 0.482 — 機能 automate-labor, decide-autonomy — `aiimpacts2024-2116-full-automation-of-labor`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 2300年に世界の平均寿命は95歳を超え、日本は106歳を超える（2300年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 0.7 — 機能 assist-body／流れ ageing — `un-pop2300-2300-life-expectancy`
- [分岐†] 出生率が2人の水準を4分の1人下回り続けると、世界人口は2300年に23億人まで減る（国連の超長期推計・低位シナリオ）（2300年・シナリオ・国連経済社会局 人口部（UN DESA）・国際） 得点 0.499 — 機能 automate-labor, assist-body — `un-pop2300-2300-low`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 世界の出生率が東アジア並みの1.2に収束すれば、世界人口は2340年に10億人を下回り、2380年には5億人に半減する（2340年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.489 — 機能 automate-labor, assist-body — `spears-pwi2023-2340-world-population-below-1-billion`

## 分岐している論点（不確実性。ここが signpost の候補）

- **ageing**（21世紀後半（2040〜2100年））: 主流「世界的に高齢化が進み、高齢者の割合が上がり続ける」 — 支持 ABS, CAO, Census Bureau, DG ECFIN, Eurostat, IBGE, KOSTAT, Medicare Trustees, ONS, PKU, PKU-Lancet Commission, UN DESA, WHO, 中共中央・国务院, 社人研 ／ 反対 人口戦略会議
- **population-peak**（21世紀後半（2040〜2100年））: 主流「世界と多くの国の人口は今世紀中にピークに達し、その後は減少に転じる」 — 支持 ABS, Census Bureau, Earth4All, IBGE, IHME, INSEE, SASS, UN DESA, WIC, ローマクラブ ／ 反対 ABS, Census Bureau, IHME, INSEE, Patrick Gerland（国連人口部）・Adrian E. Raftery（ワシントン大学）ほか
- **labor-shortage**（21世紀後半（2040〜2100年））: 主流「人口の減少と高齢化により、働き手の不足が長く続く」 — 支持 Destatis, IAB, リクルートワークス研究所, 味水佑毅, 社人研 ／ 反対 METI
- **china-trajectory**（21世紀後半（2040〜2100年））: 主流「中国が世界最大級の経済・技術の大国であり続ける」 — 支持 CAE, CAS, ESPAS, RAND Corporation, 中共中央, 中共中央・国务院, 交通运输部等九部门, 国务院 ／ 反対 CASS, RAND Corporation, SASS
- **migration**（21世紀後半（2040〜2100年））: 主流「国境を越える人の移動（気候による移動を含む）が増える」 — 支持 Census Bureau, IEP, ONS, Pew Research Center, World Bank ／ 反対 OECD
- **population-decline-developed**（21世紀後半（2040〜2100年））: 主流「東アジア・欧州などで人口が大きく減る」 — 支持 Census Bureau, Destatis, ESPAS, Eurostat, IHME, IIASA, ISTAT, JCER, KOSTAT, PKU, UN DESA, 人口戦略会議, 国务院, 国土交通省 国土審議会計画推進部会 国土の長期展望専門委員会, 社人研 ／ 反対 Destatis
- **debt**（21世紀後半（2040〜2100年））: 主流「政府の債務が増え、財政の制約が強まる」 — 支持 BMF, CAO, DG ECFIN, GAO, MHLW, NABO, Treasury ／ 反対 DG ECFIN
- **health-longevity**（21世紀後半（2040〜2100年））: 主流「平均寿命と健康寿命が延び続ける」 — 支持 Census Bureau, DG ECFIN, IBGE, IHME, KOSTAT, MRI, PKU, 中共中央・国务院, 健康・医療戦略推進本部決定, 社人研 ／ 反対 IHME
- **radical-life-extension**（21世紀後半（2040〜2100年））: 主流「寿命が大きく延び、多くの人が 100 歳を超えて生きるようになる」 — 支持 Kaare Christensen・James W. Vaupel ほか（南デンマーク大学・マックス・プランク人口研究所ほか） ／ 反対 S. Jay Olshansky（イリノイ大学シカゴ校）ほか
- **population-decline-developed**（22世紀（2101〜2200年））: 主流「東アジア・欧州などで人口が大きく減る」 — 支持 社人研 ／ 反対 社人研

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **population-peak**（世界・頂点）: 早い 2040年（Earth4All）〜 遅い 2084年（UN DESA）、差 44 年
- **agi**（世界・出現）: 早い 2040年（FHI）〜 遅い 2070年（FHI）、差 30 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 21 | 1 | 2 |
| 中国 | 10 | 3 | 0 |
| 欧州 | 28 | 0 | 2 |
| 日本 | 32 | 3 | 1 |
| 国際 | 9 | 1 | 1 |
| その他 | 14 | 0 | 1 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 人の作業を代わる | 定着 | 分岐×定着 69、合意×定着 16、孤立×定着 7 | 先行投資（見方は割れているが、技術は既に一方へ賭けている） |
| 体の働きを補う | 単発 | 分岐×単発 56、合意×単発 25、孤立×単発 6 | 分岐×単発 |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。前提しだいで向きが変わることを出典自身が示している。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
