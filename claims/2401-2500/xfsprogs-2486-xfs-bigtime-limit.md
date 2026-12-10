---
id: xfsprogs-2486-xfs-bigtime-limit
title: Linuxのファイルシステム XFS は拡張した時刻の形式（bigtime）でも2486年7月に上限に達する
title_en: Even with the bigtime feature, XFS inode timestamps can only reach July 2486
kind: 閾値
certainty: 確定
target_year: 2486
year_range: null
bucket: 2401-2500
scope: 世界
domain: [技術]
direction: 到達
quantity:
  value: 2486
  unit: 年（bigtimeで表せる時刻の上限、7月）
  low: null
  high: null
  baseline: bigtimeを使わない場合は2038年が上限
conditions: ファイルシステムを作るときにbigtimeの機能を有効にした場合（チェックサムの機能を切ると使えない）
scenario: null
trend_keys: [digital-time-limits]
stance: 支持
trend_keys_proposed: []
needs: [ファイルシステムの形式の移行, 長期保存のデータの時刻情報の互換性]
functions: [time-position, data-store]
tech_domains: [計算・AI・ソフトウェア, 記録・保存]
source:
  title: "mkfs.xfs(8) - Linux manual page"
  publisher: xfsprogs の開発コミュニティ（man7.org 掲載）
  publisher_type: 財団・市民団体
  region: 国際
  country: null
  year: 2021
  series: Linux man-pages project
  url: https://man7.org/linux/man-pages/man8/mkfs.xfs.8.html
  accessed: 2026-12-10
  language: en
verification: 確認済み
collected_by: ult-a
updated: 2026-12-10
---

# Linuxのファイルシステム XFS は拡張した時刻の形式（bigtime）でも2486年7月に上限に達する

## 見通し
ファイルシステム XFS を作るコマンド mkfs.xfs の説明書によると、大きな時刻の機能（bigtime）を有効にしたファイルシステムは、ファイルの時刻を 1901 年 12 月から 2486 年 7 月まで、クォータ（容量の割り当て）の期限を 1970 年 1 月から 2486 年 7 月まで扱える。2486 年 7 月より後の時刻は記録できない。

## 根拠と前提
説明書は、この機能を既定では有効にしないこと、チェックサムの機能（crc）を切ると使えないことを記している（2021 年 8 月の版）。Linux カーネルの XFS の管理文書は、古い V4 形式には 2038 年より後の時刻を記録する能力が無いことを廃止の理由の一つに挙げ、V4 のマウントの対応を 2030 年 9 月にコードから取り除く予定としている。つまり 2038 年の上限は形式の移行で 2486 年まで先送りされるが、上限そのものは残る。

## 技術・事業への含意
企業のサーバーや記録の保管で XFS を使う場合、古い形式のまま残るファイルシステムの移行と、2038 年以後の日付を扱えるかの検査の需要が 2030 年に向けて増えると考えられる。ext4（2446 年）と XFS（2486 年）で上限が違うため、長期のアーカイブでは形式をまたいだ時刻情報の保存のしかたを決めておく需要が生まれると考えられる。
