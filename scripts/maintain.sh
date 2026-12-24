#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
cd "$REPO_DIR"
CMD="${1:-check}"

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
    [ -f "$HOME/.zoltraak_env" ] && . "$HOME/.zoltraak_env"
    : "${GH_PAT:?GH_PAT is not set}"
    AUTH_B64="$(printf 'x-access-token:%s' "$GH_PAT" | base64 -w 0)"
    git checkout -B "$BRANCH"
    git config user.name "nobuo kawasaki"
    git config user.email "klvx01@gmail.com"
    if [ -n "$(git status --porcelain)" ]; then
      git add -A
      git commit -m "$MSG"
    fi
    git -c http.https://github.com/.extraheader="AUTHORIZATION: basic $AUTH_B64" push -u origin "$BRANCH"
    python3 - "$BRANCH" "$TITLE" "$BODY_FILE" << 'PY'
import json, os, sys, urllib.request
branch, title, body_file = sys.argv[1], sys.argv[2], sys.argv[3]
body = open(body_file, encoding="utf-8").read() if body_file else ""
tok = os.environ["GH_PAT"]
ua = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
req = urllib.request.Request(
    "https://api.github.com/repos/nobu007/zoltraak_auto/pulls",
    data=json.dumps({"title": title, "head": branch, "base": "main", "body": body}).encode(),
    headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {tok}", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": ua, "Content-Type": "application/json"},
    method="POST",
)
with urllib.request.urlopen(req, timeout=20) as r:
    d = json.load(r)
    print("PR_CREATED:", d.get("number"), d.get("html_url"))
PY
    ;;
  merge)
    PR="${2:?usage: maintain.sh merge <pr_number>}"
    [ -f "$HOME/.zoltraak_env" ] && . "$HOME/.zoltraak_env"
    : "${GH_PAT:?GH_PAT is not set}"
    AUTH_B64="$(printf 'x-access-token:%s' "$GH_PAT" | base64 -w 0)"
    python3 - "$PR" << 'PY'
import json, os, sys, urllib.request
pr = sys.argv[1]
tok = os.environ["GH_PAT"]
ua = "Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
req = urllib.request.Request(
    f"https://api.github.com/repos/nobu007/zoltraak_auto/pulls/{pr}/merge",
    data=json.dumps({"merge_method": "merge"}).encode(),
    headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {tok}", "X-GitHub-Api-Version": "2022-11-28", "User-Agent": ua, "Content-Type": "application/json"},
    method="PUT",
)
with urllib.request.urlopen(req, timeout=20) as r:
    d = json.load(r)
    print("PR_MERGED:", pr, d.get("merged"), d.get("sha", "")[:7])
PY
    git -c http.https://github.com/.extraheader="AUTHORIZATION: basic $AUTH_B64" fetch origin main
    git checkout -B main origin/main
    ;;
  *)
    echo "Usage: $0 {check|ship <branch> <msg> <title> [body_file]|merge <pr>}" >&2
    exit 2
    ;;
esac
