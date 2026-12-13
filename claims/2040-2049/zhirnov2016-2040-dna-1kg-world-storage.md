---
id: zhirnov2016-2040-dna-1kg-world-storage
title: 2040年に見込まれる世界の保存の需要（約2×10^24ビット）は、DNAに書き込めば約1kgで足りる
title_en: About 1 kg of DNA would be enough to hold the world's projected storage needs in 2040 (about 2×10^24 bits)
kind: 状態
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 世界
domain: [技術]
direction: 出現
quantity:
  value: 1
  unit: kg（2040年の世界の保存の需要を蓄えるのに要るDNAの量）
  low: null
  high: null
  baseline: 論文の別の箇所では、記憶の需要（約3×10^24ビット）をフラッシュメモリで蓄えると約10^9kgのシリコンウェハーが要るとする
conditions: 2040年の世界の保存の需要を約2×10^24ビットとする論文の値と、DNA の情報の密度からの試算。同じ論文は、シリコンの供給と比べる箇所では記憶の需要を約3×10^24ビットとし、2つの値の違いを説明していない。DNA の合成と読み出しの費用・速さは問わない
scenario: null
trend_keys: [compute-demand-growth, long-term-archiving]
stance: 支持
trend_keys_proposed: ["molecular-data-storage: DNA などの分子にデータを書き込む記憶が、長期保存と大容量の記憶の一角を担うようになる"]
needs: [DNA の合成（書き込み）と読み出しの低コスト化, 分子の記憶に合わせた符号化と誤り訂正, 少ない場所と電力で大量のデータを保管する仕組み]
functions: [data-store, preserve-record, energy-efficiency]
tech_domains: [記録・保存, 医薬・バイオ]
source:
  title: Nucleic acid memory
  publisher: Victor Zhirnov・Reza M. Zadegan・Gurtej S. Sandhu・George M. Church・William L. Hughes、Nature Materials
  publisher_type: 学術
  region: 米国
  country: null
  year: 2016
  series: null
  url: https://doi.org/10.1038/nmat4594
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-13
---

# 2040年に見込まれる世界の保存の需要（約2×10^24ビット）は、DNAに書き込めば約1kgで足りる

## 見通し
Nature Materials（2016 年）の展望論文は、2040 年に見込まれる世界の保存の需要（約 2×10^24 ビット）が、DNA に書き込めば約 1 kg で満たせると試算する。論文は別の箇所で、世界の記憶の需要（約 3×10^24 ビット）をフラッシュメモリで蓄えるには約 10^9 kg のシリコンウェハーが要り、ウェハーの供給の見通しを大きく超えるとして、核酸による記憶を次の記憶媒体の候補に挙げる。

## 根拠と前提
DNA の情報の密度、保持の長さ、動作のエネルギーを、フラッシュメモリと比べた試算である。保持の長さは 10℃で水中なら約 2×10^4 年、空気中なら約 2×10^7 年と見積もり、生きた細胞の中での DNA の操作のエネルギーはフラッシュより約 1 億倍効率がよいとする。ただし細胞の中のエネルギーがそのまま製品の性能になるわけではないと著者自身が断っている。書き込み（合成）と読み出し（配列の解読）の費用と速さは今の記憶装置に遠く及ばず、この点が縮まらなければ「1 kg で足りる」は容量の上の話にとどまる。2040 年の需要は論文の中で 2 通りに書かれている。DNA の試算の箇所では保存の需要を約 2×10^24 ビット、シリコンの供給と比べる箇所では記憶の需要を約 3×10^24 ビットとし、どちらも同じ需要の見通しの図を引くが、違いの説明はない。出版社のページは開けず、PubMed Central の著者稿の本文を API 経由で確かめた。

## 技術・事業への含意
この見通しが本当なら、DNA を安く速く合成・解読する装置と試薬、分子の記憶に合わせた符号化と誤り訂正、DNA を長く安定に保つ封入の技術の需要が増えると考えられる。電力をほとんど使わずに大量の記録を保管できるため、記録の長期保存とデータセンターの省電力の両方の需要に応える媒体になりうる。いずれも出典にない推論である。
