---
type: Reference
title: The Canonical Graph
description: How the vocabulary is held - the reviewer's definition graph as the read-only base, our JSON Lines files as additions in her line shapes, the overlay mechanism, the status prop, the reserved identifier blocks, and the commands that check, normalize, and dump the merged graph.
tags: [next-gen-schema, graph, canonical-form, reference]
status: draft
generated: { by: ["claude-code/claude-fable-5.1", "codex/gpt-5", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: base
    resource: /docs/next-gen-schema/alpha/graph/definition-graph.json
    title: The reviewer's definition graph, the base everything reads
  - id: shape
    resource: /docs/next-gen-schema/alpha/SHAPE.md
    title: The reviewer's node types, edges, and line shapes
  - id: plan
    resource: /docs/plans/2026-09-23-cleanup-onto-foundation.md
    title: The cleanup that moved our graph onto her foundation
---

# The canonical graph

The vocabulary is one merged graph built from two sources (10 S69, S73):

- **The base** is the reviewer's definition graph, [`../alpha/graph/definition-graph.json`](../alpha/graph/definition-graph.json): her node types, her edges, her ids. It is read-only here. Nothing under `alpha/` or `draft-boundaries/` is edited by us, ever.
- **Our additions** are the JSON Lines files in this directory. They hold only what her graph does not have, written in her line shapes, and they never remove, rename, or shadow anything of hers.

The loader, `tools/foundation.py`, reads both and enforces that rule. Every picture, the site, and the checker read the merged graph.

```
python3 docs/next-gen-schema/tools/foundation.py check     # load the base and our additions, validate, count by type
python3 docs/next-gen-schema/tools/foundation.py reach <id> # every class whose effective definition includes this node
python3 docs/next-gen-schema/tools/graph.py check           # foundation.py check, plus canonical order of our files
python3 docs/next-gen-schema/tools/graph.py normalize       # rewrite our files in canonical order (never hers)
python3 docs/next-gen-schema/tools/graph.py dump            # the merged graph, her lines then ours, to stdout
```

`relationships.jsonl` keeps the order of its seed; `graph.py normalize` leaves it alone and puts the other files in canonical order.

## Files

| File | Holds |
|---|---|
| `relationships.jsonl` | one `RelationshipType` line per edge type: hers, with their domains, ranges, and props, plus ours (`SEX`, `AGE_APPLICABILITY`, `TIME_COURSE`, `INTERPRETED_FROM`) and the widenings the dispositions need (S57, S60, S67; a scheme has its elements and a value can be a subtype of another value, S143) |
| `concepts.jsonl` | the sex, age, and time-course concepts (S31), which her graph defers; modality and subspecialty are her nodes, and region is derived (S66) |
| `measurements.jsonl` | the measurement family tops (S60) and the `SUBTYPE_OF` edges from her measurements to them; measurements of normal structures scoped to their anatomy (S62) |
| `nodule.jsonl` | the minimum count on her part-solid nodule's component edge (S58) and the progression edge from pulmonary nodule to pulmonary mass (S67) |
| `pleural-effusion.jsonl` | the paired pleural effusion diagnosis (S57) with her effusion diagnoses under it, our causes where hers lacks the edge, and the pleural abnormality grouping and its tree |
| `lung-cancer-staging.jsonl` | AJCC lung cancer staging, Version 9, as an assessment scheme (S97, S143): the scheme, its T, N, M, stage group, and classification elements, each element's values, and the values that are subtypes of others (N2a and N2b under N2), and the link from lung cancer to the scheme; a package of its own for the reviewer |
| `pyelonephritis.jsonl` | the paired pyelonephritis diagnosis (S57) over her acute and chronic diagnoses and our emphysematous and xanthogranulomatous ones, the renal abnormality grouping and its tree, and the negation content for the report example |

## Line shapes

Her shapes ([SHAPE.md §3 and §4](../alpha/SHAPE.md)) are ours.

A node: `{"node": "<Type>", "id": "...", "name": "...", ..., "version": {...}}`. Types are hers (`FindingClass`, `Diagnosis`, `DataElement`, `Value`, `Measurement`, `AnatomicLocation`, `AssessmentScheme`, `AnatomicRefinementRule`, `Etiology`, `Modality`, `Subspecialty`) plus two of ours: `Grouping` (the negation sweep, S8 and S29; her build lists it as unresolved, not rejected) and `Concept` (sex, age, time course). External codes go in her `bindings` list on the node, each with `system`, `code`, `source_label`, `match`, and `source_version`; the `exactMatch` and `closeMatch` edges of the old form are retired.

An edge: `{"node": "Edge", "id": "EDGE-9xxxxx", "edge": "<TYPE>", "from": "<id>", "to": "<id>", "props": {...}, "version": {...}}`. Every edge type must be declared in `relationships.jsonl`.

A version block, on every node and edge we add, in her shape:

```json
{"number": 1, "status": "proposed", "created": "2026-09-23", "published": null, "last_modified": "2026-09-23",
 "contributors": [{"id": "AGENT-000001", "role": "author", "via": "cleanup-2026-09-23"}]}
```

A contributor is an agent or a role, never a person's name.

## Overlays

To add props to one of her edges without copying it, write a line that names her edge by `(edge, from, to)` and says so:

```json
{"node": "Edge", "edge": "HAS_COMPONENT", "from": "FC-000007", "to": "FC-000009", "props": {"min_count": 1, "status": "proposed-to-reviewer"}, "overlay": true}
```

The loader merges the overlay's `props` into hers. An overlay must match one of her edges, and it adds props; it never changes a prop she has set.

## The status prop

Every line we add may carry a status (S73): an edge in `props.status`, a node as a top-level `status` (her nodes carry no props):

| Value | Meaning |
|---|---|
| `proposed-to-reviewer` | implements a disposition that goes beyond her build and is put to her: the paired finding and diagnosis nodes (S57), the minimum count (S58), the measurement families (S60), the narrowing strength (S64), added values and wording (S65), derived region (S66), the progression edge between findings (S67) |
| `pending-confirmation` | ours, consistent with her build, awaiting joint confirmation (S49) |
| absent | ours, carried over unchanged in meaning (a grouping's tree, a node her graph lacks, standard clinical metadata) |

Pictures and dumps use it to say what is hers and what is ours pending her reply. Clinical values we authored (typicality, specificity, definitions, code choices) stay unreviewed whatever their status (10 §C).

## Identifiers

Her ids are hers. Ours come from reserved blocks in her prefixes (S72):

| Block | Used for |
|---|---|
| `FC-9xxxxx` | finding classes |
| `DX-9xxxxx` | diagnoses (`DX-900001` pleural effusion, `DX-900002` pyelonephritis) |
| `DE-9xxxxx`, `V-9xxxxx` | data elements and their values |
| `MS-9xxxxx` | measurements (`MS-900001` to `MS-900003`, the family tops) |
| `AS-9xxxxx` | assessment schemes |
| `EDGE-9xxxxx` | edges |
| `GR-9xxxxx` | grouping nodes (ours only) |
| `CN-9xxxxx` | sex, age, and time-course concepts (ours only) |

This table is the interim registry, to be renumbered when the additions merge into her specification; the loader rejects a duplicate id, and a node of ours may never shadow one of hers. The `RDE2_` space is retired. Anatomy is always a native RadLex id (`RID…`) or a compound sided id from the anatomic locations overlay (`RID1363_RID5825`), used as it is until RadLex mints real ids (S53).

## Order

Our files: nodes sorted by `id`; then edges sorted by `(edge, from, to, id)`; keys sorted within each object; compact separators; UTF-8 with no escaping. `graph.py normalize` produces exactly this and the bundle checker fails if a file drifts from it, so a diff on these files is always a semantic diff. Her file is never rewritten.

## Adding a node

1. Check that her graph does not already have it (search her names, synonyms, and bindings). If she has it, point at her id; if she has it with a prop missing, write an overlay.
2. Take the next free id in the right block, and write the node and its edges into the family's file with a version block and, where it applies, a `status`.
3. Look up its codes under the policy of [03 §2.1](../03-draft-structures.md) (mechanics in [`tools/README.md`](../tools/README.md)) and write them as `bindings`.
4. Point sex, age, and time-course edges at `concepts.jsonl`; modality and subspecialty at her nodes.
5. Run `graph.py normalize`, then `graph.py check`; regenerate any committed picture the node appears in; run the bundle checker.

## Inheritance

A subtype carries every element, measurement, and edge its parent declares, may add elements and narrow inherited values, and cannot drop an inherited element (S55, her rule). Do not copy a parent's edges onto a subtype; the loader computes the effective definition and the pictures show inherited items with a "from <parent>" marker (D36). A subtype defined by one fixed value of a parent's element carries her `HAS_VALUE_CONSTRAINT` edge to that value (S56).
