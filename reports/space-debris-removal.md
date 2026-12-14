# 見通しとの突き合わせ: 宇宙ごみの除去

軌道上の使い終わった衛星やロケットの破片を捕まえ、大気圏に落として除く技術。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 宇宙の危険から守る（`space-protect`） | 1.0 | 1.39 | 明示、分野:宇宙、語:宇宙ごみ |
| 宇宙で活動する（`space-operate`） | 0.7 | 1.08 | 明示、分野:宇宙、語:ロケット |
| 情報を伝える（`communicate`） | 0.25 | 1.1 | 分野:宇宙 |
| 感知・計測する（`sense-measure`） | 0.25 | 0.64 | 分野:宇宙 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `space-hazards` | 小惑星・太陽嵐・宇宙ごみなど宇宙由来の危険が現実の課題になる | 12 |
| `space-economy` | 宇宙の利用（通信・観測・輸送・資源）が経済の柱の一つになる | 31 |

合う見通しは 53 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 行き先（メインのメガトレンド）

合う見通しの最初の流れの見出しが、どのメインの部品（構成）か関連かを数えた。部品がそろう年代は、部品のサブシナリオがすべて合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば「—」。

| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | ボトルネック | 見方が割れる部品 |
|---|---|---|---|---|---|
| `beyond-earth` | 人の活動と経済が地球の外へ広がる | 0・28・19 | 2040年代 | `space-economy`（合意にいちばん遅く達する）、`space-exploration-spread`（合意にいちばん遅く達する）、`space-settlement`（合意にいちばん遅く達する） | — |
| `planetary-and-existential-risks` | 地球と宇宙に由来する大きな危険と、人類の存続を脅かす危険への備えが欠かせなくなる | 0・12・1 | — | `existential-risk`（同じ発行元のシナリオで向きが分かれ、合意に達しない）、`geologic-hazards`（通しでは合意だが、10 年ごとでは合意に届かない） | `existential-risk`、`space-hazards` |
| `values-and-governance` | 価値観が多様になり、民主主義と国際協調のあり方が問い直される | 0・2・1 | — | `democracy-governance`（発行元の間で見方が割れ、合意に達しない）、`global-governance`（発行元の間で見方が割れ、合意に達しない） | `values-shift`、`democracy-governance`、`global-governance` |
| `digital-infrastructure` | 計算と通信の需要が増え続け、その基盤が電力・資源・物理の限界に合わせて作り替えられる | 0・1・1 | — | `data-traffic-growth`（通しでは合意だが、10 年ごとでは合意に届かない）、`connectivity`（通しでは合意だが、10 年ごとでは合意に届かない）、`computing-limits`（発行元が足りず、合意に達しない） | `compute-demand-growth` |
| `frontier-science-tech` | 量子・生命工学・新しい材料・核融合などの新しい科学技術が、産業の基盤を作り替える | 0・1・0 | 2040年代 | `quantum`（合意にいちばん遅く達する）、`biotech-genomics`（合意にいちばん遅く達する）、`materials-revolution`（合意にいちばん遅く達する）、`fusion`（合意にいちばん遅く達する） | — |
| `geoeconomic-shift` | 世界経済と力の重心がアジアと新興国へ移り、多極化した世界になる | 0・0・3 | 2040年代 | `economic-power-shift`（合意にいちばん遅く達する）、`multipolarity`（合意にいちばん遅く達する）、`china-trajectory`（合意にいちばん遅く達する） | `multipolarity`、`china-trajectory` |
| `long-term-stewardship` | 数百年〜千年先まで、廃棄物・記録・暦を管理し続ける営みが社会の仕事になる | 0・0・2 | 3000年より先（参考） | `long-term-archiving`（合意にいちばん遅く達する） | — |
| `ai-and-automation` | AI とロボットが社会と産業の大部分に入り、仕事と働き方が作り替えられる | 0・0・1 | 2040年代 | `ai-diffusion`（合意にいちばん遅く達する）、`automation-robotics`（合意にいちばん遅く達する）、`work-transformation`（合意にいちばん遅く達する） | — |
| `carbon-neutrality` | 温室効果ガスの排出が実質ゼロに近づく | 0・0・1 | — | `shipping-fuel-transition`（発行元の間で見方が割れ、合意に達しない） | `energy-transition`、`mobility-transformation`、`heavy-industry-decarbonization`、`shipping-fuel-transition`、`ccus-scale-up` |

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 21 | 12.22 | 17 | 1 | 3 | 中国5、米国5、その他5、欧州4、日本2 |
| 2050年代 | 15 | 8.89 | 9 | 3 | 3 | 欧州6、日本4、中国4、米国1 |
| 2060年代 | 2 | 2.24 | 0 | 0 | 2 | 米国2 |
| 2080〜2100年 | 2 | 1.79 | 0 | 1 | 1 | 米国1、欧州1 |
| 22世紀（2101〜2200年） | 4 | 2.18 | 0 | 0 | 4 | 米国3、欧州1 |
| 23世紀（2201〜2300年） | 4 | 5.43 | 4 | 0 | 0 | 欧州2、国際1、米国1 |
| 25世紀（2401〜2500年） | 1 | 0.19 | 0 | 0 | 1 | 米国1 |
| 26世紀（2501〜2600年） | 2 | 0.29 | 0 | 0 | 2 | 米国1、欧州1 |
| 29世紀（2801〜2900年） | 1 | 1.34 | 0 | 0 | 1 | 米国1 |
| 3000年より先（参考） | 1 | 0.14 | 0 | 0 | 1 | 米国1 |

合う見通しが無い年代（沈黙）: 2070年代、24世紀（2301〜2400年）、27世紀（2601〜2700年）、28世紀（2701〜2800年）、30世紀（2901〜3000年）

## 2040年代: 上位の見通し

- [孤立／通し分岐] Starlink の第1・第2段階（4,452機）が2026年に配備を終える前提では、2040年の低軌道の10 cm以上の物体は衛星群が無い場合の約1.3倍になり、運用後に全機を廃棄しても約1.07倍になる（2040年・モデル予測・中国科学院（CAS）・中国） 得点 1.554 — 機能 space-protect, sense-measure, space-operate／流れ space-hazards, space-economy — `ren-applsci2021-2040-leo-debris-starlink-1-3x`
- [合意] 植物の栽培・動物や昆虫の飼育・滅菌・重力の生成などの技術を備えた自給自足型のスペースコロニーは、日本で2048年ごろに社会的に実現すると専門家はみる（2048年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.782 — 機能 space-operate, space-protect — `nistep12-2048-self-sufficient-space-colony`
- [合意] 2040年までに宇宙探査に加わる国が増え、宇宙の活動の大半で企業の役割が大きく広がるが、資金の主な出し手は政府のままだと米国家情報会議はみる（2040年・専門家予測・米国家情報会議（NIC）・米国） 得点 0.701 — 機能 space-operate, sense-measure, communicate／流れ space-economy — `nic-gt2040-2040-more-countries-space-exploration`
- [孤立／通し分岐] 韓国は2040年までに太陽嵐や宇宙物体の衝突・落下から宇宙の資産を守る能動的な防護システムを築き、衛星による災害の監視のサービスを世界へ広げる目標を掲げる（2040年・計画・目標・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.69 — 機能 space-protect, sense-measure／流れ space-hazards — `kr-spaceplan4-2040-active-space-protection`
- [合意] 2040年までに各国の政府は軌道上での衛星の整備・組立・製造を日常的に行うようになり、企業も軌道上のサービスを提供する見込みが高いと米国家情報会議はみる（2040年・専門家予測・米国家情報会議（NIC）・米国） 得点 0.688 — 機能 space-operate／流れ space-economy — `nic-gt2040-2040-routine-on-orbit-servicing-manufacturing`
- [合意] 宇宙太陽光発電システムは日本で2043年ごろに社会的に実現すると都市・国土分野の専門家はみる（エネルギー分野の見立てより10年早い）（2043年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.646 — 機能 space-operate／流れ space-economy — `nistep12-2043-space-solar-power-land-use`
- [合意] 韓国の宇宙航空庁は、2045年に世界の宇宙航空市場の10%（420兆ウォン超）を取り、雇用を50万人以上にすることを目標とする（2045年・計画・目標・韓国宇宙航空庁（KASA）・その他） 得点 0.592 — 機能 space-operate, communicate, sense-measure／流れ space-economy — `kasa-vision-2045-aerospace-market-share-10pct`
- [合意] 中国航天科技集団の宇宙輸送の路線図は、2040年前後に次の世代のロケットを使い始め、宇宙輸送の系統で長期間に何度も惑星の間を往復できるようにする目標を掲げる（2040年・計画・目標・中国航天科技集団（CASC）・中国） 得点 0.577 — 機能 space-operate／流れ space-economy — `casc-stsroadmap2017-2040-interplanetary-round-trips`

## 2050年代: 上位の見通し

- [孤立／通し分岐] 2055年までの30年で宇宙は混雑と競争が進み、事故や意図的な行為で低軌道が使えなくなるおそれが高まる（2055年・専門家予測・英国国防省 開発・概念・ドクトリンセンター（DCDC）・欧州） 得点 1.082 — 機能 space-protect, sense-measure, communicate／流れ space-hazards, space-economy — `uk-gst2055-2055-leo-unusable-risk`
- [合意] 宇宙の利用のためのインフラを設計・施工し、維持管理する技術は、技術的には2043年ごろにできるが、日本で社会に広がるのは2053年ごろになると専門家はみる（2053年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 1.058 — 機能 space-operate, space-protect／流れ space-economy — `nistep12-2053-space-infrastructure-maintenance`
- [孤立／通し合意] 長期の視点で宇宙空間や月・火星に居住の空間を築き、生きられる環境を保つ技術は、日本で2051年ごろに社会的に実現すると専門家はみる（2051年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.893 — 機能 space-operate, space-protect — `nistep12-2051-lunar-mars-habitat`
- [合意] 宇宙で太陽光から発電して地上へ電力を送る宇宙太陽発電システムは、日本で2053年ごろに社会的に実現するとエネルギー分野の専門家はみる（2053年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.658 — 機能 space-operate／流れ space-economy — `nistep12-2053-space-solar-power-energy`
- [合意] 2055年までの30年で宇宙はより多くの国と民間の主体が使えるものになり、宇宙の民主化で企業など国家以外の主体が宇宙探査の先頭に立つ（2055年・専門家予測・英国国防省 開発・概念・ドクトリンセンター（DCDC）・欧州） 得点 0.621 — 機能 space-operate, communicate／流れ space-economy — `uk-gst2055-2055-space-democratisation-non-state-exploration`
- [孤立／通し合意] 国際月面科学研究ステーション（ILRS）は2050年頃までに、月周回ステーションを中枢とし南極の基地と赤道・裏側の拠点を結ぶ網に拡張される計画である（2050年・計画・目標・新華社（Xinhua）・中国） 得点 0.548 — 機能 space-operate, communicate／流れ space-economy — `xinhua-ilrs-2050-lunar-station-network`
- [合意] 2055年までの30年で宇宙が支える産業の範囲は環境の監視・農業と漁業・地図づくり・通信とインターネットへ広がり続け、宇宙での利用を含む資源の採掘の可能性も高まる（2055年・専門家予測・英国国防省 開発・概念・ドクトリンセンター（DCDC）・欧州） 得点 0.547 — 機能 sense-measure, communicate／流れ space-economy — `uk-gst2055-2055-space-sectors-and-resource-extraction-expand`
- [合意] 中国は2036〜2050年に30件余りの宇宙科学ミッションを実施し、2050年に重要な分野で世界の先頭に立つことを目標とする（2050年・計画・目標・中国科学院（CAS）・中国） 得点 0.527 — 機能 space-operate, sense-measure, communicate／流れ space-economy — `cn-spacesci-plan2024-2050-30-missions-world-leading`

## 2060年代: 上位の見通し

- [孤立／通し分岐] 小惑星アポフィスの2068年の地球衝突は否定され、少なくとも今後100年は衝突の危険が無い（2068年・確定・航空宇宙局 ジェット推進研究所（NASA JPL）・米国） 得点 1.796 — 機能 sense-measure, space-protect／流れ space-hazards — `nasa-jpl-2068-apophis-impact-ruled-out`
- [孤立] 光の帆で押す小型の探査機を一世代のうちに打ち上げ、約20年でアルファ・ケンタウリを通過させる（2060年・計画・目標・ブレークスルー・イニシアチブ（Breakthrough Initiatives）・米国） 得点 0.448 — 機能 space-operate, communicate — `starshot2016-2060-alpha-centauri-flyby`

## 2080〜2100年: 上位の見通し

- [孤立／通し分岐] 温室効果ガスで熱圏が冷え、2100年には低軌道に安全に置ける衛星の数が50〜66%減る（2100年・モデル予測・マサチューセッツ工科大学（MIT）・米国） 得点 1.626 — 機能 space-protect, space-operate, communicate／流れ space-hazards, space-economy — `parker-natsustain2025-2100-leo-carrying-capacity-minus-50-66pct`
- [分岐] 2100年には火星への片道の旅を引き受ける志願者は出ても、地球からの大量の移住は起きない（2100年・推測・Martin Rees（英国王室天文官、ケンブリッジ大学）、The Spectator・欧州） 得点 0.167 — 機能 space-operate — `rees2022-2100-no-mass-emigration-to-mars`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] 小惑星ベンヌが2182年9月24日に地球に衝突する確率は約2,700分の1（0.037%）と見積もられている（2182年・モデル予測・航空宇宙局 ジェット推進研究所 地球近傍天体研究センター（NASA JPL CNEOS）・米国） 得点 1.332 — 機能 space-protect, sense-measure／流れ space-hazards — `jpl-sentry-2182-bennu`
- [孤立] 人が太陽系の外の恒星へ旅する能力を、今後100年のうち（2112年ごろまで）に実現させる（2112年・計画・目標・100 Year Starship（ドロシー・ジェミソン財団）・米国） 得点 0.367 — 機能 space-operate — `100yss-2112-human-interstellar-capability`
- [孤立] 小惑星や巨大噴火など自然由来の存亡の危険は、合わせても1世紀（2120年ごろまで）に約1万分の1にすぎない（2120年・推測・Toby Ord（オックスフォード大学）・欧州） 得点 0.292 — 機能 space-protect, sense-measure／流れ space-hazards — `ord2020-2120-natural-risk-one-in-10000`
- [孤立] エネルギーの伸びから見て、恒星間への移住船を打ち上げられるのは早くても2200年ごろ（2200年・推測・Marc G. Millis（第61回国際宇宙会議での発表）・米国） 得点 0.191 — 機能 space-operate — `millis2010-2200-colony-ship-earliest-launch`

## 23世紀（2201〜2300年）: 上位の見通し

- [合意] 今の打ち上げと廃棄のやり方が続く外挿のシナリオでは、低軌道の宇宙ごみの危険度は200年後の2225年に持続可能とみなす水準の4倍になる（2225年・モデル予測・欧州宇宙機関（ESA）・欧州） 得点 1.629 — 機能 space-protect, sense-measure, space-operate／流れ space-hazards, space-economy — `esa-ser2025-2225-leo-debris-extrapolation-risk-4x`
- [合意] 今の宇宙ごみの対策を9割守っても、低軌道の宇宙ごみの数は200年後（2200年代初め）までに平均約30%増える（2209年・モデル予測・国際機関間スペースデブリ調整委員会（IADC）、J.-C. Liou ほか・国際） 得点 1.591 — 機能 space-protect, space-operate, sense-measure／流れ space-hazards, space-economy — `iadc-2209-leo-debris-growth`
- [合意] 小惑星ベンヌが2290年までに地球に衝突する累積の確率は約1,750分の1（0.057%）と見積もられている（2290年・モデル予測・航空宇宙局 ジェット推進研究所 地球近傍天体研究センター（NASA JPL CNEOS）・米国） 得点 1.347 — 機能 space-protect, sense-measure／流れ space-hazards — `jpl-sentry-2290-bennu-cumulative-impact`
- [合意] 2025年から新たな打ち上げを一切しないと仮定するシナリオでも、低軌道では既にある宇宙ごみどうしの衝突で宇宙ごみが増え続け、2225年までに壊滅的な衝突が累計約60回起きる（2225年・シナリオ・欧州宇宙機関（ESA）・欧州） 得点 0.862 — 機能 space-protect, sense-measure／流れ space-hazards — `esa-ser2025-2225-leo-debris-no-launch-still-grows`

## 25世紀（2401〜2500年）: 上位の見通し

- [孤立] 75年でアルファ・ケンタウリに着く1万 kg の探査機を打ち上げられるのは2500年ごろ（2500年・推測・Marc G. Millis（第61回国際宇宙会議での発表）・米国） 得点 0.189 — 機能 space-operate — `millis2010-2500-interstellar-probe-earliest-launch`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 10段階・500年（2520年ごろまで）の計画で、ほかの天体で生きられるよう生物の仕組みを設計し直す（2521年・推測・Christopher E. Mason（ワイル・コーネル医科大学）・米国） 得点 0.144 — 機能 space-operate — `mason2021-2521-reengineer-life-other-worlds`
- [孤立] 人口とエネルギー消費の伸びが続けば、600年以内（2600年ごろ）に地球は住めないほど熱くなる（2600年・推測・Stephen Hawking・欧州） 得点 0.144 — 機能 space-operate — `hawking2017-2600-earth-overheating`

## 29世紀（2801〜2900年）: 上位の見通し

- [孤立] 直径約1.3kmの小惑星1950 DAが2880年3月16日に地球に衝突する確率は約3,000分の1（0.033%）と見積もられている（2880年・モデル予測・航空宇宙局 ジェット推進研究所 地球近傍天体研究センター（NASA JPL CNEOS）・米国） 得点 1.34 — 機能 space-protect, sense-measure／流れ space-hazards — `jpl-sentry-2880-1950-da`

## 3000年より先（参考）: 上位の見通し

- [孤立] 人類が恒星のエネルギーを使うタイプ II 文明に達するのは数千年後（5000年ごろ）、タイプ III は10万〜100万年後（5000年・推測・加来道雄（ニューヨーク市立大学）・米国） 得点 0.144 — 機能 space-operate — `kaku2010-5000-kardashev-type2`

## 分岐している論点（不確実性。ここが signpost の候補）

- **space-hazards**（21世紀後半（2040〜2100年））: 主流「小惑星・太陽嵐・宇宙ごみなど宇宙由来の危険が現実の課題になる」 — 支持 CAS, DCDC, MIT, MSIT ／ 反対 NASA
- **compute-demand-growth**（21世紀後半（2040〜2100年））: 主流「計算・通信とデータの需要が増え続け、データセンターと通信網の電力・資源の需要と排出が大きく増える」 — 支持 DNV, EIA, HFUT, IIASA, JST LCS, SRC, Thales Alenia Space, UJS, Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials, YNNU ／ 反対 ADEME・Arcep
- **global-governance**（21世紀後半（2040〜2100年））: 主流「地球規模の課題に対する国際協調が機能する」 — 支持 DCDC, EC, NIC, Yang Jiemian ／ 反対 DCDC, EC, ESPAS, NIC
- **conflict-war**（21世紀後半（2040〜2100年））: 主流「大国を含む武力紛争の危険が高まる」 — 支持 DCDC, George Friedman ／ 反対 DCDC, NIC, PRIO
- **space-mass-settlement**（21世紀後半（2040〜2100年））: 主流「地球の外に、地球から自立した大規模な居住地ができる」 — 支持 SpaceX ／ 反対 英国王室天文官、ケンブリッジ大学

## 時期の分岐（向きは同じで、時期が 20 年以上ずれる）

- **interstellar**（宇宙・到達）: 早い 2060年（Breakthrough Initiatives）〜 遅い 2112年（ドロシー・ジェミソン財団）、差 52 年

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 7 | 1 | 1 |
| 中国 | 7 | 0 | 2 |
| 欧州 | 9 | 2 | 0 |
| 日本 | 6 | 0 | 0 |
| その他 | 5 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 宇宙の危険から守る | 単発 | 分岐×単発 8、合意×単発 7、孤立×単発 3 | 分岐×単発 |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。前提しだいで向きが変わることを出典自身が示している。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
