#!/bin/zsh
# 見通しを足したあとにまとめて実行する: YAML 修正 → 検査・一覧 → テスト → commit・push
# 使い方: scripts/publish.sh "コミットの 1 行目"
set -u
cd "$(dirname "$0")/.."
msg="${1:-見通しの追加 $(date +%Y-%m-%d)}"
py=.venv/bin/python

$py scripts/fix_yaml.py || { echo "中止: YAML を直せない見通しがあります"; exit 1; }
$py scripts/check.py --index --quiet || { echo "中止: 検査で誤りが見つかりました"; exit 1; }
$py -m pytest -q >/dev/null || { echo "中止: テストが通りません"; exit 1; }

if [[ -z "$(git status --porcelain)" ]]; then
  echo "変更はありません"
else
  git add -A
  git commit -q -m "$msg

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" || { echo "中止: commit に失敗"; exit 1; }
  git push -q origin main || { echo "中止: push に失敗"; exit 1; }
  echo "push しました: $(git log -1 --format='%h %s')"
fi

# 手元だけの後処理（検索用アプリへの取り込みなど）。git には入れない
if [[ -x scripts/local_hook.sh ]]; then
  scripts/local_hook.sh || echo "注意: scripts/local_hook.sh が失敗しました"
fi
