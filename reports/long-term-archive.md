# 見通しとの突き合わせ: 千年もつ記録媒体

ガラスや石英に情報を書き込み、電源も保守も無しで数百年から千年以上読める記録媒体。 放射性廃棄物の処分場の記録、文化の記録、長期の科学データの保存に使う。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 記録を長く残す（`preserve-record`） | 1.0 | 1.32 | 明示、分野:記録・保存、語:長期保存・記録媒体 |
| 情報を蓄える（`data-store`） | 1.0 | 1.32 | 明示、分野:記録・保存 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `long-term-archiving` | 記録を数百年〜千年残す需要が増え、そのための媒体と仕組みが広がる | 5 |
| `nuclear-waste` | 放射性廃棄物の超長期の管理と処分が続く | 14 |

合う見通しは 42 件。需要が 2 件以上の見通しで示される最初の年代: 2040年代。

## 行き先（メインのメガトレンド）

合う見通しの最初の流れの見出しが、どのメインの部品（構成）か関連かを数えた。部品がそろう年代は、部品のサブシナリオがすべて合意に達する年代で、合意にいちばん遅く達する部品（ボトルネック）が決める。合意に達しない部品があれば「—」。

| メイン | 行き先 | 合う見通し（直接・構成・関連） | 部品がそろう年代 | ボトルネック | 見方が割れる部品 |
|---|---|---|---|---|---|
| `long-term-stewardship` | 数百年〜千年先まで、廃棄物・記録・暦を管理し続ける営みが社会の仕事になる | 0・17・11 | 3000年より先（参考） | `long-term-archiving`（合意にいちばん遅く達する） | — |
| `digital-infrastructure` | 計算と通信の需要が増え続け、その基盤が電力・資源・物理の限界に合わせて作り替えられる | 0・7・7 | — | `data-traffic-growth`（通しでは合意だが、10 年ごとでは合意に届かない）、`connectivity`（通しでは合意だが、10 年ごとでは合意に届かない）、`computing-limits`（発行元が足りず、合意に達しない） | `compute-demand-growth` |
| `ai-and-automation` | AI とロボットが社会と産業の大部分に入り、仕事と働き方が作り替えられる | 0・1・6 | 2040年代 | `ai-diffusion`（合意にいちばん遅く達する）、`automation-robotics`（合意にいちばん遅く達する）、`work-transformation`（合意にいちばん遅く達する） | — |
| `frontier-science-tech` | 量子・生命工学・新しい材料・核融合などの新しい科学技術が、産業の基盤を作り替える | 0・1・4 | 2040年代 | `quantum`（合意にいちばん遅く達する）、`biotech-genomics`（合意にいちばん遅く達する）、`materials-revolution`（合意にいちばん遅く達する）、`fusion`（合意にいちばん遅く達する） | — |
| `climate-change-impacts` | 気温の上昇が続き、極端な気象・海面の上昇・暑さが暮らしと産業の前提になる | 0・1・0 | — | `climate-warming`（同じ発行元のシナリオで向きが分かれ、合意に達しない） | `climate-warming` |
| `nature-and-food` | 生物多様性・水・土壌の損失が進み、食料と水のつくり方と使い方の転換が迫られる | 0・1・0 | — | `biodiversity-loss`（発行元の間で見方が割れ、合意に達しない）、`water-stress`（同じ発行元のシナリオで向きが分かれ、合意に達しない）、`soil-degradation`（同じ発行元のシナリオで向きが分かれ、合意に達しない） | `biodiversity-loss`、`water-stress`、`soil-degradation` |
| `values-and-governance` | 価値観が多様になり、民主主義と国際協調のあり方が問い直される | 0・0・4 | — | `democracy-governance`（発行元の間で見方が割れ、合意に達しない）、`global-governance`（発行元の間で見方が割れ、合意に達しない） | `values-shift`、`democracy-governance`、`global-governance` |
| `long-life-society` | 寿命が延び、慢性の病気を抱えながら長く暮らす人が大きく増える | 0・0・3 | 2050年代 | `health-longevity`（合意にいちばん遅く達する）、`chronic-disease-burden`（合意にいちばん遅く達する）、`health-spending-growth`（合意にいちばん遅く達する） | `health-longevity`、`health-spending-growth` |
| `carbon-neutrality` | 温室効果ガスの排出が実質ゼロに近づく | 0・0・1 | — | `shipping-fuel-transition`（発行元の間で見方が割れ、合意に達しない） | `energy-transition`、`mobility-transformation`、`heavy-industry-decarbonization`、`shipping-fuel-transition`、`ccus-scale-up` |

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 2040年代 | 10 | 7.99 | 8 | 0 | 2 | 米国5、日本3、その他1、欧州1 |
| 2050年代 | 5 | 2.71 | 0 | 1 | 4 | 欧州2、中国2、日本1 |
| 2060年代 | 2 | 1.22 | 1 | 0 | 1 | 欧州1、中国1 |
| 2070年代 | 2 | 1.72 | 0 | 0 | 2 | 米国1、欧州1 |
| 2080〜2100年 | 1 | 0.25 | 0 | 0 | 1 | 欧州1 |
| 22世紀（2101〜2200年） | 4 | 3.31 | 0 | 0 | 4 | 欧州2、米国1、その他1 |
| 23世紀（2201〜2300年） | 2 | 1.28 | 0 | 0 | 2 | 国際1、米国1 |
| 24世紀（2301〜2400年） | 3 | 1.06 | 0 | 0 | 3 | 欧州2、米国1 |
| 25世紀（2401〜2500年） | 2 | 2.41 | 0 | 0 | 2 | 国際2 |
| 26世紀（2501〜2600年） | 3 | 3.14 | 0 | 0 | 3 | 米国2、欧州1 |
| 27世紀（2601〜2700年） | 1 | 0.66 | 0 | 0 | 1 | 欧州1 |
| 30世紀（2901〜3000年） | 2 | 1.84 | 0 | 0 | 2 | 欧州1、米国1 |
| 3000年より先（参考） | 5 | 5.64 | 3 | 0 | 2 | 米国3、欧州1、国際1 |

合う見通しが無い年代（沈黙）: 28世紀（2701〜2800年）、29世紀（2801〜2900年）

## 2040年代: 上位の見通し

- [孤立] 2040年に見込まれる世界の保存の需要（約2×10^24ビット）は、DNAに書き込めば約1kgで足りる（2040年・モデル予測・Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials・米国） 得点 1.522 — 機能 data-store, preserve-record／流れ long-term-archiving — `zhirnov2016-2040-dna-1kg-world-storage`
- [孤立] Macの旧来のファイルシステムHFS Plusの日付は2040年2月6日に上限に達する（2040年・確定・アップル（Apple）・米国） 得点 1.232 — 機能 data-store — `apple-tn1150-2040-hfsplus-date-limit`
- [合意] 生物種のゲノム情報のデータベースから全ゲノムを組み立て直し、生物種を自由に復元する技術は、日本で2042年ごろに社会的に実現すると専門家はみる（2042年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 1.068 — 機能 data-store, preserve-record — `nistep12-2042-species-reconstruction-from-genome`
- [合意／通し分岐] 世界の記憶の需要は2040年に約3×10^24ビットとなり、フラッシュメモリで蓄えるには予想されるシリコンウェハーの供給の10〜100倍が要る（2040年・モデル予測・Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials・米国） 得点 0.901 — 機能 data-store — `zhirnov2016-2040-memory-demand-exceeds-silicon-supply`
- [合意／通し分岐] 2040年には世界に蓄えたデータを通信で送りきるのに少なくとも20年かかり、記憶の量と通信の能力の差が広がる（2040年・モデル予測・米国半導体工業会（SIA）・半導体研究協会（SRC）・米国） 得点 0.768 — 機能 data-store — `sia-src-ritr2015-2040-stored-data-transfer-20-years`
- [合意] 複雑な力・熱・水・化学の条件の下で超長期に水を止める材料による放射性廃棄物の地中の最終処分の方法は、日本で2043年ごろに社会的に実現すると専門家はみる（2043年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.757 — 機能 preserve-record／流れ nuclear-waste — `nistep12-2043-radioactive-waste-disposal-sealing-material`
- [合意] カナダの使用済み核燃料の地層処分場は2040年代に操業を始め、燃料の搬入が始まる計画である（2045年・計画・目標・カナダ核燃料廃棄物管理機関（NWMO）・その他） 得点 0.687 — 機能 preserve-record／流れ nuclear-waste — `nwmo2026-2045-canada-repository-operations-2040s`
- [合意] 個人の脳から体験を取り出したり、脳に体験を与えたりするブレイン・マシン・インターフェースは、日本で2040年ごろに社会的に実現すると専門家はみる（2040年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.487 — 機能 data-store — `nistep12-2040-bmi-experience-extraction`

## 2050年代: 上位の見通し

- [孤立／通し合意] スイスは2050年から地層処分場「Terradura」に放射性廃棄物を置き始め、高レベル放射性廃棄物の区画の建設を2055年に始める計画である（2050年・計画・目標・スイス放射性廃棄物管理共同組合（Nagra）・欧州） 得点 0.648 — 機能 preserve-record／流れ nuclear-waste — `nagra-terradura2025-2050-first-waste-emplacement`
- [孤立] 放射光を使って人の脳の神経のつながり（コネクトーム）を空間分解能5nmで解き明かすことは、日本で2051年ごろに社会的に実現すると専門家はみる（2051年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.618 — 機能 data-store — `nistep12-2051-human-connectome-synchrotron`
- [分岐] 気候の変化のもとで、2050年までに中国の野生植物の種の9〜34%が高い絶滅の危険にさらされると中国の第4次国家報告は見込む（2050年・モデル予測・生態環境部（MEE）・中国） 得点 0.59 — 機能 preserve-record — `cn-nc4-2050-wild-plants-9-34pct-high-endangerment`
- [孤立／通し合意] IP通信量が国際エネルギー機関の技術協力の推計どおり年20%で伸び続けると、フランスのIP通信量は2020年から2050年までに200倍超に増える（2030年に約6倍の526エクサバイト）（2050年・モデル予測・フランス環境移行庁・電子通信郵便新聞流通規制機関（ADEME・Arcep）・欧州） 得点 0.585 — 機能 data-store — `ademe-arcep2023-2050-france-ip-traffic-x200`
- [孤立／通し合意] 中国は高レベル放射性廃棄物の地層処分の研究開発の指針に沿い、3段階を経て2050年までに処分場を建設する戦略をとる（国の計画の紹介）（2050年・計画・目標・中山大学（SYSU）・中国） 得点 0.271 — 機能 なし／流れ nuclear-waste — `sysu-ntrp2022-2050-china-hlw-repository-three-steps`

## 2060年代: 上位の見通し

- [孤立／通し合意] ドイツの高レベル放射性廃棄物の処分場の立地の決定は、法律の目標の2031年から遅れて2046〜2068年になり、最初の搬入は2066〜2088年になる（2068年・計画・目標・連邦放射性廃棄物処分安全庁（BASE）・欧州） 得点 0.707 — 機能 preserve-record／流れ nuclear-waste — `base-de2022-2068-repository-site-decision-delay`
- [合意／通し分岐] 中国の発電量に占める原子力の割合は2060年に18%に達する（2060年・専門家予測・中国核能行業協会（CNEA）・中国） 得点 0.509 — 機能 preserve-record — `cnea2024-2060-nuclear-generation-share-18pct`

## 2070年代: 上位の見通し

- [孤立] SQL Serverの日時の型smalldatetimeは2079年6月6日より後の日付を表せない（2079年・確定・マイクロソフト（Microsoft）・米国） 得点 0.989 — 機能 data-store — `microsoft-sqlserver-2079-smalldatetime-limit`
- [孤立／通し合意] ドイツの高レベル放射性廃棄物の最終処分場の場所が決まるのは2074年ごろまでずれ込みうる（2074年・モデル予測・ドイツ 連邦放射性廃棄物処分安全庁（BASE）・欧州） 得点 0.735 — 機能 preserve-record／流れ nuclear-waste — `base-pasta2024-2074-germany-repository-site-decision`

## 2080〜2100年: 上位の見通し

- [孤立／通し合意] スウェーデンのフォルスマルクの使用済み燃料の最終処分場は、2030年代に処分を始め、処分と並行して坑道を掘り広げて2080年代に全体を完成させる計画（2085年・計画・目標・スウェーデン核燃料・廃棄物管理会社（SKB）・欧州） 得点 0.254 — 機能 なし／流れ nuclear-waste — `skb-forsmark-2085-spent-fuel-repository-fully-extended`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] ファイルシステムexFATの日付は2107年までしか記録できず、2108年以後の時刻を表せない（2107年・確定・マイクロソフト（Microsoft）・米国） 得点 1.226 — 機能 data-store — `microsoft-exfat-2107-timestamp-limit`
- [孤立] フィンランドの使用済み燃料の最終処分場オンカロは2120年代まで処分を続け、その後に埋め戻して閉鎖される（2120年・準確定・World Nuclear News（世界原子力協会）・欧州） 得点 1.113 — 機能 preserve-record／流れ nuclear-waste — `wnn-2120-posiva-onkalo-closure`
- [孤立] 100年間封印された作家たちの原稿が2114年にオスロで初めて本として刊行される（2114年・計画・目標・フューチャー・ライブラリー財団（Future Library Trust）・欧州） 得点 0.873 — 機能 preserve-record — `futurelibrary-2114-publication`
- [孤立] 原子力発電所の廃炉に関わる世界の市場は、2110年までに約440兆ウォン（約4,000億ドル）に達すると韓国の政府戦略は見込む（2110年・推測・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.099 — 機能 なし／流れ nuclear-waste — `innovatekorea2045-2110-nuclear-decommissioning-market`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] ナノ秒単位の64ビット時刻は2262年4月11日に上限に達し、pandasの既定の精度ではそれより後の日時を表せない（2262年・確定・pandas 開発チーム（pandas development team）・国際） 得点 1.044 — 機能 data-store — `pandas-2262-timestamp-limit`
- [孤立] ムーアの法則がこのまま続けば、250年後（2250年ごろ）に計算機は物理法則が許す上限（1kgで毎秒10^51回の演算）に届く（2250年・推測・Seth Lloyd（マサチューセッツ工科大学（MIT））、Nature・米国） 得点 0.24 — 機能 data-store — `lloyd2000-2250-ultimate-laptop-moores-law`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] デジタル情報の生産が年20%で伸び続けると、約340年後（2360年ごろ）に作られたビットの累計が地球の原子の数（約10^50）を上回る（2360年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.529 — 機能 data-store, preserve-record — `vopson2020-2360-digital-bits-exceed-earth-atoms`
- [孤立] 米国の低レベル放射性廃棄物の規則は、クラスB・Cの廃棄体と容器を300年（今処分する分は2320年代まで）安定させるよう求める（2325年・計画・目標・原子力規制委員会（NRC）・米国） 得点 0.281 — 機能 なし／流れ nuclear-waste — `nrc-10cfr61-2325-waste-form-300-years`
- [孤立] デジタル情報の生産が年20%で伸び続けると、約285年後（2300年ごろ）には書き込みに要る電力だけで今の世界の消費電力を上回る（2305年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.254 — 機能 data-store — `vopson2020-2305-information-power-exceeds-planetary-power`

## 25世紀（2401〜2500年）: 上位の見通し

- [孤立] Linuxの標準的なファイルシステムext4の時刻は2446年5月10日に上限に達する（2446年・確定・Linux カーネルの開発コミュニティ（kernel.org）・国際） 得点 1.207 — 機能 data-store — `kernel-ext4-2446-timestamp-limit`
- [孤立] Linuxのファイルシステム XFS は拡張した時刻の形式（bigtime）でも2486年7月に上限に達する（2486年・確定・xfsprogs の開発コミュニティ・国際） 得点 1.207 — 機能 data-store — `xfsprogs-2486-xfs-bigtime-limit`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 適切に作り保管したポリエステルベースの銀塩マイクロフィルムは少なくとも500年（今撮影する分は2520年代まで）もつと見積もられる（2525年・モデル予測・コーネル大学図書館（Cornell University Library）・米国） 得点 1.952 — 機能 preserve-record, data-store／流れ long-term-archiving — `cornell-2525-microfilm-500-years`
- [孤立] 米国の低レベル放射性廃棄物の規則は、クラスCの廃棄物を処分後500年（今処分する分は2520年代まで）侵入者から守るよう求める（2525年・計画・目標・原子力規制委員会（NRC）・米国） 得点 0.801 — 機能 preserve-record／流れ nuclear-waste — `nrc-10cfr61-2525-class-c-intruder-barrier`
- [孤立] 情報に質量があるとする仮説が正しく、デジタル情報が年20%で伸び続けるなら、約495年後（2500年代初め）に蓄えられた情報の質量が地球の質量の半分を超える（2515年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.391 — 機能 data-store — `vopson2020-2515-digital-mass-half-of-earth`

## 27世紀（2601〜2700年）: 上位の見通し

- [孤立] ドイツ・ハルバーシュタットで続くケージのオルガン曲の演奏が、2640年に終演を迎える（2640年・計画・目標・ジョン・ケージ・オルガン財団ハルバーシュタット（John-Cage-Orgel-Stiftung Halberstadt）・欧州） 得点 0.664 — 機能 preserve-record — `aslsp-2640-halberstadt-organ-performance-ends`

## 30世紀（2901〜3000年）: 上位の見通し

- [孤立] 2000年に鳴り始めた1000年の楽曲が、2999年の最後の瞬間に一巡を終える（2999年・計画・目標・ロングプレイヤー財団（Longplayer Trust）・欧州） 得点 1.157 — 機能 preserve-record, data-store — `longplayer-2999-thousand-year-composition`
- [孤立] 米国のウラン鉱滓の処分の基準は、閉じ込めを最長1000年（2000年前後に覆った処分地なら3000年前後まで）有効にするよう求める（3000年・計画・目標・環境保護庁（EPA）・米国） 得点 0.68 — 機能 preserve-record／流れ nuclear-waste — `epa-40cfr192-3000-uranium-tailings-1000-years`

## 3000年より先（参考）: 上位の見通し

- [合意] シリカに封じたDNAに書いたデジタル情報は、中欧の気温で2000年（4000年代初めまで）保存したのに相当する条件でも誤りなく読み出せる（4015年・モデル予測・Robert N. Grass・Reinhard Heckel・Michela Puddu・Daniela Paunescu・Wendelin J. Stark（スイス連邦工科大学チューリッヒ校（ETH Zurich））、Angewandte Chemie International Edition・欧州） 得点 1.915 — 機能 preserve-record, data-store／流れ long-term-archiving — `grass2015-4015-dna-in-silica-2000-years`
- [合意] 北極圏の永久凍土に保管された公開ソフトウェアのフィルムの記録は、1000年（3020年頃まで）もつよう設計されている（3020年・計画・目標・ギットハブ（GitHub）・米国） 得点 1.465 — 機能 preserve-record, data-store／流れ long-term-archiving — `github-3020-arctic-code-vault`
- [孤立] 海面は数千年にわたって上がり続け、温暖化を1.5℃に抑えても今後2000年で約2〜3m上昇する（4000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.918 — 機能 preserve-record — `ipcc-ar6-wg1-4000-sea-level-commitment-1p5c`
- [合意] 米国の放射性廃棄物の地下処分場WIPPは、1万年の規制の期間に向けて、閉鎖の約100年後に恒久的な警告の標識を設ける（12000年・計画・目標・環境保護庁（EPA）・米国） 得点 0.791 — 機能 preserve-record／流れ long-term-archiving, nuclear-waste — `epa-12000-wipp-permanent-markers`
- [孤立] 米テキサスの山中に置く機械式の時計が、今後1万年（12000年ごろまで）時を刻み続けるよう設計されている（12000年・計画・目標・ロング・ナウ財団（The Long Now Foundation）・米国） 得点 0.553 — 機能 preserve-record — `longnow-12000-ten-thousand-year-clock`

## 分岐している論点（不確実性。ここが signpost の候補）

- **compute-demand-growth**（21世紀後半（2040〜2100年））: 主流「計算・通信とデータの需要が増え続け、データセンターと通信網の電力・資源の需要と排出が大きく増える」 — 支持 DNV, EIA, HFUT, IIASA, JST LCS, SRC, Thales Alenia Space, UJS, Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials, YNNU ／ 反対 ADEME・Arcep
- **biodiversity-loss**（21世紀後半（2040〜2100年））: 主流「生物多様性の損失が続く」 — 支持 ESPAS, IPBES, MEE, UA ／ 反対 EU, IIASA, MEE
- **nuclear-fission**（21世紀後半（2040〜2100年））: 主流「原子力（核分裂）による発電が増える」 — 支持 CEEW, CGN, CNEA, DNV, IAEA, METI, NISTEP, RTE, White House, インド原子力庁（DAE）（上院（Rajya Sabha）での政府の答弁）, インド政府 報道情報局（PIB）調査部（原子力庁（DAE）の発表） ／ 反対 EIA, RTE

## 出典の地域ごとの見方（21世紀後半（2040〜2100年））

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 6 | 0 | 0 |
| 中国 | 3 | 0 | 0 |
| 欧州 | 6 | 0 | 0 |
| 日本 | 4 | 0 | 0 |
| その他 | 1 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 記録を長く残す | 空白U | 孤立×空白U 11、合意×空白U 9、分岐×空白U 2 | ワイルドカード（少数説で、技術も無い） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 見通しの前の［ ］は合意・分岐の判定。2080 年までは 10 年ごとに判定し、2040〜2100 年をまとめた判定と違うときは「／通し」に添える（例:［孤立／通し合意］は、その 10 年を述べる発行元は少ないが、21 世紀後半を通すと合意）。分岐は 21 世紀後半を通して拾う。
- 「分岐†」は、反対がどれも支持と同じ発行元の別のシナリオ（低位・高位など）で、発行元どうしは割れていないもの。前提しだいで向きが変わることを出典自身が示している。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 行き先の「ボトルネック」は、見通しの上でいちばん遅いか、まだ合意のない部品。その部品の要求機能に当たる技術は、行き先に届く時期を左右する側に立つ。合意に達しない理由は 2 つあり、ボトルネックの欄に添えた。発行元が足りない部品は、集め足せば埋まりうる。発行元の間で見方が割れている部品は、発行元を足しても合意にならず、割れていること自体が判断の材料になる。どちらも、その変化が遅れる証拠ではない。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
