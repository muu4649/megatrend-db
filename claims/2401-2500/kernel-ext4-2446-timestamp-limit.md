---
id: kernel-ext4-2446-timestamp-limit
title: Linuxの標準的なファイルシステムext4の時刻は2446年5月10日に上限に達する
title_en: Timestamps in the Linux ext4 file system overflow after 10 May 2446
kind: 閾値
certainty: 確定
target_year: 2446
year_range: null
bucket: 2401-2500
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 34
  unit: ビット（秒を数える幅。32ビット＋拡張の2ビット）
  low: null
  high: null
  baseline: 拡張の欄を持たない128バイトのinodeでは2038年1月が上限
conditions: inodeが128バイトより大きく、時刻の拡張の欄を持つ場合
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [ファイルシステムの時刻の形式の長期の互換性, 長期保存のデータの時刻情報の移行]
functions: [time-position, data-store]
tech_domains: [計算・AI・ソフトウェア, 記録・保存]
source:
  title: "The Linux Kernel documentation: ext4 Data Structures and Algorithms - Index Nodes (Inode Timestamps)"
  publisher: Linux カーネルの開発コミュニティ（kernel.org）
  publisher_type: 財団・市民団体
  region: 国際
  country: null
  year: 2026
  series: The Linux Kernel documentation
  url: https://www.kernel.org/doc/html/latest/filesystems/ext4/inodes.html
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# Linuxの標準的なファイルシステムext4の時刻は2446年5月10日に上限に達する

## 見通し
Linux カーネルの公式文書によると、ファイルシステム ext4 は 1970 年からの秒を 32 ビットで記録する欄に、拡張の欄の 2 ビットを足して秒を 34 ビットに広げており、時刻は 2446 年 5 月 10 日まであふれない。拡張の 2 ビットの値ごとに、2038 年 1 月〜2174 年 2 月、2174 年 2 月〜2310 年 4 月、2310 年 4 月〜2446 年 5 月の範囲が割り当てられている。

## 根拠と前提
ファイルの属性を記録する inode が 128 バイトより大きく、拡張の欄を持つ場合の仕様である。128 バイトの inode では拡張の欄が無く、時刻は 2038 年 1 月にあふれる。文書は、64 ビットのカーネルが 1901〜1970 年の日付に誤った拡張ビットを使っている問題にも触れ、2310 年より前に検査ツール（e2fsck）を走らせれば直せるとしている。削除の時刻（dtime）は拡張されていない。

## 技術・事業への含意
2038 年問題はファイルの作り方によっては ext4 にも残り、拡張した形式でも 25 世紀に上限が来る。長期のアーカイブや記録管理で、ファイルシステムの時刻をそのまま証拠として使う仕組みには、形式の移行と検査の需要が続くと考えられる。ファイルシステムの形式は数十年使われ続けるため、上限を見越した設計と移行の手順が求められると考えられる。
