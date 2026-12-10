# 見通しとの突き合わせ: 千年もつ記録媒体

ガラスや石英に情報を書き込み、電源も保守も無しで数百年から千年以上読める記録媒体。 放射性廃棄物の処分場の記録、文化の記録、長期の科学データの保存に使う。

## 突き合わせに使った機能

特異度は、多くの見通しに付いている機能ほど小さい（0.5〜1.5）。一致したときの重みは「重み × 特異度」。

| 機能 | 重み | 特異度 | 理由 |
|---|---|---|---|
| 記録を長く残す（`preserve-record`） | 1.0 | 1.24 | 明示、分野:記録・保存、語:長期保存・記録媒体 |
| 情報を蓄える（`data-store`） | 1.0 | 1.18 | 明示、分野:記録・保存 |

## 突き合わせに使った流れ

| 流れ | 主流の見方 | 一致した見通し |
|---|---|---|
| `long-term-archiving` | 記録を数百年〜千年残す需要が増え、そのための媒体と仕組みが広がる | 5 |
| `nuclear-waste` | 放射性廃棄物の超長期の管理と処分が続く | 7 |

合う見通しは 32 件。需要が 2 件以上の見通しで示される最初の年代: 21世紀後半（2040〜2100年）。

## 年代ごとの需要の見通し

得点は「シーズとの関係の強さ × 見通しの根拠の強さ」の合計で、起こる確率ではありません。

| 年代 | 件数 | 得点の合計 | 合意 | 分岐 | 孤立 | 主な出典の地域 |
|---|---|---|---|---|---|---|
| 21世紀後半（2040〜2100年） | 10 | 8.18 | 4 | 1 | 5 | 米国5、日本4、中国1 |
| 22世紀（2101〜2200年） | 4 | 3.13 | 0 | 0 | 4 | 欧州2、米国1、その他1 |
| 23世紀（2201〜2300年） | 2 | 1.16 | 0 | 0 | 2 | 国際1、米国1 |
| 24世紀（2301〜2400年） | 3 | 1.01 | 0 | 0 | 3 | 欧州2、米国1 |
| 25世紀（2401〜2500年） | 2 | 2.22 | 0 | 0 | 2 | 国際2 |
| 26世紀（2501〜2600年） | 3 | 2.96 | 0 | 0 | 3 | 米国2、欧州1 |
| 27世紀（2601〜2700年） | 1 | 0.63 | 0 | 0 | 1 | 欧州1 |
| 30世紀（2901〜3000年） | 2 | 1.73 | 0 | 0 | 2 | 欧州1、米国1 |
| 3000年より先（参考） | 5 | 5.33 | 3 | 0 | 2 | 米国3、欧州1、国際1 |

合う見通しが無い年代（沈黙）: 28世紀（2701〜2800年）、29世紀（2801〜2900年）

### 21 世紀後半の 10 年ごと

| 10 年 | 得点の合計 |
|---|---|
| 2040年代 | 6.24 |
| 2050年代 | 0.57 |
| 2060年代 | 0.48 |
| 2070年代 | 0.89 |

## 21世紀後半（2040〜2100年）: 上位の見通し

- [合意] 2040年に見込まれる世界の記憶の需要（約2×10^24ビット）は、DNAに書き込めば約1kgで足りる（2040年・モデル予測・Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials・米国） 得点 1.422 — 機能 data-store, preserve-record／流れ long-term-archiving — `zhirnov2016-2040-dna-1kg-world-storage`
- [孤立] Macの旧来のファイルシステムHFS Plusの日付は2040年2月6日に上限に達する（2040年・確定・アップル（Apple）・米国） 得点 1.133 — 機能 data-store — `apple-tn1150-2040-hfsplus-date-limit`
- [孤立] 生物種のゲノム情報のデータベースから全ゲノムを組み立て直し、生物種を自由に復元する技術は、日本で2042年ごろに社会的に実現すると専門家はみる（2042年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.992 — 機能 data-store, preserve-record — `nistep12-2042-species-reconstruction-from-genome`
- [孤立] SQL Serverの日時の型smalldatetimeは2079年6月6日より後の日付を表せない（2079年・確定・マイクロソフト（Microsoft）・米国） 得点 0.89 — 機能 data-store — `microsoft-sqlserver-2079-smalldatetime-limit`
- [合意] 世界の記憶の需要は2040年に約3×10^24ビットとなり、フラッシュメモリで蓄えるには予想されるシリコンウェハーの供給の10〜100倍が要る（2040年・モデル予測・Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials・米国） 得点 0.822 — 機能 data-store — `zhirnov2016-2040-memory-demand-exceeds-silicon-supply`
- [孤立] 複雑な力・熱・水・化学の条件の下で超長期に水を止める材料による放射性廃棄物の地中の最終処分の方法は、日本で2043年ごろに社会的に実現すると専門家はみる（2043年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.729 — 機能 preserve-record／流れ nuclear-waste — `nistep12-2043-radioactive-waste-disposal-sealing-material`
- [合意] 2040年には世界に蓄えたデータを通信で送りきるのに少なくとも20年かかり、記憶の量と通信の能力の差が広がる（2040年・モデル予測・米国半導体工業会（SIA）・半導体研究協会（SRC）・米国） 得点 0.707 — 機能 data-store — `sia-src-ritr2015-2040-stored-data-transfer-20-years`
- [孤立] 放射光を使って人の脳の神経のつながり（コネクトーム）を空間分解能5nmで解き明かすことは、日本で2051年ごろに社会的に実現すると専門家はみる（2051年・専門家予測・文部科学省 科学技術・学術政策研究所（NISTEP）・日本） 得点 0.57 — 機能 data-store — `nistep12-2051-human-connectome-synchrotron`

## 22世紀（2101〜2200年）: 上位の見通し

- [孤立] ファイルシステムexFATの日付は2107年までしか記録できず、2108年以後の時刻を表せない（2107年・確定・マイクロソフト（Microsoft）・米国） 得点 1.127 — 機能 data-store — `microsoft-exfat-2107-timestamp-limit`
- [孤立] フィンランドの使用済み燃料の最終処分場オンカロは2120年代まで処分を続け、その後に埋め戻して閉鎖される（2120年・準確定・World Nuclear News（世界原子力協会）・欧州） 得点 1.071 — 機能 preserve-record／流れ nuclear-waste — `wnn-2120-posiva-onkalo-closure`
- [孤立] 100年間封印された作家たちの原稿が2114年にオスロで初めて本として刊行される（2114年・計画・目標・フューチャー・ライブラリー財団（Future Library Trust）・欧州） 得点 0.829 — 機能 preserve-record — `futurelibrary-2114-publication`
- [孤立] 原子力発電所の廃炉に関わる世界の市場は、2110年までに約440兆ウォン（約4,000億ドル）に達すると韓国の政府戦略は見込む（2110年・推測・韓国 科学技術情報通信部（MSIT）・その他） 得点 0.099 — 機能 なし／流れ nuclear-waste — `innovatekorea2045-2110-nuclear-decommissioning-market`

## 23世紀（2201〜2300年）: 上位の見通し

- [孤立] ナノ秒単位の64ビット時刻は2262年4月11日に上限に達し、pandasの既定の精度ではそれより後の日時を表せない（2262年・確定・pandas 開発チーム（pandas development team）・国際） 得点 0.945 — 機能 data-store — `pandas-2262-timestamp-limit`
- [孤立] ムーアの法則がこのまま続けば、250年後（2250年ごろ）に計算機は物理法則が許す上限（1kgで毎秒10^51回の演算）に届く（2250年・推測・Seth Lloyd（マサチューセッツ工科大学（MIT））、Nature・米国） 得点 0.215 — 機能 data-store — `lloyd2000-2250-ultimate-laptop-moores-law`

## 24世紀（2301〜2400年）: 上位の見通し

- [孤立] デジタル情報の生産が年20%で伸び続けると、約340年後（2360年ごろ）に作られたビットの累計が地球の原子の数（約10^50）を上回る（2360年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.49 — 機能 data-store, preserve-record — `vopson2020-2360-digital-bits-exceed-earth-atoms`
- [孤立] 米国の低レベル放射性廃棄物の規則は、クラスB・Cの廃棄体と容器を300年（今処分する分は2320年代まで）安定させるよう求める（2325年・計画・目標・原子力規制委員会（NRC）・米国） 得点 0.281 — 機能 なし／流れ nuclear-waste — `nrc-10cfr61-2325-waste-form-300-years`
- [孤立] デジタル情報の生産が年20%で伸び続けると、約285年後（2300年ごろ）には書き込みに要る電力だけで今の世界の消費電力を上回る（2305年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.234 — 機能 data-store — `vopson2020-2305-information-power-exceeds-planetary-power`

## 25世紀（2401〜2500年）: 上位の見通し

- [孤立] Linuxの標準的なファイルシステムext4の時刻は2446年5月10日に上限に達する（2446年・確定・Linux カーネルの開発コミュニティ（kernel.org）・国際） 得点 1.108 — 機能 data-store — `kernel-ext4-2446-timestamp-limit`
- [孤立] Linuxのファイルシステム XFS は拡張した時刻の形式（bigtime）でも2486年7月に上限に達する（2486年・確定・xfsprogs の開発コミュニティ・国際） 得点 1.108 — 機能 data-store — `xfsprogs-2486-xfs-bigtime-limit`

## 26世紀（2501〜2600年）: 上位の見通し

- [孤立] 適切に作り保管したポリエステルベースの銀塩マイクロフィルムは少なくとも500年（今撮影する分は2520年代まで）もつと見積もられる（2525年・モデル予測・コーネル大学図書館（Cornell University Library）・米国） 得点 1.835 — 機能 preserve-record, data-store／流れ long-term-archiving — `cornell-2525-microfilm-500-years`
- [孤立] 米国の低レベル放射性廃棄物の規則は、クラスCの廃棄物を処分後500年（今処分する分は2520年代まで）侵入者から守るよう求める（2525年・計画・目標・原子力規制委員会（NRC）・米国） 得点 0.77 — 機能 preserve-record／流れ nuclear-waste — `nrc-10cfr61-2525-class-c-intruder-barrier`
- [孤立] 情報に質量があるとする仮説が正しく、デジタル情報が年20%で伸び続けるなら、約495年後（2500年代初め）に蓄えられた情報の質量が地球の質量の半分を超える（2515年・推測・Melvin M. Vopson（ポーツマス大学）、AIP Advances・欧州） 得点 0.356 — 機能 data-store — `vopson2020-2515-digital-mass-half-of-earth`

## 27世紀（2601〜2700年）: 上位の見通し

- [孤立] ドイツ・ハルバーシュタットで続くケージのオルガン曲の演奏が、2640年に終演を迎える（2640年・計画・目標・ジョン・ケージ・オルガン財団ハルバーシュタット（John-Cage-Orgel-Stiftung Halberstadt）・欧州） 得点 0.633 — 機能 preserve-record — `aslsp-2640-halberstadt-organ-performance-ends`

## 30世紀（2901〜3000年）: 上位の見通し

- [孤立] 2000年に鳴り始めた1000年の楽曲が、2999年の最後の瞬間に一巡を終える（2999年・計画・目標・ロングプレイヤー財団（Longplayer Trust）・欧州） 得点 1.072 — 機能 preserve-record, data-store — `longplayer-2999-thousand-year-composition`
- [孤立] 米国のウラン鉱滓の処分の基準は、閉じ込めを最長1000年（2000年前後に覆った処分地なら3000年前後まで）有効にするよう求める（3000年・計画・目標・環境保護庁（EPA）・米国） 得点 0.654 — 機能 preserve-record／流れ nuclear-waste — `epa-40cfr192-3000-uranium-tailings-1000-years`

## 3000年より先（参考）: 上位の見通し

- [合意] シリカに封じたDNAに書いたデジタル情報は、中欧の気温で2000年（4000年代初めまで）保存したのに相当する条件でも誤りなく読み出せる（4015年・モデル予測・Robert N. Grass・Reinhard Heckel・Michela Puddu・Daniela Paunescu・Wendelin J. Stark（スイス連邦工科大学チューリッヒ校（ETH Zurich））、Angewandte Chemie International Edition・欧州） 得点 1.798 — 機能 preserve-record, data-store／流れ long-term-archiving — `grass2015-4015-dna-in-silica-2000-years`
- [合意] 北極圏の永久凍土に保管された公開ソフトウェアのフィルムの記録は、1000年（3020年頃まで）もつよう設計されている（3020年・計画・目標・ギットハブ（GitHub）・米国） 得点 1.38 — 機能 preserve-record, data-store／流れ long-term-archiving — `github-3020-arctic-code-vault`
- [孤立] 海面は数千年にわたって上がり続け、温暖化を1.5℃に抑えても今後2000年で約2〜3m上昇する（4000年・準確定・気候変動に関する政府間パネル（IPCC）、日本語訳は気象庁・国際） 得点 0.867 — 機能 preserve-record — `ipcc-ar6-wg1-4000-sea-level-commitment-1p5c`
- [合意] 米国の放射性廃棄物の地下処分場WIPPは、1万年の規制の期間に向けて、閉鎖の約100年後に恒久的な警告の標識を設ける（12000年・計画・目標・環境保護庁（EPA）・米国） 得点 0.76 — 機能 preserve-record／流れ long-term-archiving, nuclear-waste — `epa-12000-wipp-permanent-markers`
- [孤立] 米テキサスの山中に置く機械式の時計が、今後1万年（12000年ごろまで）時を刻み続けるよう設計されている（12000年・計画・目標・ロング・ナウ財団（The Long Now Foundation）・米国） 得点 0.528 — 機能 preserve-record — `longnow-12000-ten-thousand-year-clock`

## 分岐している論点（不確実性。ここが signpost の候補）

- **nuclear-fission**（21世紀後半（2040〜2100年））: 主流「原子力（核分裂）による発電が増える」 — 支持 CGN, CNEA, IAEA, NISTEP, RTE, White House, インド原子力庁（DAE）（上院（Rajya Sabha）での政府の答弁）, インド政府 報道情報局（PIB）調査部（原子力庁（DAE）の発表）, 経済産業省 ／ 反対 EIA, RTE

## 出典の地域ごとの見方（21 世紀後半）

| 地域 | 支持 | 反対 | 条件付き |
|---|---|---|---|
| 米国 | 5 | 0 | 0 |
| 中国 | 1 | 0 | 0 |
| 日本 | 4 | 0 | 0 |

## 二重型付け（見通しの型 × 技術の状態）

| 機能 | 技術の状態 | 見通しの型ごとの件数 | 読み |
|---|---|---|---|
| 記録を長く残す | 空白U | 孤立×空白U 12、合意×空白U 4、分岐×空白U 1 | ワイルドカード（少数説で、技術も無い） |

## 読み方の注意

- 機能（`needs`・`functions`）は収集した担当が見通しから推した候補で、人が見直す前のもの。
- 合意は「方向のある流れ」では当たりやすく、「出来事の時期」では外れやすい。時期の分岐を必ず見る。
- 2101 年以降の見通しの多くは確定事象か推測で、モデル予測は少ない。年代が遠いほど件数の少なさ自体を情報として読む。
