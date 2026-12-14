---
id: ren-applsci2021-2040-leo-debris-starlink-1-3x
title: 'Starlink の第1・第2段階（4,452機）が2026年に配備を終える前提では、2040年の低軌道の10 cm以上の物体は衛星群が無い場合の約1.3倍になり、運用後に全機を廃棄しても約1.07倍になる'
title_en: 'Assuming Starlink phases i-ii (4,452 satellites) are fully deployed by 2026, LEO objects larger than 10 cm in 2040 are about 1.3 times the no-constellation case, and about 1.07 times even with 100% post-mission disposal'
kind: トレンド
certainty: モデル予測
target_year: 2040
year_range: null
bucket: 2040-2049
scope: 宇宙
domain: [宇宙・地球, 技術]
direction: 増加
quantity:
  value: 1.3
  unit: '倍（低軌道の10 cm以上の物体の数。衛星群が無い場合との比）'
  low: null
  high: null
  baseline: '同じ年（2040年）の衛星群が無い場合を1とする'
conditions: 'Starlink の第1・第2段階の4,452機が2026年に配備を終え、設計寿命は5年。運用後の廃棄の成功率を50〜100%の4通りで比べ、100%なら約1.07倍。欧州宇宙機関の長期の進化モデル（DELTA）によるモンテカルロ計算'
scenario: null
trend_keys: [space-hazards, space-economy]
stance: 支持
trend_keys_proposed: []
needs: ['衛星群の運用後の確実な廃棄', '低軌道の衝突の監視と回避の自動化']
functions: [space-protect, sense-measure, space-operate]
tech_domains: [宇宙, センサ・計測]
source:
  title: 'The Interaction between the LEO Satellite Constellation and the Space Debris Environment（Applied Sciences 11(20): 9490）'
  publisher: '中国科学院（CAS）'
  publisher_type: 公的研究機関
  region: 中国
  country: null
  year: 2021
  series: 'Applied Sciences'
  url: https://www.mdpi.com/2076-3417/11/20/9490
  accessed: 2026-12-14
  language: en
verification: 確認済み
collected_by: hier-risk
updated: 2026-12-14
---

# Starlink の第1・第2段階（4,452機）が2026年に配備を終える前提では、2040年の低軌道の10 cm以上の物体は衛星群が無い場合の約1.3倍になり、運用後に全機を廃棄しても約1.07倍になる

## 見通し
中国科学院の国家宇宙科学センター（NSSC）の任淑儀（Shuyi Ren）らは、大規模な衛星群が今後20年の宇宙ごみの環境に与える影響を模擬し、2040年の低軌道の10 cm以上の物体は、衛星群が無い場合の約1.3倍になるとした。運用を終えた衛星をすべて落とせた場合でも約1.07倍で、要旨は衛星群の影響は打ち消せないと結論づけている。

## 根拠と前提
欧州宇宙機関の長期の進化モデル（DELTA）と米国航空宇宙局の破砕モデル（EVOLVE 4.0）を使ったモンテカルロ計算で、Starlink の第1・第2段階（4,452機、設計寿命5年、2026年に配備完了）を置いた。運用後の廃棄の成功率は50%・75%・90%・100%の4通りで、成功率が高いほど増え方は緩やかになる。約1.3倍がどの成功率のときの値かは本文に明記が無い。計画どおり約3万8,000機まで増えれば影響はさらに大きくなると述べる一方、その数値は示していない。共著者には中国人民解放軍の部隊の所属の研究者も含まれる。運用中の1,628機では、6 cm以上の物体との衝突の確率が5年間で約63%に達し、衝突を避ける操作が年に約260回要るとも見積もった。

## 技術・事業への含意
衛星の数が増えるほど、運用後の確実な廃棄と、衝突を避ける操作を自動で判断する仕組みの需要が増えると考えられる。地上と宇宙から小さな物体まで追跡する監視の網と、軌道の情報を各国・各社で共有する仕組みの需要も増えると考えられる。
