# Plan: the two-plane renderer on the reviewer's shapes

**Written:** 2026-09-23 by Claude, from the decision record (S53 to S71) and an inventory of the tools. **Status:** complete, 23 September 2026. Executed by the Codex agent in the "4 codex-impl" Herdr tab; Claude reviews. **Owner approves each commit; do not commit.** Companion plan: [the cleanup onto the foundation](2026-09-23-cleanup-onto-foundation.md), executed by the Opus agent in "3 claude-impl" at the same time in the same working tree. Read the coordination section before touching any file.

## Deviations and additions during execution

- The loader is built on NetworkX at the owner's direction (S80, S81), not on the standard library as Phase 1 says.
- The pyelonephritis fixture carries the owner's restored sentence with the stone and "otherwise unremarkable" (C20); the report plane gains the `EXCEPT` relation and the grouping sweep check (S82).
- A report may be drawn in parts: `examples/<slug>.figure.json` names a report and the observations to draw; the pyelonephritis report has a left-kidney and a right-kidney figure for the book (the owner's request of 23 September).
- Where a scope target has no sided anatomy (hydronephrosis at the renal pelvis), a report may locate the observation at the containing organ; the validator notes "location coarser than scope". **CLAUDE DEFAULT**, for the owner to reverse.

## Goal

A renderer that draws one report in two planes, the **Patient Context** above the **Foundation Context** (S68), from the reviewer's definition graph plus our additions, with nothing hard-coded to one example. This is the picture every entry in the book of report patterns (D34, S70) carries. The current `render_report.py` draws the pyelonephritis picture well (D27 to D33) but reads our old graph, walks only is-a, allows no inheritance, and has the pyelonephritis ids written into it.

Two deliverables, in this order, because the cleanup plan waits on the first:

1. **A shared loader**, `tools/foundation.py`, that reads her graph and our additions and answers the questions both renderers ask.
2. **The renderer**, a rewritten `tools/render_report.py`, plus the three report fixtures and their committed pictures.

## Ground rules

- **Her graph is read-only.** `docs/next-gen-schema/alpha/graph/definition-graph.json` is the base. Nothing under `alpha/` or `draft-boundaries/` is edited, ever. Her line shapes (SHAPE.md §3 and §4; the node key `node` on every object, edges as `{"node":"Edge","id","edge","from","to","props","version"}`) are the shapes we adopt.
- **Our additions live in `docs/next-gen-schema/graph/*.jsonl`**, one object per line in exactly her shapes. Our additions can add nodes, add edges, and overlay props onto one of her edges; they never remove or rename anything of hers. The cleanup agent writes those files; this plan needs only what the three fixtures require.
- **Ids for our additions** use her prefixes from reserved blocks: `FC-9xxxxx`, `DX-9xxxxx`, `DE-9xxxxx`, `V-9xxxxx`, `MS-9xxxxx`, `EDGE-9xxxxx`; Concept and Grouping nodes keep `RDE2_` ids until the cleanup renumbers them. Anatomy is always a native RadLex id (`RID…`) or a compound sided id from the overlay (`RID1363_RID5825`), S53.
- **The dispositions are the rules** (S55 to S67), not our older documents. Where a disposition goes beyond her build, the loader implements it and the renderer shows it; the fixtures mark those places "proposed to the reviewer".
- Never write the reviewer's name into any file. The checker's denylist sweep fails the bundle.
- No time estimates anywhere. Everything runs from the repository root.

## Phase 1: the loader (deliver first, then tell Claude)

`docs/next-gen-schema/tools/foundation.py`. *Written as "standard library only"; superseded during execution: the owner told the Codex agent directly to avoid custom graph classes, so the loader is a NetworkX `MultiDiGraph` and the tools call its module functions with no adapter (decision record S80, S81).*

- [x] **Loading.** `load()` returns a `Graph` holding every node and edge from her JSON and from every `graph/*.jsonl` file. A line in our files whose `(edge, from, to)` matches one of her edges and carries `"overlay": true` merges its `props` into hers (the S58 minimum count is the first use). Duplicate node ids across files are an error, except that a node of ours may not shadow one of hers at all: that is an error too. Indexes: `by_id`, `by_type`, `out(id, edge=None)`, `in_(id, edge=None)`, `edge_by_id`.
- [x] **Relationship declarations.** `graph/relationships.jsonl` declares every edge type in use as `{"node":"RelationshipType","id":"<EDGE>","name","definition","domain":[types],"range":[types],"inverse":null|"<EDGE>","symmetric":bool,"props":[names]}`. Seed it with her 21 types from SHAPE.md §4, using her one-line definitions, her signatures as domain and range, and her "alternative term" inverses only where she declares an inverse; `HAS_COMPONENT` and `COMPONENT_OF` are **two types, not inverses** (S58). Add the types the fixtures need beyond hers: `INTERPRETED_FROM` (our report-plane use is separate; only declare what the fixtures use). Validation fails on an undeclared type, an endpoint of the wrong type, or a prop not in the list. The cleanup agent extends this file afterwards; do not add types it does not need.
- [x] **Effective definitions (S55, S56).** `effective(class_id)` returns the elements, measurements, scope, refinement rules, modalities, subspecialty, assessment schemes, components (both edges), value constraints, and family edges a class ends up with, walking `SUBTYPE_OF` upward; every inherited item carries `inherited_from`. A `HAS_VALUE_CONSTRAINT` with `defining: true` marks its element as fixed for that class (the element is still in the effective definition, as her compiled shapes do). A subtype's own binding of an element the parent already binds is the same binding narrowed, not a second element.
- [x] **Values and measurements.** `values(de_id)` returns the Value nodes in rank order; `measurement_family(ms_id)` returns the top of the family by walking `SUBTYPE_OF` among Measurement nodes (S60) and the members below it; a Measurement with no parent is its own top.
- [x] **Anatomy (S53, S66).** `tools/anatomy_overlay.py` fetches the pinned anatomic locations JSON named in [11](../next-gen-schema/11-anatomy-axis.md) (the `sources` block gives the URL pinned to its commit) into `docs/next-gen-schema/.cache/anatomic_locations.json`; add `.cache/` to `.gitignore`; record the pinned commit in the module. `ancestors(rid)` walks `unsidedRef`, `partOfRef`, and `containedByRef` upward, returning each step with the relation it used; `region(rid)` returns the overlay's `region` field, following `unsidedRef` if the sided node lacks one. Her `scripts/anatomy.json` is 35 MB and tracked; use it only as a fallback for native is-a when a RID is missing from the overlay, and say in the report whether the fallback was needed for any fixture. If the cache is missing and cannot be fetched, the anatomy functions raise a clear error; the checker must not silently pass.
- [x] **Reach (S55, the owner's one tooling requirement).** `reach(id)` returns every class whose effective definition includes anything from this node: subtypes at any depth of a class; classes that bind an element, value, or measurement directly or by inheritance. `python3 tools/foundation.py reach FC-000005` prints it. This is the "blast radius" the owner asked authoring to show.
- [x] **Check.** `python3 tools/foundation.py check` validates everything above and prints counts by type from both sources. `graph.py` is the cleanup agent's; do not edit it. Leave the old `load_graph` in `graph.py` alone until the cleanup agent removes it.
- [x] Tell Claude the loader has landed (write the message at the end of your turn; Claude relays to the cleanup agent). Do not wait for a reply before starting Phase 2.

## Phase 2: the report line shapes (the Patient Context)

One JSON Lines file per report under `docs/next-gen-schema/examples/`, named `<slug>.report.jsonl`. Keep the current shapes and add what the dispositions need. Document the shapes in a docstring at the top of `render_report.py` and in `tools/README.md`; the cleanup agent rewrites the structures document from that docstring.

```jsonl
{"report":"rep-3","text":"There is a 14 mm part-solid nodule in the right upper lobe with a 6 mm solid component."}
{"context":["FC-000005"]}
{"observation":"obs-1","subject":"FC-000007","location":"RID1303","values":{"DE-000001":"present"},"measurements":{"MS-900001":{"value":14,"unit":"mm"}},"quote":"14 mm part-solid nodule in the right upper lobe","span":[11,57]}
{"observation":"obs-2","subject":"FC-000009","location":"RID1303","values":{"DE-000001":"present"},"measurements":{"MS-900001":{"value":6,"unit":"mm"}},"quote":"6 mm solid component","span":[65,85]}
{"relation":"HAS_COMPONENT","from":"obs-1","to":"obs-2","quote":"with a"}
```

Line kinds: `report` (exactly one), `context` (optional; definition-plane classes to draw that no observation points at), `observation`, `relation`. An observation's `values` are keyed by DataElement id and hold a Value id or the value's `value` string; `measurements` are keyed by Measurement id and hold `{"value": number, "unit": string}`; `confidence` stays as loose text (S26). A relation type is any uppercase name, drawn from a style table with a neutral fallback (S24, S25 keep the list provisional); it points at no definition-plane edge (S22).

- [x] **Validation**, in this order, each failure naming the line:
  - the subject is a FindingClass, Diagnosis, or Grouping; the location is a RadLex id present in her graph or the overlay;
  - every element in `values` is in the subject's **effective** definition (inherited allowed, S55); a categorical value is one of the element's values; a value for an element fixed on that class by a defining constraint may be stated only if it equals the fixed value (S56, the equivalence check);
  - every measurement in `measurements` is either bound to the subject (effectively) or is the family top of a bound measurement (S60, S61): "14 mm" with no method lands on the family top; the unit is among the measurement's `permitted_units`;
  - the location satisfies the subject's effective scope when a walk over the overlay's unsided, part-of, and contained-by relations reaches a scope target (S53, S20 kept), **or** when a refinement rule on the class lists the location as an eligible target; the report says which of the two satisfied it;
  - a component observation (its class has a `COMPONENT_OF` edge, effectively) must be the target of a report relation from an observation whose class the edge names or a subtype of it, and it shares that observation's location unless it states its own;
  - `text[span] == quote`; relation endpoints are observation ids in the file; a `context` id is a FindingClass, Diagnosis, or Grouping.
- [x] A `--validate-only` flag that prints the findings and exits non-zero on error, for the checker.

## Phase 3: the picture

Keep every convention the owner has approved: text with colored span underlines, observation cards packed in rows with pointers from their spans, relation arcs, a rule between the planes, mini-cards for the subject classes, family edges that visibly join their cards (D31), only mentioned anatomy (D32, D33), deterministic SVG, the two-line footer, the existing palette. Change what the foundation and the dispositions require:

- [x] **Plane labels.** The upper band is titled `PATIENT CONTEXT` and the lower `FOUNDATION CONTEXT` (D35, applying S68). The footer's convention lines stay.
- [x] **No hard-coded ids.** The definition plane draws the subject classes plus the `context` classes; every family edge among drawn classes is drawn: `SUBTYPE_OF` as a guide line with its label, `HAS_COMPONENT` and `COMPONENT_OF` as two distinct arrows with their own labels, `MAY_MANIFEST_AS`, `MAY_CAUSE`, `OCCURS_WITH`, `MAY_PROGRESS_TO`, with typicality and specificity in gray where present. Remove the acute pyelonephritis ids, the fixed element pair, the fixed heavy stroke on the left kidney, and the six-color cap (use a palette of at least ten and cycle beyond it).
- [x] **Inheritance visible (S55).** On a subject mini-card, an element, measurement, or scope that the class inherits is drawn with a small "from <parent>" marker. A defining value constraint is drawn as a badge on the subtype card, `attenuation = part-solid (defining)`, in the parent's element color.
- [x] **Elements and measurements.** A categorical element box lists its values and highlights the observed one, as now. A Measurement box shows quantity kind, units, and the method line, or `method not otherwise specified` for a family top; when the observation lands on a family top and the class recommends a specific measurement (`recommended` prop on the binding, once the cleanup adds it), draw the recommendation in gray under the top (S61). A quantitative value on an observation card is drawn as number and unit.
- [x] **Anatomy forest.** Scope targets at the roots, the observed locations at the leaves, edges labeled with the relation the walk used (`unsided`, `part of`, `contained by`, `is a`), the satisfying path drawn heavier; when a refinement rule satisfied scope instead, draw the rule as a small note under the scope target naming its taxonomy root. Region is not drawn as a node; the subject card's context line shows `region: chest (derived)` from the overlay (S66).
- [x] **Components.** When two observations are joined by a component relation, their cards sit side by side and share one location trunk, so the picture shows without a caption that the component is located where its whole is.
- [x] `tools/render_report.py REPORT.jsonl > out.svg`; `--validate-only`. Screenshots with the no-sandbox Node script in [`tools/README.md`](../next-gen-schema/tools/README.md) under `.preview/two-plane/` (gitignored); iterate at least twice per fixture; leave `final-<slug>.png`.

## Phase 4: the three fixtures

- [x] **Acute pyelonephritis**, re-expressed on her ids: her striated nephrogram, perinephric fat stranding, renal enlargement, hydronephrosis if she has it, and her acute pyelonephritis diagnosis; the left kidney as the location, the renal abnormality Grouping for the right kidney only if the cleanup has delivered it (otherwise drop that sentence and say so). The picture must read as the current committed one does, with the new labels and the inheritance markers where they apply.
- [x] **Pleural effusion**, the older fixture brought to the current shapes: "Moderate left pleural effusion, in the setting of pneumonia." on her pleural effusion class, her amount element, the left pleural space as the compound sided id from the overlay (`RID1363_RID5825`, S53), and her pneumonia `MAY_CAUSE` edge in the Foundation Context.
- [x] **Part-solid nodule with its solid component** (the sentence above, the first book entry). Requires the measurement family top `MS-900001` and the overlay `min_count` from the cleanup's graph files; if they have not landed when you reach this fixture, write the two lines yourself in `graph/measurements.jsonl` and `graph/nodule.jsonl` exactly as the cleanup plan specifies them, and say so in the report so the two agents do not both write them.
- [x] Commit-ready SVGs under `diagrams/report-<slug>.svg` for all three. List in the report the three `spec_map` entries the checker needs (`examples/<slug>.report.jsonl` to `diagrams/report-<slug>.svg`, rendered by `render_report.py`); the cleanup agent owns `check_bundle.py` and adds them.

## Phase 5: the report to Claude

`.preview/briefs/two-plane-renderer.REPORT.md` (gitignored): every file touched; the loader's public functions in one table; every validation rule with the fixture line that exercises it; which fixture needed the anatomy fallback, if any; anything skipped or written on the cleanup agent's behalf; the three `spec_map` entries; a suggested commit message in the owner's format (one-line summary, three or four bullets for an outside reader). Reply in the terminal with only the path of that report.

## Done means

`python3 docs/next-gen-schema/tools/foundation.py check` reports no errors; all three fixtures validate; the three SVGs are deterministic (render twice, byte-identical); the screenshots postdate the last edit; `python3 docs/check_bundle.py` reports no new errors from files this plan owns (the checker may be mid-change by the other agent; say what you saw); `git status` shows only intended files; no file contains the reviewer's name.

## Coordination with the cleanup agent (same working tree)

| This plan owns | The cleanup plan owns |
|---|---|
| `tools/foundation.py`, `tools/anatomy_overlay.py`, `tools/render_report.py`, the initial `graph/relationships.jsonl`, `.gitignore` (the cache line), `examples/*.report.jsonl`, `diagrams/report-*.svg`, `.preview/two-plane/` | `tools/graph.py`, `tools/render_cards.py`, `tools/build_site.py`, `docs/check_bundle.py`, every other `graph/*.jsonl`, `examples/*.mat.json` and `*.tree.json`, `diagrams/mat-*.svg` and `tree-*.svg`, every document, `log.md`, `tools/README.md` beyond the report-shapes section |

If you need a change in a file the other plan owns, do not make it; put the exact change in your report and Claude relays it. Do not run `git add`, `git stash`, `git checkout`, or anything that moves the other agent's working files. Do not edit anything under `alpha/` or `draft-boundaries/`.

## Out of scope, deliberately

The mat and the tree (cleanup plan); the site (cleanup plan); the book of report patterns document itself (the owner and Claude write the entries); Lung-RADS and Fleischner content; the group finding with exemplar members (D34's second entry, needs a way to mark members as examples); certainty vocabulary (S26).
