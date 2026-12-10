---
id: sia-src-ritr2015-2040-computing-energy-exceeds-world-energy
title: 今の主流の計算機のエネルギー効率のままなら、2040年に計算に要るエネルギーが世界のエネルギーの生産量を上回る
title_en: At today's mainstream system-level energy per bit, the energy required for computing would exceed the world's energy production by 2040
kind: 閾値
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2100
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 1.0e-14
  unit: J/ビット（今の主流の系でビット1回の反転に要るエネルギー。この値のままだと2040年に世界のエネルギーの生産を上回る）
  low: null
  high: null
  baseline: 実用の下限の目安とする系の値は10^-17 J/ビット、素子の理論の下限（ランダウアーの限界）は3×10^-21 J/ビット
conditions: 世界の計算の量を Hilbert・López の推計の延長とし（2040年に約5×10^23 MIPS）、命令の数とビットの反転の数の経験則から必要な反転の数を出し、系のエネルギーを1ビットあたり10^-14 Jのまま置いた場合。効率が上がれば交わる時期は遅れる
scenario: null
trend_keys: [compute-demand-growth, computing-limits]
stance: 支持
trend_keys_proposed: []
needs: [ビットあたりのエネルギーを桁で下げる素子と回路, データの移動を減らす計算の構造, 計算機の電力の確保]
functions: [compute, energy-efficiency, heat-manage]
tech_domains: [半導体・電子部品, 計算・AI・ソフトウェア]
source:
  title: "Rebooting the IT Revolution: A Call to Action"
  publisher: 米国半導体工業会（SIA）・半導体研究協会（SRC）
  publisher_type: シンクタンク
  region: 米国
  country: null
  year: 2015
  series: null
  url: https://www.semiconductors.org/wp-content/uploads/2018/06/RITR-WEB-version-FINAL.pdf
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: comm-b
updated: 2026-12-10
---

# 今の主流の計算機のエネルギー効率のままなら、2040年に計算に要るエネルギーが世界のエネルギーの生産量を上回る

## 見通し
米国半導体工業会（SIA）と半導体研究協会（SRC）の報告（2015 年）は、今の主流の計算機の系で 1 ビットの反転に要る約 10^-14 J を基準にすると、2040 年には計算に要るエネルギーが世界のエネルギーの生産量の推計を上回り、計算は持続できなくなると見る。避けるには効率を桁で上げる必要があり、系として実用の下限に近い約 10^-17 J/ビットを目標に置く。

## 根拠と前提
付録の試算で、世界の計算の能力は 2040 年に約 5×10^23 MIPS（汎用の計算は約 5×10^19 MIPS）に増えるとし、命令の数とビットの反転の数の経験則から年間の反転の数を出して、1 ビットあたりのエネルギーを掛けている。素子の理論の下限（ランダウアーの限界）は 3×10^-21 J/ビットで、基準の値との間には 6 桁ほどの開きがある。効率がこれまでのように上がり続ければ交わる時期は遅れるため、これは「今の効率のまま」の延長であり、そうならないための研究への投資を求める文脈で示された見通しである。

## 技術・事業への含意
この見通しが本当なら、ビットあたりのエネルギーを下げる低電圧の素子、メモリと計算を近づけてデータの移動を減らす構造、光による配線、専用の回路などへの需要が増えると考えられる。効率が追いつかない間は、計算機の電力と冷却の確保が計算の伸びの制約になると考えられる。いずれも出典にない推論である。
