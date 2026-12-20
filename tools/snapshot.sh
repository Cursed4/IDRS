#!/bin/sh
# Snapshot a draft for the review panel (ops/NOTES-FROM-EGE.md, publishing gate).
#   sh tools/snapshot.sh <section> <slug> <N> <scratch-dir>
# Builds the preview (drafts included), copies the piece's sources and built page to _review/<slug>/v<N>/,
# serves the preview at http://localhost:8765/IDRS/ from <scratch-dir>, and writes the page text and
# sliced screenshots (1440px and 390px wide) to <scratch-dir>/review/<slug>/v<N>/ for the reviewers.
# For a revision of a published piece, when other drafts' data are not on the clone:
#   SNAP_BUILD=" " sh tools/snapshot.sh ...   (published pieces only)   or SNAP_BUILD="--draft <slug>"
# Needs node with playwright (pre-installed in the cloud sessions).
set -e
SEC="$1"; SLUG="$2"; N="$3"; SCR="$4"
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
python3 build.py ${SNAP_BUILD:---drafts} --out _preview --check
V="_review/$SLUG/v$N"; mkdir -p "$V"
cp "content/$SEC/$SLUG/piece.md" "content/$SEC/$SLUG/charts.json" "content/$SEC/$SLUG/values.json" "$V/"
[ -f "content/$SEC/$SLUG/company.json" ] && cp "content/$SEC/$SLUG/company.json" "$V/"
cp "_preview/$SEC/$SLUG/index.html" "$V/page.html"
mkdir -p "$SCR/serve"; rm -rf "$SCR/serve/IDRS.old"; [ -d "$SCR/serve/IDRS" ] && mv "$SCR/serve/IDRS" "$SCR/serve/IDRS.old"
cp -r _preview "$SCR/serve/IDRS"
if ! curl -s -o /dev/null "http://localhost:8765/IDRS/"; then (cd "$SCR/serve" && nohup python3 -m http.server 8765 >/dev/null 2>&1 &); sleep 1; fi
OUT="$SCR/review/$SLUG/v$N"; mkdir -p "$OUT"
node tools/review_shots.js "$SEC/$SLUG/" "$OUT"
cp "$OUT/page.txt" "$V/page.txt"
echo "snapshot: $V ; reviewer files: $OUT"
