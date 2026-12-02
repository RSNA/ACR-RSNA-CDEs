---
type: Playbook
title: Tools, and How to Look at the Pictures
description: Process and tooling only - what each script under tools/ does, the commands that regenerate and check the bundle, how to look up external codes for a new node, and how to rasterize or screenshot the pictures and verify hover on this machine.
tags: [next-gen-schema, tooling, process, renderer, site, checker]
status: draft
generated: { by: ["claude-code/claude-fable-5.1", "codex/gpt-5", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: graph-readme
    resource: /docs/next-gen-schema/graph/README.md
    title: The graph format the tools read
  - id: spec
    resource: /docs/next-gen-schema/09-mat-and-tree.md
    title: The display specification the renderers implement
---

# Tools, and How to Look at the Pictures

Process and tooling. Nothing here is a decision about the vocabulary or the pictures; those are in [09](../09-mat-and-tree.md) and [10](../10-decision-record-2026-09-02.md).

## The scripts

| Script | Reads | Writes | Run |
|---|---|---|---|
| `foundation.py` | her `alpha/graph/definition-graph.json` and our `graph/*.jsonl` | nothing; `check` validates the merged graph, `reach <id>` lists every class whose effective definition includes a node | `python3 docs/next-gen-schema/tools/foundation.py check` (needs NetworkX; `uv run --with networkx` if missing) |
| `anatomy_overlay.py` | the pinned anatomic locations file, fetched once into `.cache/` (gitignored) | nothing; used by the loader for scope walks and derived region | not run directly |
| `graph.py` | the merged graph through the loader, and our `graph/*.jsonl` | nothing (`check`: the loader's check plus canonical order of our files), our files in canonical order (`normalize`), the merged graph (`dump`), or the reach of a node (`reach <id>`) | `python3 docs/next-gen-schema/tools/graph.py check` |
| `requires.py` | | nothing; re-runs the calling script under `uv` with NetworkX when the interpreter lacks it | not run directly |
| `render_cards.py` | the merged graph, a `*.mat.json` or `*.tree.json` view, or `mat <id>` / `tree <id>` for any hub | one SVG | `python3 tools/render_cards.py examples/pleural-effusion.mat.json > diagrams/mat-pleural-effusion.svg` |
| `render_report.py` | a `*.report.jsonl` file | one SVG | `python3 tools/render_report.py examples/pyelonephritis.report.jsonl > diagrams/report-pyelonephritis.svg` |
| `render_doc_html.py` | one bundle document | one self-contained HTML page for publication: no external assets, links kept as plain text, pseudo-code blocks set off as definition or result graph with their marks colored, a report between `<!-- report:start -->` and `<!-- report:end -->` drawn as a report; with `--outside`, for readers outside the project, without the internal opening paragraph or the right-hand marks legend | `uv run docs/next-gen-schema/tools/render_doc_html.py 14-lung-staging-demonstration.md lung-staging-demonstration.html` |
| `lung_page/build.sh`, `lung_page/build_site.sh` | the lung staging report, its provisional definitions, and the tour content in `examples/lung-staging/` | `build.sh <out_dir>`: the seven section figures at `--width 1900`, the partial views the tour uses (`examples/lung-staging/views/`, drawn 1148 wide), and the interactive page with its guided tour; `build_site.sh`: the static site in `.preview/tour-site/` for the Cloudflare Worker in `tour/` (the page, the figures, the background page rendered with `render_doc_html.py --outside`, `_headers`, the OIDM marks) | `docs/next-gen-schema/tools/lung_page/build_site.sh` |
| `build_site.py` | everything above plus every Markdown document in the bundle and `notes/` | `site/` (gitignored) | `uv run docs/next-gen-schema/tools/build_site.py` |
| `test_render_cards.py` | the merged graph and `render_cards.py` | nothing; verifies that a subtype's mat shows inherited items marked with their source and that nothing is copied onto a subtype's own edges | `python3 docs/next-gen-schema/tools/test_render_cards.py -v` |
| `../check_bundle.py` (one level up) | the whole bundle | a report; non-zero on error | `python3 docs/check_bundle.py` |

The interim specs, `spec_to_graph.py`, and the dossier renderer `render_neighborhood.py` were retired on 23 September 2026 ([archive](../archive/2026-09-23-interim-specs/index.md)). Regenerate a committed diagram whenever a graph file or a view changes; the checker compares every committed SVG byte for byte with a fresh render and fails on drift. Run the checker before every commit.

## Report line shapes

Each `examples/<slug>.report.jsonl` file contains one JSON object per line. It has exactly one `report` line, optional `context` lines, and any number of `observation` and `relation` lines. `render_report.py` reads the merged foundation graph through NetworkX. Run `python3 docs/next-gen-schema/tools/render_report.py --validate-only docs/next-gen-schema/examples/<slug>.report.jsonl` to check the file without drawing it.

```jsonl
{"report":"rep-nodule","text":"A 14 mm part-solid nodule has a 6 mm solid component."}
{"context":["FC-000005"]}
{"observation":"obs-1","subject":"FC-000007","location":"RID1303","values":{"DE-000002":"part-solid"},"measurements":{"MS-900001":{"value":14,"unit":"mm"}},"quote":"14 mm part-solid nodule","span":[2,25]}
{"observation":"obs-2","subject":"FC-000009","measurements":{"MS-900001":{"value":6,"unit":"mm"}},"quote":"6 mm solid component","span":[32,52]}
{"relation":"HAS_COMPONENT","from":"obs-1","to":"obs-2","quote":"has a"}
```

An observation's `subject` is a FindingClass, Diagnosis, or Grouping, or an anatomic location when the structure itself is observed, measured or described (S106); such an observation is located at the structure, and an element on it must be scoped to the structure or one containing it. Its `location` is a native or compound sided anatomy id; where RadLex lacks the structure, the location is the nearest class it has and `stand_in_for` names the structure meant, pending a request to RadLex. A component may omit `location` and use its whole observation's location. `values` maps DataElement ids to Value ids or value strings. `measurements` maps Measurement ids to numeric values and permitted units. `quote` must equal `text[span[0]:span[1]]`; the end is exclusive. A flat statement carries no certainty; `certainty` flags each qualified part, keyed by DataElement or Measurement id or `location`, as `near-certain` or `possible` (S136, S141), drawn as a flag on its row of the card; the old `confidence` phrase is refused. An observation stated in another section of the report, which a line of this one points at, gives `stated_in` (the section's name) in place of `span`; it is drawn as a short dashed card, its class, location, and values on one line, with a link to `#<section>`, and brings no pointer to the definitions, no definitions, and no anatomy into this figure; lines to it from this figure's own cards (a relation, a stage's grounds) are drawn (D42). A relation has an uppercase name and names two observations in the same file. Patient relations do not point at foundation edges. `EXCEPT` runs from an absent observation to an observation at or below its location (S140). `context` lists classes to draw even when no observation uses them.

A `connection` line (S131) records contact, invasion, compression, or mass effect: `{"connection": "c-pleura", "kind": "contacts", "from": "obs-mass", "to": "RID1362", "presence": "absent", "quote": "no pleural contact", "span": [...]}`. The kind is one of contacts, invades, compresses, and exerts mass effect on (provisional); `to` is an anatomic location or an observation; an optional `certainty` flag qualifies it. A connection to a structure is drawn from the Observation down the side margin, across the rule, to the structure's card, dashed when denied; the definitions hold nothing of it.

An `assessment` line states a stage (S86, S97): `scheme` names an AssessmentScheme, `of` the observation assessed (its class must be assessed by the scheme), `values` the scheme's elements with their values, and `rests_on` the observations each value rests on, the absences included, or, for a value that comes from other values of the same stage (the stage group from T, N, and M), those elements. Its card sits beside the observation it stages, with a `RESTS_ON` arc to each ground; a value from other values is drawn as a bracket inside the card, its row saying "from T, N, M" (D41); the scheme's card and its elements, with each value's subtypes in parentheses (N2 (N2a, N2b)), are drawn in the Foundation Context. A class card labels its own anatomic scope "anatomy:" (D40, D43).

Observations underlining the same words share a split underline and one label; labels under one line of text that would overlap are moved apart sideways. In a figure with cards from other sections or a stage, related cards are kept together, and an arc between cards that are neither side by side nor directly above and below runs in the gap between rows and down a side margin instead of across cards.

`--width N` lays a figure out wider than the standard 1100 pixels, as the lung staging page does (1900): more Observation cards and class cards to a row, the anatomy across the full width when it will not fit beside the elements, and the elements in more columns. The Observation cards then sit on a grid, so the gaps between their columns run clear from top to bottom; the pointer from each Observation to its definition runs down the gap beside its card; relations between distant cards run down the same gaps; and a stage's grounds hang from one branching line per category, leaving from that category's row on the stage card. The classes joined by family edges come first among the class cards, with their arcs in the gap below the first row. The committed figures use the standard layout and are unchanged by it. In both layouts the pointer from each Observation to its definition is drawn in the Observation's color (D44); in the standard layout one from a card above the last row runs down the nearer side margin, on a lane of its own.

Validation checks the subject's inherited elements, fixed defining values, measurement family, anatomic scope, component relation, negation, and text span. A positive observation of an absent observation's class or a subtype, at or below its location, needs an `EXCEPT` relation from the absent observation. A kidney observation can be marked `location coarser than scope` when its required renal-pelvis scope has no sided anatomy id. This allowance is a Claude default for the owner to confirm or reverse. Validation reports the line number on failure and exits nonzero. The SVG labels the upper plane `PATIENT CONTEXT` and the lower plane `FOUNDATION CONTEXT`.

A `examples/<slug>.figure.json` view draws part of a report:

```json
{"kind":"figure","report":"examples/pyelonephritis.report.jsonl","title":"Pyelonephritis: the left kidney","observations":["obs-nephrogram","obs-hydronephrosis"]}
```

Pass the figure file to `render_report.py` in place of a report file. The renderer validates the whole named report, then draws only the listed observations and relations between them. It keeps the full report text, underlines only the drawn spans, and limits the Foundation Context to definitions reached by those observations. The list order sets the card order. `docs/check_bundle.py` checks each figure SVG at `diagrams/report-<slug>.svg`.

## Adding a node: looking up codes

The policy is in [03 §2.1](../03-draft-structures.md): every external code is written with the term as that ontology states it, codes are never invented, near matches are marked close, and an anatomic location's only id is its RID. The mechanics:

1. Search with the `molu` tool in the sibling repository, which queries BioPortal and UMLS. It does not read its own `.env`, so run it from that directory with the file injected:

   ```
   cd ../med-ontology-lookup && uv run --env-file=.env molu search "pleural effusion" -o RADLEX,SNOMEDCT -n 6 -f json
   ```

   `molu lookup <term or code>` auto-detects a term, a RID, a SNOMED code, or a CUI; `molu crosswalk <CUI>` walks a UMLS concept to other vocabularies; `molu children <code> -o SNOMEDCT` lists a hierarchy level.
2. Write each code as an entry in the node's `bindings` list, in her shape: `system`, `code`, `source_label` (the term as that ontology states it), `match`, and `source_version`. Take an `exact_match` hit as `exactMatch`; take a broader or narrower concept as `closeMatch` (or her `narrowMatch` and `broadMatch`) only when the graph needs the mapping now; otherwise leave the node unmapped and say so in its `note`.
3. When RadLex has no concept for a finding radiologists use (striated nephrogram, perinephric fat stranding, chylothorax so far), record it in the node's `note` as a candidate for upstream proposal; [04](../04-anatomy-gaps.md) carries the anatomy gaps, and the same treatment applies to RadLex's finding branch.
4. Modality, subspecialty, and etiology are her nodes; point at them. Region is derived from the scope and never authored. Sex, age, and time course are our provisional `CN-9xxxxx` concepts in `graph/concepts.jsonl`.

## Looking at the pictures

**Rasterize an SVG** for a quick look without a browser:

```
uv run --with cairosvg python -c "import cairosvg; cairosvg.svg2png(url='diagrams/mat-pleural-effusion.svg', write_to='/tmp/x.png', output_width=1600)"
```

cairosvg renders the static face only; hover detail and the site's click layer do not exist in a PNG.

**Screenshot a site page, and verify hover, in a real browser.** On this machine `playwright-cli` cannot launch Chromium (the kernel forbids its sandbox) and refuses `file://` URLs, so drive Playwright directly from Node with the sandbox off. The package is the one bundled with the CLI:

```js
const { chromium } = require('/home/linuxbrew/.linuxbrew/lib/node_modules/@playwright/cli/node_modules/playwright');
(async () => {
  const b = await chromium.launch({ chromiumSandbox: false, args: ['--no-sandbox'] });
  const p = await b.newPage({ viewport: { width: 1400, height: 900 } });
  await p.goto('file://' + process.cwd() + '/site/nodes/FC-000007.html');
  await p.locator('#m-FC-000009').hover();
  console.log(await p.evaluate(() => getComputedStyle(document.querySelector('#d-FC-000009')).display)); // "inline" means the hover detail is showing
  await p.screenshot({ path: '/tmp/mat.png', fullPage: true });
  await b.close();
})();
```

Save it as a `.cjs` file and run it with `node`. The hover reveal is CSS `:has()` inside the SVG, so it also works when the SVG is opened alone in a browser; it does not work when the SVG is placed as an image.

**Serve the site to another device** with a plain file server bound to one interface, never the repository root (the gitignored raw sources live there):

```
python3 -m http.server 8765 --bind <tailnet-ip> --directory site
```

## Publishing the site

The generated site is public at https://oidm-public.t3.tigrisbucket.io/cde-schema/next-gen-schema/index.html (Tigris does not redirect a directory to its index, so keep the filename in shared links). The repository itself is public, so anything derived only from committed content may be published; nothing else may.

1. Build from the committed tree, never the working tree, so uncommitted files cannot leak: export `HEAD` with `git archive` into a temporary directory and run `build_site.py` there.
2. Sweep the built site with the denylist (`grep -r -i -l -f raw_sources/denylist.txt <site>` must print nothing) and record the file count and the commit hash.
3. Upload only the contents of that `site/` directory, recursively, to `t3://oidm-public/cde-schema/next-gen-schema/` with the Tigris CLI. Do not upload anything from `raw_sources/`, `.preview/`, or scratch directories, and do not write a landing page of your own.
4. Open the entry page, one node page, and one SVG on the public URL and report what you saw.

The collaborator's viewer at `cde-schema/cde-knowledge-graph-view-v5.html` was placed there by the owner on 4 September 2026; leave it untouched. The owner says "go" before any upload.

## Dispatching a picture task to another agent

What the two rounds of 2 September 2026 taught, recorded in full in [the exploration review](../explorations/2026-09-02-diagram-alternatives/review.md): give the agent the decision record and the specification, not a prose brief; state density rules in numbers, because "no overlaps" as the success criterion produces inflated frames and shrunken type; require both examples from one design; require the agent to rasterize and look at its own output; and have it write only into its own directory under the gitignored `.preview/`, never into `docs/`.
