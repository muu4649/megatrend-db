---
id: zhirnov2016-2040-memory-demand-exceeds-silicon-supply
title: 世界の記憶の需要は2040年に約3×10^24ビットとなり、フラッシュメモリで蓄えるには予想されるシリコンウェハーの供給の10〜100倍が要る
title_en: Global memory demand reaches about 3×10^24 bits by 2040, and storing it in flash memory would need 10 to 100 times the projected silicon wafer supply
kind: 閾値
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 3.0e+24
  unit: ビット（2040年の世界の記憶の需要）
  low: null
  high: null
  baseline: フラッシュメモリなら約10^9kgのシリコンウェハーが要るが、ウェハーの供給の見通しは約10^7〜10^8kg
conditions: 解析者による世界の記憶の需要の推計の延長。微細化を極めたフラッシュメモリで全量を蓄え、1ビットあたりのシリコンの量をウェハーの厚さとセルの面積から出す仮定。ウェハーの供給はこれまでの伸びの延長。同じ論文は、DNA の試算の箇所では2040年の保存の需要を約2×10^24ビットとし、2つの値の違いを説明していない
scenario: null
trend_keys: [compute-demand-growth, computing-limits]
stance: 支持
trend_keys_proposed: []
needs: [シリコンを大量に使わずにビットを蓄える記憶媒体, 蓄えるデータの選別と削減の仕組み, 記憶の密度を桁で上げる技術]
functions: [data-store, resource-secure]
tech_domains: [記録・保存, 半導体・電子部品]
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

# 世界の記憶の需要は2040年に約3×10^24ビットとなり、フラッシュメモリで蓄えるには予想されるシリコンウェハーの供給の10〜100倍が要る

## 見通し
Nature Materials（15 巻, 2016 年）の展望論文は、解析者の推計として、世界の記憶（メモリとストレージ）の需要が 2040 年に約 3×10^24 ビットとなり、予想されるシリコンの供給を上回ると述べる。微細化を極めたフラッシュメモリでこれを蓄えるには約 10^9 kg のシリコンウェハーが要るのに対し、ウェハーの供給の見通しは約 10^7〜10^8 kg で、フラッシュでは賄えないとする。

## 根拠と前提
需要の値は解析者の推計による。論文の図の説明では、調査会社 IDC の報告などの実績と予測の点が「保守的な推計」と「上限」の間に入るとしている。2040 年の需要は論文の中で 2 通りに書かれており、シリコンの供給と比べるこの箇所では記憶の需要を約 3×10^24 ビット、DNA の試算の箇所では保存の需要を約 2×10^24 ビットとする。どちらも同じ図を引くが、違いの説明はない。必要なシリコンの量は、フラッシュのセル 1 つあたりの面積とウェハーの厚さから出している。データの伸びが鈍る場合や、セルを何層にも積み重ねて 1 ビットあたりのシリコンが大きく減る場合には、差は縮むと考えられる。出版社のページは開けず、PubMed Central の著者稿の本文を API 経由で確かめた。

## 技術・事業への含意
この見通しが本当なら、シリコンを大量に使わずにビットを蓄える媒体（DNA などの分子の記憶、ガラス、磁気テープ）と、蓄えるデータを選んで減らす仕組みの需要が増えると考えられる。記憶の密度を桁で上げる素子・積層の技術と、ウェハーの製造能力の確保も課題になると考えられる。いずれも出典にない推論である。
