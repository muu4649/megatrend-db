---
id: bsi-qcstatus2024-2040-crqc-within-16-years
title: ドイツ連邦情報セキュリティ庁の2024年の評価では、今の暗号を破れる量子計算機は遅くとも16年以内（2040年まで）に実現できる見込みが高く、誤り訂正などの見立てが確かめられれば10年に縮みうる
title_en: The 2024 assessment for Germany's Federal Office for Information Security finds that a cryptographically relevant quantum computer is likely to be feasible within a maximum of 16 years (by 2040 or earlier), possibly within 10 years if current error-correction heuristics and hardware are verified
kind: 事象
certainty: 専門家予測
target_year: 2040
year_range: [2034, 2040]
bucket: 2040-2049
scope: 世界
domain: [技術, 政治]
direction: 出現
quantity: null
conditions: 2024年の評価からの年数。16年は控えめな見立てで、誤り訂正と誤りの抑制の今の経験則と量子計算機の装置が十分に確かめられれば10年（2034年ごろ）に縮みうる
scenario: null
trend_keys: [quantum, cyber-security]
stance: 支持
trend_keys_proposed: []
needs: [耐量子暗号への移行, 暗号の資産の棚卸しと切り替えやすい設計, 長く秘密を守るべきデータの保護]
functions: [secure-info, compute]
tech_domains: [計算・AI・ソフトウェア, 通信・ネットワーク]
source:
  title: Status of quantum computer development（2024年の改訂版。EU の耐量子暗号への移行の工程表で引用）
  publisher: ドイツ連邦情報セキュリティ庁（BSI）
  publisher_type: 政府
  region: 欧州
  country: ドイツ
  year: 2024
  series: A Coordinated Implementation Roadmap for the Transition to Post-Quantum Cryptography
  url: https://ec.europa.eu/newsroom/dae/redirection/document/117507
  accessed: 2026-12-14
  language: en
verification: 一部未検証
collected_by: hier-frontier
updated: 2026-12-14
---

# ドイツ連邦情報セキュリティ庁の2024年の評価では、今の暗号を破れる量子計算機は遅くとも16年以内（2040年まで）に実現できる見込みが高く、誤り訂正などの見立てが確かめられれば10年に縮みうる

## 見通し
ドイツ連邦情報セキュリティ庁（BSI）の依頼で2017〜2020年に行われ、2024年に改訂された調査「量子計算機の開発の状況」は、今の暗号を破れる量子計算機が遅くとも16年以内、つまり2040年までに実現できる見込みが高いと評価した。誤り訂正と誤りの抑制の今の経験則と、量子計算機の装置が十分に確かめられれば、この期間は10年（2034年ごろ）にまで縮みうるとする。

## 根拠と前提
EU の加盟国が欧州委員会の支えを受けて2025年6月にまとめた「耐量子暗号への移行の協調した工程表」が、この BSI の評価を引用し、移行の時期を決める根拠にしている。その工程表の本文で数値を確かめたが、BSI の調査の本体は開けておらず（BSI のサイトに接続できなかった）、版の番号と著者は確かめていない（未検証）。工程表は、加盟国が2026年末までに移行の戦略に着手し、重要度の高い用途は2030年末まで、できる限り多くの仕組みは2035年までに耐量子暗号へ移すよう勧めている。量子計算機の開発が停滞すれば、時期は後ろへずれる。

## 技術・事業への含意
この見通しが本当なら、2030年代のうちに、公開鍵の暗号を耐量子暗号へ置き換える作業、暗号の使われ方の棚卸し、暗号を切り替えやすい設計の需要が政府・金融・重要インフラで大きく増えると考えられる。いま暗号化して送っているデータが後で解読される危険に備え、長く秘密を守るべきデータの保護を見直す需要も生まれると推測される。いずれも収集担当の推論である。
