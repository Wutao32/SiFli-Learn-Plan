#!/usr/bin/env bash
# Refresh the Markdown export of the Huangshan Pi board BSP Repowise index.
#
# Usage:
#   ./openvela-repowiki/scripts/refresh-wiki.sh            # export existing index
#   ./openvela-repowiki/scripts/refresh-wiki.sh --update   # re-index, then export
set -euo pipefail

REPO="/home/sf/openvela/vendor/sifli/boards/sf32lb52/lckfb_huangshan_pi"
WIKI="/home/sf/SiFli-Wiki/黄山派学习计划/openvela-repowiki/wiki"

export PATH="$HOME/.local/bin:$PATH"

if [[ ! -d "$REPO/.repowise" ]]; then
  echo "error: no Repowise index at $REPO/.repowise" >&2
  echo "run: cd \"$REPO\" && repowise init . --yes --no-prose" >&2
  exit 1
fi

cd "$REPO"

if [[ "${1:-}" == "--update" ]]; then
  echo "==> repowise update"
  repowise update .
fi

TMP="$(mktemp -d /tmp/repowise-export.XXXXXX)"
trap 'rm -rf "$TMP"' EXIT

echo "==> repowise export -> $TMP"
repowise export --format markdown -o "$TMP"

echo "==> copy to $WIKI"
mkdir -p "$WIKI"
cp -f "$TMP"/*.md "$WIKI"/

echo "==> status"
repowise status | sed -n '1,25p'

echo
echo "Done. Update source-map.md: commit, date, page count."
