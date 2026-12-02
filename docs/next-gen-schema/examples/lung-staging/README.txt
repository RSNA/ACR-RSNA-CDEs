Inputs for tools/lung_page/build.sh, which draws the lung cancer staging page.

graph/lung-staging.jsonl holds PROVISIONAL definitions: the lung findings and diagnoses the page draws, which
are not yet in the repository's graph/. They are kept apart on purpose, so `tools/graph.py check` and the
bundle checks never load them. build.sh lays them over a temporary copy of graph/ and draws from that copy;
it never writes into graph/. The staging scheme and the relationship declarations come from graph/ itself.

  graph/lung-staging.jsonl         provisional lung finding and diagnosis definitions
  lung-staging.report.jsonl        observations of the demonstration report, by section
  lungs-and-airways.report.jsonl   the Lungs and Airways section, kept as written
  staging_ids.json                 ids already in graph/lung-cancer-staging.jsonl, left out of lung-staging.jsonl

The RadLex 4.4 extract the build uses to draw anatomy walks (labels and is-a, part-of, and contained-in links)
is too large to commit. It lives in the gitignored .cache/radlex44.json, and build.sh extracts it from
.preview/radlex44/triples.parquet at the repository root when it is missing.
