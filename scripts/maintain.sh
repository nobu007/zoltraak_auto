#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_DIR"
REPO_SLUG="nobu007/zoltraak_auto"
CMD="${1:-check}"

load_auth() {
  [ -f "$HOME/.zoltraak_env" ] && . "$HOME/.zoltraak_env"
  : "${GH_PAT:?GH_PAT is not set}"
  export GH_TOKEN="$GH_PAT"
  AUTH_B64="$(printf 'x-access-token:%s' "$GH_PAT" | base64 -w 0)"
}

case "$CMD" in
  check)
    echo "=== 1. py_compile ==="
    PYTHONPATH=. python3 -m py_compile \
      zoltraak/__init__.py \
      zoltraak/settings.py \
      zoltraak/llms/litellm_api.py \
      zoltraak/eval/eval.py \
      scripts/proxy_runner.py \
      tests/unit_tests/test_proxy_mode.py

    echo "=== 2. unit tests ==="
    PYTHONPATH=. python3 -m unittest tests/unit_tests/test_proxy_mode.py -v

    echo "=== 3. grimoires summary ==="
    python3 - << 'PY'
from pathlib import Path
root = Path("zoltraak/grimoires")
files = [p for p in root.rglob("*") if p.is_file()]
print(f"grimoires_files={len(files)} total_bytes={sum(p.stat().st_size for p in files):,}")
PY

    echo "=== 4. git status / diff stat ==="
    git status -s
    git diff --stat
    ;;
  ship)
    BRANCH="${2:?usage: maintain.sh ship <branch> <message> <pr_title> [body_file]}"
    MSG="${3:?usage: maintain.sh ship <branch> <message> <pr_title> [body_file]}"
    TITLE="${4:?usage: maintain.sh ship <branch> <message> <pr_title> [body_file]}"
    BODY_FILE="${5:-}"
    load_auth
    git checkout -B "$BRANCH"
    git config user.name "nobuo kawasaki"
    git config user.email "klvx01@gmail.com"
    if [ -n "$(git status --porcelain)" ]; then
      git add -A
      git commit -m "$MSG"
    fi
    git -c http.https://github.com/.extraheader="AUTHORIZATION: basic $AUTH_B64" push -u origin "$BRANCH"
    if [ -n "$BODY_FILE" ] && [ -f "$BODY_FILE" ]; then
      gh pr create -R "$REPO_SLUG" --base main --head "$BRANCH" --title "$TITLE" --body-file "$BODY_FILE"
    else
      gh pr create -R "$REPO_SLUG" --base main --head "$BRANCH" --title "$TITLE" --body "$MSG"
    fi
    ;;
  merge)
    PR="${2:?usage: maintain.sh merge <pr_number>}"
    load_auth
    gh pr merge -R "$REPO_SLUG" "$PR" --merge
    git -c http.https://github.com/.extraheader="AUTHORIZATION: basic $AUTH_B64" fetch origin main
    git checkout -B main origin/main
    ;;
  status)
    load_auth
    gh pr list -R "$REPO_SLUG" --state all --limit 10
    ;;
  *)
    echo "Usage: $0 {check|status|ship <branch> <msg> <title> [body_file]|merge <pr>}" >&2
    exit 2
    ;;
esac
