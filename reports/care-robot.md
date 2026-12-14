# 見通しとの突き合わせ: 介護・見守りのロボット

高齢者の移乗・見守りを支えるロボット。人手不足の介護の現場で、介護職員の負担を減らす。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 体の働きを補う（`assist-body`） | 1.0 | 0.8 | 明示、分野:医療機器・診断、語:介護 |
| 人の作業を代わる（`automate-labor`） | 1.0 | 0.68 | 明示、分野:ロボット・自動化、語:ロボット・人手不足 |
| 病気を見つける（`diagnose`） | 0.25 | 1.03 | 分野:医療機器・診断、分野:センサ・計測 |
| 災害から守る（`disaster-protect`） | 0.25 | 1.03 | 分野:センサ・計測 |
| 病気を治す・防ぐ（`treat-prevent`） | 0.25 | 0.95 | 分野:医療機器・診断 |
| 判断・自律制御する（`decide-autonomy`） | 0.25 | 0.91 | 分野:ロボット・自動化 |
| 感知・計測する（`sense-measure`） | 0.25 | 0.64 | 分野:センサ・計測 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `ageing` | 世界的に高齢化が進み、高齢者の割合が上がり続ける | 90 |
| `labor-shortage` | 人口の減少と高齢化により、働き手の不足が長く続く | 19 |
| `single-person-households` | 一人で暮らす人と小さな世帯が増え、世帯の人数は減り続ける | 2 |
| `health-spending-growth` | 高齢化と医療の高度化により、医療・介護の費用が経済の伸びを上回って増える | 7 |

合う見通しは 157 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 行き先（メインのメガトレンド）

合う見通しの最初の流れの見出しが、どのメインの部品（構成）か関連かを数えた。部品がそろう年代は、部品のサブシナリオがすべて合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば「—」。

| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | ボトルネック | 見方が割れる部品 |
|---|---|---|---|---|---|
| `demographic-transition` | 世界の人口が頂点を越えて減り始め、多くの国が高齢で小さな社会になる | 0・59・14 | — | `long-run-depopulation`（同じ発行元のシナリオで向きが分かれ、合意に達しない） | `population-peak`、`ageing`、`population-decline-developed`、`long-run-depopulation` |
| `long-life-society` | 寿命が延び、慢性の病気を抱えながら長く暮らす人が大きく増える | 0・28・27 | 2050年代 | `health-longevity`（合意にいちばん遅く達する）、`chronic-disease-burden`（合意にいちばん遅く達する）、`health-spending-growth`（合意にいちばん遅く達する） | `health-longevity`、`health-spending-growth` |
| `growth-and-fiscal-limits` | 世界の成長が鈍り、債務と格差が経済と政策の制約になる | 0・16・26 | — | `inequality`（発行元の間で見方が割れ、合意に達しない） | `growth-slowdown`、`debt`、`inequality` |
| `ai-and-automation` | AI とロボットが社会と産業の大部分に入り、仕事と働き方が作り替えられる | 0・14・20 | 2040年代 | `ai-diffusion`（合意にいちばん遅く達する）、`automation-robotics`（合意にいちばん遅く達する）、`work-transformation`（合意にいちばん遅く達する） | — |
| `geoeconomic-shift` | 世界経済と力の重心がアジアと新興国へ移り、多極化した世界になる | 0・5・3 | 2040年代 | `economic-power-shift`（合意にいちばん遅く達する）、`multipolarity`（合意にいちばん遅く達する）、`china-trajectory`（合意にいちばん遅く達する） | `multipolarity`、`china-trajectory` |
| `frontier-science-tech` | 量子・生命工学・新しい材料・核融合などの新しい科学技術が、産業の基盤を作り替える | 0・1・11 | 2040年代 | `quantum`（合意にいちばん遅く達する）、`biotech-genomics`（合意にいちばん遅く達する）、`materials-revolution`（合意にいちばん遅く達する）、`fusion`（合意にいちばん遅く達する） | — |
| `carbon-neutrality` | 温室効果ガスの排出が実質ゼロに近づく | 0・1・2 | — | `shipping-fuel-transition`（発行元の間で見方が割れ、合意に達しない） | `energy-transition`、`mobility-transformation`、`heavy-industry-decarbonization`、`shipping-fuel-transition`、`ccus-scale-up` |
| `values-and-governance` | 価値観が多様になり、民主主義と国際協調のあり方が問い直される | 0・1・2 | — | `democracy-governance`（発行元の間で見方が割れ、合意に達しない）、`global-governance`（発行元の間で見方が割れ、合意に達しない） | `values-shift`、`democracy-governance`、`global-governance` |
| `beyond-earth` | 人の活動と経済が地球の外へ広がる | 0・1・0 | 2040年代 | `space-economy`（合意にいちばん遅く達する）、`space-exploration-spread`（合意にいちばん遅く達する）、`space-settlement`（合意にいちばん遅く達する） | — |
| `long-term-stewardship` | 数百年〜千年先まで、廃棄物・記録・暦を管理し続ける営みが社会の仕事になる | 0・1・0 | 3000年より先（参考） | `long-term-archiving`（合意にいちばん遅く達する） | — |
| `planetary-and-existential-risks` | 地球と宇宙に由来する大きな危険と、人類の存続を脅かす危険への備えが欠かせなくなる | 0・0・4 | — | `existential-risk`（同じ発行元のシナリオで向きが分かれ、合意に達しない）、`geologic-hazards`（通しでは合意だが、10 年ごとでは合意に届かない） | `existential-risk`、`space-hazards` |
| `climate-change-impacts` | 気温の上昇が続き、極端な気象・海面の上昇・暑さが暮らしと産業の前提になる | 0・0・2 | — | `climate-warming`（同じ発行元のシナリオで向きが分かれ、合意に達しない） | `climate-warming` |

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 41 | 26.56 | 21 | 14 | 6 | 日本14、欧州12、米国6、その他5、中国4 |
| 2050年代 | 36 | 26.02 | 24 | 3 | 9 | 米国9、中国7、欧州6、国際5、日本5、その他4 |
| 2060年代 | 23 | 17.08 | 9 | 2 | 12 | 日本10、米国6、欧州3、国際2、その他1、中国1 |
| 2070年代 | 28 | 22.79 | 11 | 12 | 5 | 欧州9、日本7、その他7、中国4、国際1 |
| 2080〜2100年 | 20 | 15.89 | 6 | 13 | 1 | 米国9、欧州4、国際4、中国2、日本1 |
| 22世紀（2101〜2200年） | 6 | 3.08 | 0 | 5 | 1 | 欧州3、米国2、日本1 |
| 23世紀（2201〜2300年） | 2 | 1.22 | 0 | 1 | 1 | 国際2 |
| 24世紀（2301〜2400年） | 1 | 0.5 | 0 | 0 | 1 | 米国1 |

合う見通しが無い年代（沈黙）: 25世紀（2401〜2500年）、26世紀（2501〜2600年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、29世紀（2801〜2900年）、30世紀（2901〜3000年）、3000年より先（参考）

## 2040年代: 上位の見通し

- [孤立／通し分岐] 日本の 65 歳以上の人口は 2043 年に 3,953 万人で頂点を迎えて減りはじめるが、高齢化率はその後も上がり続ける（2043年・モデル予測・内閣府（CAO）・日本） 得点 1.166 — 機能 assist-body, automate-labor／流れ ageing — `cao-kourei2025-2043-japan-65plus-peak`
- [孤立／通し分岐] EU では 2045 年までに、65 歳以上の人 1 人に対する 20〜64 歳の人が 2 人を下回る（2045年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）・欧州） 得点 1.166 — 機能 assist-body, automate-labor／流れ ageing, labor-shortage — `ec-ar2024-2045-eu-fewer-than-two-workers-per-older-person`
- [合意／通し分岐] フランスの人口は 2044 年に 6,930 万人でピークを迎え、その後は減りに転じる（2044年・モデル予測・フランス国立統計経済研究所（INSEE）・欧州） 得点 1.143 — 機能 assist-body, automate-labor／流れ ageing — `insee-proj2021-2044-france-population-peak`
- [分岐] 2040年の日本では介護・ドライバー・建設・販売などの生活維持サービスで、需要の2割以上の働き手が足りなくなる（2040年・モデル予測・リクルートワークス研究所・日本） 得点 1.105 — 機能 assist-body, automate-labor／流れ labor-shortage, ageing — `works-mirai2040-2040-essential-services-shortage`
- [孤立／通し分岐] 英国では 2049 年までの 25 年間に死亡が出生を 250 万人上回り、人口の増加は国外からの純移入だけが支える（2049年・モデル予測・英国国家統計局（ONS）・欧州） 得点 1.016 — 機能 assist-body, automate-labor／流れ ageing — `ons-npp2024-2049-uk-growth-only-from-migration`
- [分岐] 日本の社会保障給付費は 2040 年度に GDP の 23.8〜24.0%（188〜190 兆円）へ上がり、公費の負担は GDP 比で約 2 ポイント増える（2040年・モデル予測・厚生労働省（MHLW）・日本） 得点 1.008 — 機能 automate-labor, assist-body／流れ ageing — `mhlw-ss2040-2040-japan-social-security-24pct-gdp`
- [合意／通し分岐†] 韓国の総人口は 2041 年に約 4,985 万人と 5,000 万人を割り、2072 年には 3,622 万人まで減る（2041年・モデル予測・韓国統計庁（KOSTAT）・その他） 得点 0.999 — 機能 automate-labor, assist-body／流れ ageing — `kostat-proj2023-2041-korea-population-below-50m`
- [分岐] EU の高齢化に伴う公的支出（年金・医療・介護・教育）は 2045 年までに GDP 比で 1.0 ポイント増え、2070 年までの増加の大半がこの時期に起きる（2045年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）・欧州） 得点 0.983 — 機能 assist-body, automate-labor／流れ ageing — `ec-ar2024-2045-eu-ageing-costs-rise`

## 2050年代: 上位の見通し

- [合意／通し分岐†] 中位の方案では、中国で日常の動作に介助の要る高齢者の世話の現金の費用はGDP比で2000年の0.4%から2050年に3.1%へ上がり、1人あたりの費用が過去の傾向で伸びれば6.8%になる（2050年・モデル予測・北京大学（PKU）・中国） 得点 1.224 — 機能 assist-body, automate-labor／流れ health-spending-growth, ageing, single-person-households — `pku-zeng2011-2050-china-elderly-care-cost-3p1pct-gdp`
- [合意／通し分岐] 中国の65歳以上の人口は2050年に約3.95億人となり、高齢者の扶養比率は2019年の約3倍の0.55に上がる（2050年・準確定・北京大学・ランセット 中国の健康な高齢化委員会（PKU-Lancet Commission）・中国） 得点 1.209 — 機能 assist-body, diagnose／流れ ageing — `pku-lancet2022-2050-china-65plus-395-million`
- [合意／通し分岐†] 中位の方案では、中国の60歳以上の要介護（失能）の高齢者の長期介護の総費用はGDP比で2025年の1.16%から2050年に1.77%へ上がり、要介護の高齢者は約4,200万人から約9,030万人に増える（2050年・モデル予測・哈爾浜医科大学（HMU）・中国） 得点 1.191 — 機能 assist-body, automate-labor／流れ health-spending-growth, ageing — `hmu-zhang2025-2050-china-ltc-cost-1p77pct-gdp`
- [孤立／通し分岐] 世界の合計特殊出生率は2050年に1.83まで下がり、人口を保てる水準を上回る国・地域は49（24%）だけになる（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.152 — 機能 automate-labor, assist-body／流れ ageing — `gbd2021fert-2050-global-tfr-1-83`
- [合意] 腰痛を抱える人は2020年の6億1,900万人から2050年に8億4,300万人へ36.4%増える（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.127 — 機能 assist-body, treat-prevent, automate-labor／流れ ageing — `gbd2021-2050-low-back-pain-843m`
- [合意／通し分岐†] 今の歳入・歳出の政策のままなら、米国の連邦政府の医療の支出（メディケア・メディケイドなど）はGDP比で2025年度の6.0%から2040年に7.5%、2056年に8.7%へ上がる（2056年・モデル予測・米国会計検査院（GAO）・米国） 得点 1.052 — 機能 diagnose, treat-prevent, assist-body／流れ health-spending-growth, ageing — `gao-fiscalhealth2026-2056-federal-health-outlays-8p7pct`
- [合意／通し分岐] 2050年に世界の60歳以上は21億人と2020年の2倍になり、80歳以上は4億2,600万人と3倍になる（2050年・モデル予測・世界保健機関（WHO）・国際） 得点 1.008 — 機能 assist-body, diagnose／流れ ageing — `who-ageing-2050-older-population-double`
- [合意] 世界の認知症の人は2019年の5,740万人から2050年に1億5,280万人へ約2.7倍に増える（2050年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 0.986 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `gbd2019-2050-dementia-153m`

## 2060年代: 上位の見通し

- [合意／通し分岐] 米国の65歳以上は2016年の4,920万人から2060年に9,470万人へほぼ倍増して人口の23%を占め、2034年には高齢者が子どもを上回る（2060年・モデル予測・国勢調査局（Census Bureau）・米国） 得点 1.327 — 機能 assist-body, automate-labor, diagnose／流れ ageing — `census-turningpoints2020-2060-us-65plus-95-million`
- [合意／通し分岐] 英国の65歳以上の人口は2066年に2,040万人と人口の26%になり、85歳以上は510万人と3倍に増える（2066年・モデル予測・英国国家統計局（ONS）・欧州） 得点 1.191 — 機能 assist-body, automate-labor／流れ ageing — `ons-livinglonger2018-2066-uk-65plus-26pct`
- [合意／通し分岐] 日本の高齢化率は2065年に38.4%となり、65歳以上の人数が減り始めても割合は上がり続ける（2065年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 1.174 — 機能 assist-body, automate-labor／流れ ageing — `ipss2023-2065-ageing-rate-38pct`
- [孤立／通し分岐] 世界人口は2064年に約97億人でピークを迎え、2100年には約88億人に減る（2064年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.152 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2020-2064-world-population-peak`
- [合意] 日本の認知症の高齢者は2060年に645.1万人（有病率17.7%）に増え、軽度認知障害の632.2万人と合わせて約1,277万人になる（2060年・モデル予測・厚生労働省（MHLW）・日本） 得点 1.002 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `mhlw-dementia2024-2060-dementia-mci-12-million`
- [合意] 米国のアルツハイマー病と関連する認知症の人は2060年に1,390万人と、2014年の約500万人から約2.8倍に増える（2060年・モデル予測・疾病対策センター（CDC）・米国） 得点 0.994 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `cdc-adrd2018-2060-us-dementia-13p9-million`
- [合意／通し分岐] オーストラリアの経済は、2062〜63年度までの40年間に年平均2.2%と過去より遅いペースで成長する（生産性の伸びを年1.2%と置いた推計）（2062年・モデル予測・オーストラリア連邦財務省（Australian Treasury）・その他） 得点 0.974 — 機能 automate-labor, assist-body／流れ ageing — `au-igr2023-2062-australia-growth-2p2pct`
- [孤立／通し分岐] ドイツで働ける人の数（労働力の潜在的な供給）は、移民と女性・高齢者の就業の伸びを見込んでも2060年に3,830万人と、2020年の4,742万人から約900万人減る（2060年・モデル予測・労働市場・職業研究所（IAB）・欧州） 得点 0.877 — 機能 automate-labor／流れ labor-shortage — `iab-kb2021-2060-germany-labour-force-38-million`

## 2070年代: 上位の見通し

- [合意／通し分岐] 日本の高齢化率は2070年に38.7%まで上がり、65歳以上人口は2043年に3,953万人で頂点を迎える（2070年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 1.241 — 機能 assist-body, automate-labor／流れ ageing — `ipss2023-2070-ageing-rate`
- [合意／通し分岐] 韓国の65歳以上の割合は2072年に47.7%となり、働く年齢の人口は全体の半分を下回る（2072年・モデル予測・韓国 統計庁（KOSTAT）・その他） 得点 1.216 — 機能 assist-body, automate-labor／流れ ageing, labor-shortage — `kostat-popproj2023-2072-korea-elderly-share`
- [合意／通し分岐] 中国の65歳以上の割合は2070年に中位で41.3%となり、働く年齢の人1人がほぼ1人を支える（2070年・モデル予測・北京大学（PKU）・中国） 得点 1.198 — 機能 assist-body, automate-labor, sense-measure／流れ ageing, labor-shortage — `pku-qiao2024-2070-china-ageing-dependency`
- [分岐†] 今の制度のままの基準の推計では、EU の長期介護の公的支出はGDP比で2022年の1.7%から2070年に2.6%へ48%増え、給付の範囲と費用の水準が EU の平均に近づく危険のシナリオでは2.7ポイント増える（2070年・モデル予測・欧州委員会 経済・財務総局（DG ECFIN）・欧州） 得点 1.191 — 機能 assist-body, automate-labor／流れ health-spending-growth, ageing — `ec-ar2024-2070-eu-long-term-care-spending-2p6pct`
- [合意／通し分岐] 移民で人口が増えても、オーストラリアの65歳以上の割合は2071年に25〜27%へ上がり、85歳以上は2.5〜3倍の割合になる（2071年・モデル予測・オーストラリア統計局（ABS）・その他） 得点 1.174 — 機能 assist-body, automate-labor／流れ ageing — `abs-popproj2023-2071-australia-ageing`
- [合意／通し分岐] 2070年代後半に世界の65歳以上は22億人となり、18歳未満の子どもの数を上回る（2078年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.097 — 機能 assist-body, automate-labor／流れ ageing — `un-wpp2024-2078-older-persons-outnumber-children`
- [孤立／通し分岐] 中国では2077年に65歳以上の人口が生産年齢人口を上回る（2077年・モデル予測・上海社会科学院（SASS）・中国） 得点 1.066 — 機能 assist-body, automate-labor／流れ ageing — `sass2024-2077-china-elderly-outnumber-working-age`
- [孤立／通し合意] 家庭用ヒューマノイドロボットは2075〜2080年ごろに日本の全世帯の約半分に行き渡り、国内の稼働台数は約2400万台になる（2075年・モデル予測・三菱総合研究所（MRI）・日本） 得点 1.014 — 機能 automate-labor, assist-body, decide-autonomy — `mri-humanoid2026-2075-household-humanoid-half`

## 2080〜2100年: 上位の見通し

- [分岐] EU の老年人口指数は 2025 年の 34.4% から 2100 年に 61.9% へ上がり、65 歳以上が人口の 3 分の 1 になる（2100年・モデル予測・欧州連合統計局（Eurostat）・欧州） 得点 1.183 — 機能 assist-body, automate-labor／流れ ageing — `eurostat-europop2025-2100-old-age-dependency`
- [分岐] 米国のメディケア（高齢者医療保険）の支出はGDP比で2024年の3.8%から2049年に6.2%へ上がり、今世紀の終わりの25年は約6.7%で横ばいになる（2099年・モデル予測・メディケア信託基金理事会（Medicare Trustees）・米国） 得点 1.061 — 機能 diagnose, treat-prevent, assist-body／流れ ageing — `medicare-tr2025-2099-medicare-cost-share-gdp`
- [分岐] 世界人口は2080年代半ばに約103億人でピークを迎え、2100年には102億人に減る（2084年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.035 — 機能 automate-labor, assist-body — `un-wpp2024-2084-world-population-peak`
- [合意／通し分岐†] 中国の人口は2100年に6億3,300万人まで減り、2024年の半分以下になる（2100年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 1.016 — 機能 automate-labor, assist-body／流れ ageing — `un-wpp2024-2100-china-population`
- [分岐] 2100年には204の国と地域のうち198で出生率が人口置換水準を下回り、世界の合計特殊出生率は1.59になる（2100年・モデル予測・ワシントン大学 保健指標評価研究所（IHME）・米国） 得点 1.008 — 機能 automate-labor, assist-body／流れ ageing — `ihme-lancet2024-2100-fertility-below-replacement`
- [分岐] 中国の人口減少が速まるため、世界人口のピークは1年早まって2083年になる（2083年・モデル予測・上海社会科学院（SASS）・中国） 得点 1.002 — 機能 automate-labor, assist-body — `sass2024-2083-world-population-peak`
- [分岐] 米国の65歳以上の割合は2100年に29.1%、年齢の中央値は47.9歳に上がる（2100年・モデル予測・米国勢調査局（Census Bureau）・米国） 得点 0.975 — 機能 assist-body, diagnose／流れ ageing — `census2023-2100-us-ageing-65plus-share`
- [分岐] 世界人口は2080年に約101億3,000万人で頂点を迎え、2100年には約98億8,000万人へゆるやかに減る（ウィトゲンシュタイン・センター 2023年版の最も確からしいシナリオ）（2080年・モデル予測・国際応用システム分析研究所（IIASA）・ウィトゲンシュタイン人口・世界人的資本センター（WIC）・欧州） 得点 0.974 — 機能 automate-labor, assist-body／流れ ageing — `iiasa-wic2023-2080-world-population-peak`

## 22世紀（2101〜2200年）: 上位の見通し

- [分岐†] 日本の総人口は2120年に4,973万人と、2020年の4割ほどに減る（長期参考推計）（2120年・モデル予測・国立社会保障・人口問題研究所（社人研）・日本） 得点 0.677 — 機能 automate-labor／流れ ageing — `ipss2023-2120-long-range`
- [分岐†] 世界の出生率が今の欧州並みの1.5に収束して続けば、世界人口は今世紀半ばの頂点の後も減り続け、寿命が延びても2200年に23億〜29億人になる（シナリオ）（2200年・シナリオ・国際応用システム分析研究所（IIASA）・欧州） 得点 0.676 — 機能 automate-labor, assist-body／流れ ageing — `iiasa-basten2013-2200-world-population-tfr1p5-below-3-billion`
- [分岐†] 出生率の人口置換水準への回復が2125年に始まれば世界人口は約80億人で落ち着くが、2175年まで遅れると20億〜40億人になる（2125年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.62 — 機能 assist-body, automate-labor／流れ ageing — `spears-pwi2023-2125-fertility-rebound-stationary-population`
- [孤立] AI 研究者の集計では、人のすべての職業が機械で完全に代われるようになる確率は2116年に50%に達する（2116年・専門家予測・AI インパクツ（AI Impacts）・米国） 得点 0.481 — 機能 automate-labor, decide-autonomy — `aiimpacts2024-2116-full-automation-of-labor`
- [分岐†] 世界の出生率が2.0に収束して続けば、世界人口は22世紀を通じて約100億〜110億人で保たれ、2200年も約109億人と大きくは縮まない（シナリオ）（2200年・シナリオ・国際応用システム分析研究所（IIASA）・欧州） 得点 0.318 — 機能 assist-body — `iiasa-basten2013-2200-replacement-fertility-near-11-billion`
- [分岐†] 世界の出生率が中国の大都市並みの0.75まで下がって続けば、世界人口は2050年より前に頂点を迎え、2100年に約36億人、2200年に約1億5,000万人まで縮む（シナリオ）（2200年・シナリオ・国際応用システム分析研究所（IIASA）・欧州） 得点 0.311 — 機能 automate-labor — `iiasa-basten2013-2200-ultra-low-fertility-150-million`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] 2300年に世界の平均寿命は95歳を超え、日本は106歳を超える（2300年・モデル予測・国連経済社会局 人口部（UN DESA）・国際） 得点 0.713 — 機能 assist-body／流れ ageing — `un-pop2300-2300-life-expectancy`
- [分岐†] 出生率が2人の水準を4分の1人下回り続けると、世界人口は2300年に23億人まで減る（国連の超長期推計・低位シナリオ）（2300年・シナリオ・国連経済社会局 人口部（UN DESA）・国際） 得点 0.51 — 機能 automate-labor, assist-body — `un-pop2300-2300-low`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] 世界の出生率が東アジア並みの1.2に収束すれば、世界人口は2340年に10億人を下回り、2380年には5億人に半減する（2340年・シナリオ・テキサス大学オースティン校 人口ウェルビーイング・イニシアチブ（PWI、Dean Spears・Michael Geruso ほか）・米国） 得点 0.5 — 機能 automate-labor, assist-body — `spears-pwi2023-2340-world-population-below-1-billion`

## 分岐している論点（不確実性。ここが signpost の候補）

- **ageing**（21世紀後半（2040〜2100年））: 主流「世界的に高齢化が進み、高齢者の割合が上がり続ける」 — 支持 ABS, CAO, Census Bureau, EC, Eurostat, IBGE, KOSTAT, Medicare Trustees, ONS, PKU, PKU-Lancet Commission, UN DESA, WHO, 中共中央・国务院, 社人研 ／ 反対 人口戦略会議
- **health-spending-growth**（21世紀後半（2040〜2100年））: 主流「高齢化と医療の高度化により、医療・介護の費用が経済の伸びを上回って増える」 — 支持 CAO, EC, GAO, HMU, PKU ／ 反対 EC
- **population-peak**（21世紀後半（2040〜2100年））: 主流「世界と多くの国の人口は今世紀中にピークに達し、その後は減少に転じる」 — 支持 ABS, Census Bureau, Earth4All, IBGE, IHME, INSEE, SASS, UN DESA, WIC ／ 反対 ABS, Census Bureau, IHME, INSEE, Patrick Gerland（国連人口部）・Adrian E. Raftery（ワシントン大学）ほか
- **labor-shortage**（21世紀後半（2040〜2100年））: 主流「人口の減少と高齢化により、働き手の不足が長く続く」 — 支持 Destatis, IAB, リクルートワークス研究所, 味水佑毅, 社人研 ／ 反対 METI
- **china-trajectory**（21世紀後半（2040〜2100年））: 主流「中国が世界最大級の経済・技術の大国であり続ける」 — 支持 CAE, ESPAS, RAND Corporation, 中共中央, 中共中央・国务院, 交通运输部等九部门, 国务院 ／ 反対 CASS, RAND Corporation, SASS
- **migration**（21世紀後半（2040〜2100年））: 主流「国境を越える人の移動（気候による移動を含む）が増える」 — 支持 Census Bureau, IEP, ONS, Pew Research Center, World Bank ／ 反対 OECD
- **population-decline-developed**（21世紀後半（2040〜2100年））: 主流「東アジア・欧州などで人口が大きく減る」 — 支持 Census Bureau, Destatis, ESPAS, Eurostat, IHME, IIASA, ISTAT, JCER, KOSTAT, MLIT, PKU, UN DESA, 人口戦略会議, 国务院, 社人研 ／ 反対 Destatis
- **debt**（21世紀後半（2040〜2100年））: 主流「政府の債務が増え、財政の制約が強まる」 — 支持 BMF, CAO, CASS, EC, GAO, MHLW, NABO, OECD, Treasury ／ 反対 Australian Treasury, CAO, EC
- **growth-slowdown**（21世紀後半（2040〜2100年））: 主流「世界の経済成長率は長い目で見て下がる」 — 支持 Australian Treasury, BOK, CAO, CASS, EC, IMF, JCER, MRI, OECD ／ 反対 Chicago Fed, Open Philanthropy
- **health-longevity**（21世紀後半（2040〜2100年））: 主流「平均寿命と健康寿命が延び続ける」 — 支持 CAO, Census Bureau, EC, IBGE, IHME, KOSTAT, MRI, PKU, 中共中央・国务院, 社人研 ／ 反対 IHME

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **population-peak**（世界・頂点）: 早い 2040年（Earth4All）〜 遅い 2084年（UN DESA）、差 44 年
- **agi**（世界・出現）: 早い 2040年（FHI）〜 遅い 2070年（FHI）、差 30 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 27 | 1 | 2 |
| 中国 | 15 | 3 | 0 |
| 欧州 | 31 | 1 | 2 |
| 日本 | 32 | 4 | 1 |
| 国際 | 10 | 1 | 1 |
| その他 | 15 | 1 | 1 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 人の作業を代わる | 定着 | 分岐×定着 86、合意×定着 18、孤立×定着 4 | 先行投資（見方は割れているが、技術は既に一方へ賭けている） |
| 体の働きを補う | 単発 | 分岐×単発 70、合意×単発 23、孤立×単発 4 | 分岐×単発 |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。前提しだいで向きが変わることを出典自身が示している。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
