# 見通しとの突き合わせ: 介護・見守りのロボット

高齢者の移乗・見守りを支えるロボット。人手不足の介護の現場で、介護職員の負担を減らす。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 体の働きを補う（`assist-body`） | 1.0 | 0.82 | 明示、分野:医療機器・診断、語:介護 |
| 人の作業を代わる（`automate-labor`） | 1.0 | 0.73 | 明示、分野:ロボット・自動化、語:ロボット・人手不足 |
| 病気を見つける（`diagnose`） | 0.25 | 1.02 | 分野:医療機器・診断、分野:センサ・計測 |
| 災害から守る（`disaster-protect`） | 0.25 | 0.96 | 分野:センサ・計測 |
| 判断・自律制御する（`decide-autonomy`） | 0.25 | 0.93 | 分野:ロボット・自動化 |
| 病気を治す・防ぐ（`treat-prevent`） | 0.25 | 0.93 | 分野:医療機器・診断 |
| 感知・計測する（`sense-measure`） | 0.25 | 0.7 | 分野:センサ・計測 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `ageing` | 世界的に高齢化が進み、高齢者の割合が上がり続ける | 52 |
| `labor-shortage` | 人口の減少と高齢化により、働き手の不足が長く続く | 8 |

合う見通しは 102 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 27 | 14.1 | 9 | 4 | 14 | 日本12、欧州5、中国4、その他3、米国3 |
| 2050年代 | 28 | 19.43 | 14 | 5 | 9 | 中国6、米国5、国際5、欧州5、日本5、その他2 |
| 2060年代 | 4 | 3.14 | 0 | 0 | 4 | 国際2、米国1、中国1 |
| 2070年代 | 12 | 9.71 | 0 | 0 | 12 | 日本7、欧州3、国際1、中国1 |
| 2080〜2100年 | 23 | 17.92 | 8 | 13 | 2 | 米国9、欧州5、国際5、中国2、日本2 |
| 22世紀（2101〜2200年） | 5 | 2.1 | 0 | 1 | 4 | 米国3、日本1、その他1 |
| 23世紀（2201〜2300年） | 2 | 1.25 | 0 | 1 | 1 | 国際2 |
| 24世紀（2301〜2400年） | 1 | 0.52 | 0 | 0 | 1 | 米国1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、26世紀（2501〜2600年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）、30世紀（2901〜3000年）、3000年より先（参考）

## 2040年代: 上位の見通し

- [孤立] 2040年の日本では介護・ドライバー・建設・販売などの生活維持サービスで、需要の2割以上の働き手が足りなくなる（2040年・モデル予測・リクルートワークス研究所・日本） 得点 1.131 — 機能 assist-body, automate-labor／流れ labor-shortage, ageing — `works-mirai2040-2040-essential-services-shortage`
- [孤立] 日本では2040年に労働供給が需要に対して1100万人余り不足する（2040年・モデル予測・リクルートワークス研究所・日本） 得点 0.967 — 機能 automate-labor, decide-autonomy／流れ labor-shortage — `works-mirai2040-2040-labor-shortage`
- [合意] 韓国政府の長期科学技術戦略は、2045年までに主な5つの障害を補う身体能力拡張技術を開発し、普及率を50%にすることを目標の例に挙げる（2045年・計画・目標・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.779 — 機能 assist-body, automate-labor／流れ ageing, labor-shortage — `innovatekorea2045-2045-body-augmentation-50pct`
- [孤立／通し合意] EU の生産年齢人口は 2040 年に 2023 年より 1,700 万人少なくなり、2050 年までにさらに 1,000 万人減る（2040年・モデル予測・欧州戦略・政策分析システム（ESPAS）・欧州） 得点 0.737 — 機能 automate-labor／流れ ageing — `espas2024-2040-eu-working-age-population-decline`
- [孤立／通し分岐] 移民が少ない場合、米国の人口は2043年に約3億4,600万人でピークを迎え、2100年には約3億1,900万人に減る（2043年・シナリオ・米国勢調査局（Census Bureau）・米国） 得点 0.718 — 機能 automate-labor, assist-body／流れ ageing — `census2023-2043-us-population-low-immigration-peak`
- [孤立／通し合意] 世界の実質GDP成長率は2040年にかけて年率2％程度まで鈍り、日本は0.2％にとどまる（2040年・モデル予測・三菱総合研究所（MRI）・日本） 得点 0.685 — 機能 automate-labor, decide-autonomy — `mri-vision2025-2040-world-growth-2pct`
- [分岐] 日本政府は2040年までに、主要な疾患を予防・克服し100歳まで健康不安なく暮らせる持続可能な医療・介護の仕組みを実現する目標を掲げる（2040年・計画・目標・内閣府（健康・医療戦略推進本部決定）・日本） 得点 0.635 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `moonshot-2040-goal7-health-100`
- [孤立／通し合意] 中国工程院の2040年の総合的な将来像は、製造の意思決定の中心が人から機械へ移り、無人工場が多くの業種に現れ、「機械が人に代わる」ことで超高齢社会に対応する姿を描く（2040年・計画・目標・中国工程院（CAE）・中国） 得点 0.605 — 機能 automate-labor, decide-autonomy／流れ labor-shortage, ageing — `cae-vision2040-2040-unmanned-factories-machine-led`

## 2050年代: 上位の見通し

- [合意／通し分岐] 中国の65歳以上の人口は2050年に約3.95億人となり、高齢者の扶養比率は2019年の約3倍の0.55に上がる（2050年・準確定・北京大学・ランセット 中国の健康な高齢化委員会（PKU-Lancet Commission）・中国） 得点 1.219 — 機能 assist-body, diagnose／流れ ageing — `pku-lancet2022-2050-china-65plus-395-million`
- [合意] 腰痛を抱える人は2020年の6億1,900万人から2050年に8億4,300万人へ36.4%増える（2050年・モデル予測・世界疾病負荷研究 2021 腰痛共同研究者（GBD 2021 Low Back Pain Collaborators）、The Lancet Rheumatology・米国） 得点 1.155 — 機能 assist-body, treat-prevent, automate-labor／流れ ageing — `gbd2021-2050-low-back-pain-843m`
- [合意／通し分岐] 2050年に世界の60歳以上は21億人と2020年の2倍になり、80歳以上は4億2,600万人と3倍になる（2050年・モデル予測・世界保健機関（WHO）・国際） 得点 1.015 — 機能 assist-body, diagnose／流れ ageing — `who-ageing-2050-older-population-double`
- [孤立／通し合意] 人口の高齢化などにより、2025〜2050年の世界の経済成長率は2016〜2018年の平均より1.1ポイント低くなる（2050年・モデル予測・国際通貨基金（IMF）・国際） 得点 1.013 — 機能 automate-labor, assist-body／流れ ageing — `imf-weo2025apr-2050-ageing-cuts-world-growth-1-1pt`
- [合意] 世界の認知症の人は2019年の5,740万人から2050年に1億5,280万人へ約2.7倍に増える（2050年・モデル予測・世界疾病負荷研究 2019 認知症予測共同研究者（GBD 2019 Dementia Forecasting Collaborators）、The Lancet Public Health・米国） 得点 0.991 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `gbd2019-2050-dementia-153m`
- [合意] 脳卒中の死亡は2050年に年970万人へ50%増え、その91%が低・中所得国に集中する（2050年・モデル予測・世界脳卒中機構・Lancet Neurology 委員会（WSO-Lancet Neurology Commission）、The Lancet Neurology・国際） 得点 0.966 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `wso-lancetneurol2023-2050-stroke-deaths-9-7m`
- [合意] パーキンソン病の人は2050年に世界で2,520万人へ倍以上に増え、年齢調整の有病率も55%上がる（2050年・モデル予測・Su ほか（首都医科大学 北京天壇医院）、BMJ・中国） 得点 0.924 — 機能 treat-prevent, diagnose, assist-body／流れ ageing — `su-bmj2025-2050-parkinsons-25m`
- [合意／通し分岐] 中国は今世紀中葉（2050年）までに、社会主義現代化強国にふさわしい人口高齢化への対応の制度を成熟・完備させることを目指す（2050年・計画・目標・中国共産党中央委員会・国務院（中共中央・国务院）・中国） 得点 0.92 — 機能 assist-body, automate-labor／流れ ageing — `cn-ageing-plan-2050-mature-response-system`

## 2060年代: 上位の見通し

- [孤立／通し分岐] 世界人口は2064年に約97億人でピークを迎え、2100年には約88億人に減る（2064年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.189 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2020-2064-world-population-peak`
- [孤立／通し分岐] 中国の人口は減少が止まらず、2065年に約11.7億人まで減り、今世紀半ばまでに働き手は最大2億人減る（2065年・モデル予測・中国社会科学院（CASS）・中国） 得点 0.889 — 機能 automate-labor, assist-body／流れ ageing — `cass2019-2065-china-population-1p17-billion`
- [孤立／通し分岐] インドの人口は2060年代前半に約17億人で頂点を迎え、2100年には15億500万人に減る（2062年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 0.641 — 機能 assist-body／流れ ageing — `un-wpp2024-2062-india-population-peak`
- [孤立／通し合意] OECD 加盟国と G20 を合わせた経済の成長率は、2060年までに約3%から約1.5%へ半減する（2060年・モデル予測・経済協力開発機構（OECD）・国際） 得点 0.417 — 機能 automate-labor — `oecd-longgame2021-2060-oecd-g20-growth-halves`

## 2070年代: 上位の見通し

- [孤立／通し分岐] 日本の高齢化率は2070年に38.7%まで上がり、65歳以上人口は2043年に3,953万人で頂点を迎える（2070年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 1.271 — 機能 assist-body, automate-labor／流れ ageing — `ipss2023-2070-ageing-rate`
- [孤立／通し分岐] 2070年代後半に世界の65歳以上は22億人となり、18歳未満の子どもの数を上回る（2078年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.123 — 機能 assist-body, automate-labor／流れ ageing — `un-wpp2024-2078-older-persons-outnumber-children`
- [孤立／通し分岐] 中国では2077年に65歳以上の人口が生産年齢人口を上回る（2077年・モデル予測・上海社会科学院（SASS）・中国） 得点 1.096 — 機能 assist-body, automate-labor／流れ ageing — `sass2024-2077-china-elderly-outnumber-working-age`
- [孤立／通し合意] 家庭用ヒューマノイドロボットは2075〜2080年ごろに日本の全世帯の約半分に行き渡り、国内の稼働台数は約2400万台になる（2075年・モデル予測・三菱総合研究所（MRI）・日本） 得点 1.047 — 機能 automate-labor, assist-body, decide-autonomy — `mri-humanoid2026-2075-household-humanoid-half`
- [孤立] EU の高齢化関連の公的支出は 2022 年の GDP 比 24.4% から 2070 年に 25.6% へ増え、増加の大半は 2045 年までに起きる（2070年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）と経済政策委員会（EPC）・欧州） 得点 0.815 — 機能 assist-body, diagnose／流れ ageing — `ec-ageingreport2024-2070-age-related-spending`
- [孤立／通し分岐] 日本の平均寿命は2070年に男性85.89年・女性91.94年まで延びる（2070年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.815 — 機能 diagnose, assist-body／流れ ageing — `ipss2023-2070-life-expectancy`
- [孤立／通し分岐] EU の出生時の平均寿命は 2070 年に男性 86.1 歳、女性 90.4 歳へ延びる（2070年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）と経済政策委員会（EPC）・欧州） 得点 0.814 — 機能 treat-prevent, assist-body／流れ ageing — `ec-ageingreport2024-2070-life-expectancy`
- [孤立／通し合意] 日本の総人口は2070年に8,700万人へ減り、2056年に1億人を下回る（2070年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.72 — 機能 automate-labor／流れ ageing — `ipss2023-2070-japan-population`

## 2080〜2100年: 上位の見通し

- [分岐] EU の老年人口指数は 2025 年の 34.4% から 2100 年に 61.9% へ上がり、65 歳以上が人口の 3 分の 1 になる（2100年・モデル予測・欧州連合統計局（Eurostat）・欧州） 得点 1.213 — 機能 assist-body, automate-labor／流れ ageing — `eurostat-europop2025-2100-old-age-dependency`
- [分岐] 世界人口は2080年代半ばに約103億人でピークを迎え、2100年には102億人に減る（2084年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.072 — 機能 automate-labor, assist-body — `un-wpp2024-2084-world-population-peak`
- [分岐] 米国のメディケア（高齢者医療保険）の支出はGDP比で2024年の3.8%から2049年に6.2%へ上がり、今世紀の終わりの25年は約6.7%で横ばいになる（2099年・モデル予測・メディケア信託基金理事会（Medicare Trustees）・米国） 得点 1.066 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `medicare-tr2025-2099-medicare-cost-share-gdp`
- [合意] 中国の人口は2100年に6億3,300万人まで減り、2024年の半分以下になる（2100年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.046 — 機能 automate-labor, assist-body／流れ ageing — `un-wpp2024-2100-china-population`
- [分岐] 中国の人口減少が速まるため、世界人口のピークは1年早まって2083年になる（2083年・モデル予測・上海社会科学院（SASS）・中国） 得点 1.039 — 機能 automate-labor, assist-body — `sass2024-2083-world-population-peak`
- [分岐] 2100年には204の国と地域のうち198で出生率が人口置換水準を下回り、世界の合計特殊出生率は1.59になる（2100年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.038 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2024-2100-fertility-below-replacement`
- [分岐] 世界人口は2080年に約101億3,000万人で頂点を迎え、2100年には約98億8,000万人へゆるやかに減る（ウィトゲンシュタイン・センター 2023年版の最も確からしいシナリオ）（2080年・モデル予測・国際応用システム分析研究所（IIASA）・ウィトゲンシュタイン人口・世界人的資本センター（WIC）・欧州） 得点 1.005 — 機能 automate-labor, assist-body／流れ ageing — `iiasa-wic2023-2080-world-population-peak`
- [分岐] 米国の65歳以上の割合は2100年に29.1%、年齢の中央値は47.9歳に上がる（2100年・モデル予測・米国勢調査局（Census Bureau）・米国） 得点 0.982 — 機能 assist-body, diagnose／流れ ageing — `census2023-2100-us-ageing-65plus-share`

## 22世紀（2101〜2200年）: 上位の見通し

- [分岐] 日本の総人口は2120年に4,973万人と、2020年の4割ほどに減る（長期参考推計）（2120年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.704 — 機能 automate-labor／流れ ageing — `ipss2023-2120-long-range`
- [孤立] 出生率の人口置換水準への回復が2125年に始まれば世界人口は約80億人で落ち着くが、2175年まで遅れると20億〜40億人になる（2125年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.638 — 機能 assist-body, automate-labor／流れ ageing — `spears-pwi2023-2125-fertility-rebound-stationary-population`
- [孤立] AI 研究者の集計では、人のすべての職業が機械で完全に代われるようになる確率は2116年に50%に達する（2116年・専門家予測・AI Impacts（Katja Grace ほか）・米国） 得点 0.5 — 機能 automate-labor, decide-autonomy — `aiimpacts2024-2116-full-automation-of-labor`
- [孤立] 原子力発電所の廃炉に関わる世界の市場は、2110年までに約440兆ウォン（約4,000億ドル）に達すると韓国の政府戦略は見込む（2110年・推測・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.146 — 機能 automate-labor — `innovatekorea2045-2110-nuclear-decommissioning-market`
- [孤立] 今後1世紀ほどのうち（2116年ごろ）に人の脳を写した「エム」が現れ、世界経済が数週間ごとに倍になる時代が来る（2116年・推測・Robin Hanson（ジョージ・メイソン大学）、Oxford University Press・米国） 得点 0.111 — 機能 automate-labor — `hanson2016-2116-em-era`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 2300年に世界の平均寿命は95歳を超え、日本は106歳を超える（2300年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 0.722 — 機能 assist-body／流れ ageing — `un-pop2300-2300-life-expectancy`
- [分岐] 出生率が2人の水準を4分の1人下回り続けると、世界人口は2300年に23億人まで減る（国連の超長期推計・低位シナリオ）（2300年・シナリオ・国連経済社会局 人口部（UN DESA）・国際） 得点 0.528 — 機能 automate-labor, assist-body — `un-pop2300-2300-low`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 世界の出生率が東アジア並みの1.2に収束すれば、世界人口は2340年に10億人を下回り、2380年には5億人に半減する（2340年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.518 — 機能 automate-labor, assist-body — `spears-pwi2023-2340-world-population-below-1-billion`

## 分岐している論点（不確実性。ここが signpost の候補）

- **ageing**（21世紀後半（2040〜2100年））: 主流「世界的に高齢化が進み、高齢者の割合が上がり続ける」 — 支持 Census Bureau, Eurostat, Medicare Trustees, PKU-Lancet Commission, UN DESA, WHO, 中共中央・国务院, 社人研 ／ 反対 人口戦略会議
- **population-peak**（21世紀後半（2040〜2100年））: 主流「世界と多くの国の人口は今世紀中にピークに達し、その後は減少に転じる」 — 支持 Census Bureau, IHME, SASS, UN DESA, WIC, ローマクラブ ／ 反対 Census Bureau, IHME, Patrick Gerland（国連人口部）・Adrian E. Raftery（ワシントン大学）ほか
- **china-trajectory**（21世紀後半（2040〜2100年））: 主流「中国が世界最大級の経済・技術の大国であり続ける」 — 支持 CAE, CAS, ESPAS, RAND Corporation, 中共中央, 中共中央・国务院, 交通运输部等九部门, 国务院 ／ 反対 CASS, RAND Corporation, SASS
- **health-longevity**（21世紀後半（2040〜2100年））: 主流「平均寿命と健康寿命が延び続ける」 — 支持 EPC, MRI, 世界疾病負荷研究 2021 予測共同研究者（GBD 2021 Forecasting Collaborators）、The Lancet, 中共中央・国务院, 健康・医療戦略推進本部決定, 社人研 ／ 反対 Foreman ほか（保健指標評価研究所（IHME））、The Lancet
- **radical-life-extension**（21世紀後半（2040〜2100年））: 主流「寿命が大きく延び、多くの人が 100 歳を超えて生きるようになる」 — 支持 Kaare Christensen・James W. Vaupel ほか（南デンマーク大学・マックス・プランク人口研究所ほか）、The Lancet ／ 反対 S. Jay Olshansky（イリノイ大学シカゴ校）ほか
- **population-decline-developed**（22世紀（2101〜2200年））: 主流「東アジア・欧州などで人口が大きく減る」 — 支持 社人研 ／ 反対 社人研
- **transport-demand-growth**（21世紀後半（2040〜2100年））: 主流「旅客と貨物の移動の量は今世紀半ばまで増え続ける」 — 支持 Airbus, Boeing, COMAC, Deutsche Post DHL, EUROCONTROL, FHWA, IATA、航空会社の業界団体, IEA, MPA, 国連アジア太平洋経済社会委員会（ESCAP）事務局 ／ 反対 Deutsche Post DHL, 味水佑毅
- **china-overtakes-us**（21世紀後半（2040〜2100年））: 主流「中国の経済規模（実質 GDP）が今世紀中に米国を上回る」 — 支持 DCDC, Goldman Sachs, IHME, MRI, 北京大学 新構造経済学研究院 ／ 反対 George Friedman, JCER
- **population-peak**（23世紀（2201〜2300年））: 主流「世界と多くの国の人口は今世紀中にピークに達し、その後は減少に転じる」 — 支持 UN DESA ／ 反対 UN DESA
- **agi**（21世紀後半（2040〜2100年））: 主流「人と同等以上の汎用的な知能を持つ AI が実現する」 — 支持 JCER, Katja Grace ほか, Rodney Brooks（マサチューセッツ工科大学（MIT）名誉教授、ロボット研究者）, Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）） ／ 反対 Oren Etzioni（アレン人工知能研究所（AI2））、MIT Technology Review 掲載

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **carbon-neutrality**（世界・到達）: 早い 2045年（IEA）〜 遅い 2080年（Shell plc）、差 35 年
- **population-peak**（世界・頂点）: 早い 2050年（ローマクラブ）〜 遅い 2084年（UN DESA）、差 34 年
- **agi**（世界・出現）: 早い 2040年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））〜 遅い 2070年（Vincent C. Müller・Nick Bostrom（オックスフォード大学 人類の未来研究所（FHI）））、差 30 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 15 | 1 | 2 |
| 中国 | 10 | 3 | 1 |
| 欧州 | 18 | 0 | 0 |
| 日本 | 23 | 2 | 1 |
| 国際 | 12 | 0 | 1 |
| その他 | 5 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 人の作業を代わる | 定着 | 分岐×定着 28、合意×定着 32、孤立×定着 11 | 主戦場（差別化が難しい） |
| 体の働きを補う | 単発 | 分岐×単発 28、合意×単発 23、孤立×単発 6 | 分岐×単発 |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
