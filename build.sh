#!/usr/bin/env bash
# Builds every report (Markdown -> DOCX).
# Usage: ./build.sh            build everything
#        ./build.sh pw-08      build only folders whose name starts with "pw-08"
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT"

command -v pandoc >/dev/null || { echo "pandoc is not installed (see README.md)"; exit 1; }
command -v python3 >/dev/null || { echo "python3 is not installed (see README.md)"; exit 1; }

FILTER="${1:-}"

for dir in pw-* end-term-*; do
  [ -d "$dir" ] || continue
  if [ -n "$FILTER" ] && [[ "$dir" != "$FILTER"* ]]; then continue; fi

  # The report is split into parts: report/*.md (concatenated in order).
  inputs=("$dir"/report/*.md)
  out="$dir/$(basename "$dir").docx"

  # build.conf: OUT_NAME (file name), PROFILE (formatting profile of common/make_reference_docx.py),
  # CSL (citation style), TOC (1/0), FILTERS (Lua filters), PRE (a command run first, e.g. figure
  # generation), POST (a command run on the built file, which is passed as $1).
  # The bibliography is references.json in the folder.
  OUT_NAME=""; PROFILE="pw6"; CSL="common/csl/ieee.csl"; TOC=1; FILTERS=""; PRE=""; POST=""
  # shellcheck disable=SC1090
  [ -f "$dir/build.conf" ] && source "$dir/build.conf"

  if [ -n "$PRE" ]; then (eval "$PRE") >/dev/null; fi
  [ -n "$OUT_NAME" ] && out="$dir/$OUT_NAME"
  ref="common/reference-$PROFILE.docx"
  [ -f "$ref" ] || python3 common/make_reference_docx.py "$PROFILE"
  toc=(--toc --toc-depth 2); [ "$TOC" = 1 ] || toc=()
  extra=(); for f in $FILTERS; do extra+=(--lua-filter "$f"); done

  pandoc "${inputs[@]}" \
    --from markdown \
    --citeproc --bibliography "$dir/references.json" --csl "$CSL" \
    --metadata link-citations=true \
    --resource-path "$dir:$dir/report" \
    --reference-doc "$ref" \
    "${toc[@]}" \
    "${extra[@]}" \
    -o "$out"
  if [ -n "$POST" ]; then (set -- "$out"; eval "$POST"); fi
  echo "built $out"
done
