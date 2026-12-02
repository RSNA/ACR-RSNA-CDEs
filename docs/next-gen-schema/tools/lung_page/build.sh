#!/bin/bash
# Draw the lung cancer staging page: seven section figures (SVG) and index.html, into <out_dir>.
#
# Usage: tools/lung_page/build.sh <out_dir>
#
# Preview only. Steps:
#   1. convert.py cuts six sections of 14-lung-staging-demonstration.md into per-section report files,
#      using the observations in examples/lung-staging/lung-staging.report.jsonl (the Lungs and Airways
#      section is kept as examples/lung-staging/lungs-and-airways.report.jsonl).
#   2. A side graph folder is assembled in a temporary directory: the repository's graph/*.jsonl, with the
#      provisional definitions in examples/lung-staging/graph/ laid over them. Nothing is written to graph/,
#      so `graph.py check` never sees the provisional definitions.
#   3. render.py draws each section with tools/render_report.py at --width 1900.
#   4. build_page.py writes index.html, with the guided tour (examples/lung-staging/tour.json) filled in from the
#      per-section report files and the side graph folder. The page loads assets/mark.svg and assets/logo-color.svg;
#      build_site.sh copies them in.
# Needs uv (networkx is added per run). RadLex 4.4 walks come from .cache/radlex44.json (gitignored); when it is
# missing it is extracted from .preview/radlex44/triples.parquet at the repository root.
set -euo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
NG="$(cd "$HERE/../.." && pwd)"
EX="$NG/examples/lung-staging"
OUT="$(mkdir -p "${1:?usage: build.sh <out_dir>}" && cd "$1" && pwd)"
[ -f "$NG/.cache/radlex44.json" ] || uv run -q --with duckdb python "$HERE/radlex44.py" extract
WORK="$(mktemp -d)"
trap 'rm -rf "$WORK"' EXIT
SIDE="$WORK/graph"
mkdir -p "$SIDE"
cp "$NG"/graph/*.jsonl "$SIDE/"
cp "$EX"/graph/*.jsonl "$SIDE/"
for name in "Pleura" "Mediastinum and Hila" "Bones" "Chest Wall and Soft Tissues" "Upper Abdomen" "Impression"; do
  slug=$(echo "$name" | tr 'A-Z ' 'a-z-')
  python3 "$HERE/convert.py" "$NG/14-lung-staging-demonstration.md" "$EX/lung-staging.report.jsonl" "$name" "$WORK/$slug.report.jsonl"
done
cp "$EX/lungs-and-airways.report.jsonl" "$WORK/"
cd "$NG/tools"
for slug in lungs-and-airways pleura mediastinum-and-hila bones chest-wall-and-soft-tissues upper-abdomen impression; do
  uv run -q --with networkx python "$HERE/render.py" "$SIDE" "$WORK/$slug.report.jsonl" --width 1900 > "$OUT/$slug.svg.new"
  mv "$OUT/$slug.svg.new" "$OUT/$slug.svg"
  echo "drew $slug: $(grep -o 'height="[0-9.]*"' "$OUT/$slug.svg" | head -1)"
done
# Partial views for the tour, drawn 1148 wide so a screen-sized region of them reads at full size.
for view in "$EX"/views/*.json; do
  name=$(basename "$view" .json)
  python3 -c "import json,sys; v=json.load(open(sys.argv[1])); v['report']=sys.argv[2]+'/'+v.pop('section')+'.report.jsonl'; json.dump(v,open(sys.argv[3],'w'))" \
    "$view" "$WORK" "$WORK/view-$name.figure.json"
  uv run -q --with networkx python "$HERE/render.py" "$SIDE" "$WORK/view-$name.figure.json" --width 1148 > "$OUT/view-$name.svg.new"
  mv "$OUT/view-$name.svg.new" "$OUT/view-$name.svg"
  echo "drew view-$name: $(grep -o 'height="[0-9.]*"' "$OUT/view-$name.svg" | head -1)"
done
python3 "$HERE/build_page.py" "$NG/14-lung-staging-demonstration.md" "$OUT" --work "$WORK" --tour "$EX/tour.json" --graph "$SIDE"
