#!/usr/bin/env bash
# Post a comment on a quill issue as kl-quill[bot].
#
#   bot-comment.sh --issue 2 --body-file /tmp/reply.md
#   bot-comment.sh --issue 2 --body "一句话回复"
#   bot-comment.sh --issue 2 --body "..." --dry-run   # mint a token, print the target, post nothing
#
# Identity comes from the GitHub App, never from `gh`: `gh issue comment` posts
# as the human account, and the page would then show the maintainer answering
# themselves.
set -euo pipefail

# Everything machine-specific — app id, installation, key path, proxy — lives in
# `bot.local` next to this script (gitignored by the repo's `*.local` rule); the
# template is `bot.env.example`. Override the file with QUILL_BOT_ENV.
ENV_FILE=${QUILL_BOT_ENV:-"$(dirname "$0")/bot.local"}
if [ ! -r "$ENV_FILE" ]; then
  echo "missing $ENV_FILE: copy bot.env.example to bot.local and fill it in" >&2
  exit 2
fi
# shellcheck disable=SC1090
. "$ENV_FILE"

REPO=${QUILL_REPO:-k-l-lambda/quill}
API=${QUILL_API_URL:-https://api.github.com}
[ -n "${QUILL_APP_ID:-}" ] || { echo "QUILL_APP_ID is not set in $ENV_FILE" >&2; exit 2; }
[ -n "${QUILL_INSTALLATION_ID:-}" ] || { echo "QUILL_INSTALLATION_ID is not set in $ENV_FILE" >&2; exit 2; }
APP_ID=$QUILL_APP_ID
INSTALLATION=$QUILL_INSTALLATION_ID
KEY=${QUILL_APP_KEY:-}
PROXY=${QUILL_PROXY-}

ISSUE=''; BODY=''; BODY_FILE=''; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --issue) ISSUE=$2; shift 2 ;;
    --body) BODY=$2; shift 2 ;;
    --body-file) BODY_FILE=$2; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done
[ -n "$ISSUE" ] || { echo "--issue is required" >&2; exit 2; }
[ -n "$BODY_FILE" ] && BODY=$(cat "$BODY_FILE")
[ -n "$BODY" ] || { echo "--body or --body-file is required" >&2; exit 2; }
[ -n "$KEY" ] || { echo "QUILL_APP_KEY is not set in $ENV_FILE" >&2; exit 2; }
[ -r "$KEY" ] || { echo "private key not readable: $KEY" >&2; exit 2; }

curl_() { if [ -n "$PROXY" ]; then curl -s -x "$PROXY" "$@"; else curl -s "$@"; fi; }

b64url() { openssl base64 -A | tr '+/' '-_' | tr -d '='; }

now=$(date +%s)
header=$(printf '{"alg":"RS256","typ":"JWT"}' | b64url)
claims=$(printf '{"iat":%d,"exp":%d,"iss":"%s"}' $((now - 60)) $((now + 540)) "$APP_ID" | b64url)
signature=$(printf '%s' "$header.$claims" | openssl dgst -sha256 -sign "$KEY" | b64url)
jwt="$header.$claims.$signature"

token=$(curl_ -X POST -H "Authorization: Bearer $jwt" -H "Accept: application/vnd.github+json" \
  "$API/app/installations/$INSTALLATION/access_tokens" \
  | python3 -c 'import json,sys; print(json.load(sys.stdin).get("token",""))')
[ -n "$token" ] || { echo "could not mint an installation token" >&2; exit 1; }
tok=$(curl_ -H "Authorization: token $token" -H "Accept: application/vnd.github+json" \
  "$API/repos/$REPO/issues/$ISSUE" | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("number",""), d.get("state",""))')
set -- $tok
[ "${1:-}" = "$ISSUE" ] || { echo "issue #$ISSUE not reachable with the app token" >&2; exit 1; }

if [ "$DRY" = 1 ]; then
  echo "dry run: app token ok, issue #$ISSUE (${2:-unknown}) reachable, $(printf '%s' "$BODY" | wc -c) bytes ready"
  exit 0
fi

python3 - "$BODY" > /tmp/quill-bot-comment.json <<'PY'
import json, sys
json.dump({"body": sys.argv[1]}, sys.stdout)
PY
url=$(curl_ -X POST -H "Authorization: token $token" -H "Accept: application/vnd.github+json" \
  -d @/tmp/quill-bot-comment.json "$API/repos/$REPO/issues/$ISSUE/comments" \
  | python3 -c 'import json,sys; d=json.load(sys.stdin); print(d.get("html_url") or d.get("message",""))')
echo "$url"
