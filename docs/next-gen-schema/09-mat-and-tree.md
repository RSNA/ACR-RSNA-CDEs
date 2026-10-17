---
type: Draft Specification
title: The Mat and the Tree
description: The current display grammar for the vocabulary's generated pictures - the mat (one context object, one hop out, cards in relationship containers, no wires) on class, element, measurement, and anatomy hubs, the tree (an is-a outline of mini-cards), and the two-plane report picture - with the card frame, inherited markers and defining badges, containers, edge boxes, codes, density, hover and click layers, and tooling.
tags: [next-gen-schema, display, diagrams, mat, tree, cards, renderer]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5.1", "codex/gpt-5", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: decisions
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record every rule here cites by number
    author: "human:talkasab"
  - id: renderer
    resource: /docs/next-gen-schema/tools/render_cards.py
    title: The renderer that implements this specification
  - id: explorations
    resource: /docs/next-gen-schema/explorations/2026-09-02-diagram-alternatives/review.md
    title: The alternatives tried before this design, and what each contributed
---

# The Mat and the Tree

**Status:** Draft, implemented; revised 23 September 2026 for the cleanup onto the reviewer's foundation (S69): the pictures now read her definition graph plus our additions, show inheritance (D36), and draw mats on element, measurement, and anatomy hubs (S74). This is the current state of how the vocabulary is drawn. It is a *display* specification: it says nothing about what the vocabulary is (that is [03](./03-draft-structures.md) and [07](./07-relationship-family.md)) or about the facts in any example (that is [08](./08-worked-examples.md)). Every rule cites its decision in [10](./10-decision-record-2026-09-02.md), where the owner's decisions are marked apart from Claude's proposals and defaults.

## 1. Two pictures

**What they are for.** The committee that has to approve the vocabulary is made of radiologists, not ontologists. A picture earns its place when one of them can look at a real clinical family and, in under a minute, either agree that the model says what they believe or point at the thing that is wrong. The picture is an argument to be argued with, not decoration, and every rule below serves that. (Claude's framing, carried over from the first brief; the owner's own framing is the tabletop card deck of D4.)

There are two generated pictures, and they split cleanly (D7):

- **The mat** is the view of one object, the *context object*, one hop out. It is what a node's page on the site shows, and what a worked example shows when the context object is the family's hub.
- **The tree** is the zoomed-out is-a view of a family: an outline of mini-cards, indented by subsumption, rooted at a grouping node.

Both are deterministic SVG generated from the merged graph, her definition graph plus our additions ([graph README](graph/README.md)), by `tools/render_cards.py`, driven by a view file that names only the kind and the hub. Committed copies live under `diagrams/` and are byte-checked by the bundle checker. The site regenerates them for every node at build time (D26).

## 2. The mat

### 2.1 The mat is the context object

The page is about one object. That object is drawn in full. Everything connected to it is brought onto the mat as a card, and the cards sit in dotted containers whose label is the relationship to the context object (D5). The mat reaches one hop: a card's own connections to third parties are available on hover, but the third parties do not get cards (D6). The picture should feel like cards assembled on a canvas, with each card's important information on its face or one hover away (D4).

### 2.2 Mini-cards

A card brought onto the mat shows its name, its kind, and its own id, and nothing else on its face (D16). Where the object lives is a fact about that object, shown on its own mat and in its hover detail, never beside its mini-card in a container (D23). Mini-cards tile three across.

```
┌ empyema                        ┐
│ DIAGNOSIS · DX-000011          │
└────────────────────────────────┘
```

### 2.3 The context object's frame

Every card of every kind has the same zones in the same places, like the printed frame of a trading card; an empty zone is still drawn (D15). Top to bottom:

```
╔══ part-solid pulmonary nodule ═════════════════════ FINDING · FC-000007 ═╗   1 title: name; kind · own id
║ (attenuation = part-solid (defining))                                     ║     defining or fixed values as badges
║ ⌂ RID1301 “lung” · required · region               from pulmonary nodule  ║   2 anatomy: effective scope, strength, kind
║   refined to descendants of RID34694 “lobe of lung” (root excluded)       ║     and any refinement rule
║ A pulmonary nodule containing both a solid and a ground-glass component.  ║   3 text: definition, synonyms, note
║ ELEMENTS                                                                  ║   4 elements, then measurements
║  pulmonary margin     DE-000039  single-select  smooth · lobulated · …   ║
║  from pulmonary nodule                                                    ║
║ MEASUREMENTS                                                              ║
║  single spatial dimension, method not otherwise specified  MS-900001 …   ║
║                              recommended: mean diameter MS-000003         ║
║ ░ A KIND OF ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ ║   5 containers (§2.4)
║ ░ HAS COMPONENT ░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░ ║
║ RadLex RID50152 “part-solid pulmonary nodule”                             ║   6 codes
╠══════════╤═════════╤══════════════╤═════════╤═════════╤═════════╤═════════╣   7 stat row
║ MODALITY │ REGION  │ SUBSPECIALTY │ SEX     │ AGE     │ COURSE  │ ETIOLOGY║
╚══════════╧═════════╧══════════════╧═════════╧═════════╧═════════╧═════════╝
```

1. **Title line.** Name at left; kind and own id at right (D10). Below the name, a badge for each value constraint the class carries, directly or by inheritance: `attenuation = part-solid (defining)` for a defining constraint, `(fixed)` for a necessary one (S56). A node of ours carries its status at the right, `ours · proposed to reviewer` (S73).
2. **Anatomy line.** The effective scope: each `SCOPED_TO` target as its RID with its term, its strength, and its kind, with "from <parent>" when inherited (D36, reversing the display side of S13 and C18 under S55). A refinement rule is one line under the scope naming its taxonomy root and whether the root is included. An anatomic location carries one id, the RID (S12).
3. **Text.** Definition, then synonyms, then any criterion or note.
4. **Elements and measurements.** Two tables from the effective definition. An element row: name, id, single- or multi-select (declared on the element, S63), and the values, the first few and an ellipsis (D14). A narrowed binding lists only the permitted subset, marked "narrowed" with its strength when present (S64); a modality restriction reads "on CT only". An element fixed by a constraint is not offered as a choice; its badge is in the title. A measurement row: name, id, quantity kind, units, and the method or "not otherwise specified"; a family top bound with a recommended specific measurement shows the recommendation beneath in gray (S61). Inherited rows carry "from <parent>" under the name. Presence is an ordinary row (S9).
5. **Containers.** §2.4.
6. **Codes.** From the node's `bindings`, last, never in the title (D13); each with its term (D11), close, narrower, or broader matches marked.
7. **Stat row.** Seven fixed cells, always the bottom of the card: modality, region, subspecialty (D19), sex, age, course, etiology. Region is derived from the effective scope through the overlay and drawn as `thorax (derived)` (S66). Items inherited from a parent sit under a gray "from <parent>" line. "—" when the cell has no value; a missing modality means no information, never "all" (S47).

### 2.4 Containers and edge boxes

A container is one relationship read from the context object's side. Order, fixed; empty containers vanish (D24):

1. a kind of · 2. kinds of · 3. has component · 4. component of · 5. manifests as · 6. may represent · 7. may be caused by · 8. may cause · 9. progresses to · 10. progresses from · 11. occurs with · 12. assessed by · 13. assesses

Has component and component of are two containers, not a pair of inverses (S58): a class shows "has component" when a `HAS_COMPONENT` edge leaves it and "component of" when a `COMPONENT_OF` edge leaves it, so a complex renal cyst's mat does not claim it has a mural nodule. Progresses to and from apply to findings too (S67). Containers show the hub's own edges; inheritance is shown in the frame (§2.3). The containers "may have component", "may be component of", and "may be related to" were retired with their edges on 23 September.

"Located in" is not a container; it is the anatomy line.

An edge that carries typicality or specificity draws as an **edge box**: a dotted bounding box around the mini-card, with those two values, in gray, riding the bottom border (D9). A component edge with a minimum count adds "at least n" there (S58). Nothing else goes on an edge: no notes, no status, no edge ids (D9, D18). Those are in the hover detail.

```
╭╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╮
╎ ┌ striated nephrogram     FINDING · FC-000026 ┐ ╎
╎ └─────────────────────────────────────────────┘ ╎
╰╌╌ frequent · highly suggestive ╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╌╯
```

### 2.5 No wires

Containment and containers replace edges. The mat has no wires and no arrowheads (D8). The arrow problem of the earlier renderer (D3) is therefore not solved but removed.

### 2.6 Hover

Every mini-card has a hover detail: a more detailed mini-card, not the full mat (D17). It carries the status when the node is ours, the definition, the effective anatomy line, synonyms, the names of the effective elements and measurements, up to six of the card's own connections to third parties with their typicality and specificity, the mappings with terms, and a one-line stat summary. The reveal is CSS inside the SVG, so it works when the SVG is opened alone in a browser and when it is inline in a page; it does not work when the SVG is placed as an image (as on GitHub), where the minimal face has to stand on its own (D16, D26).

## 3. Codes

Codes appear everywhere a node appears, taken from the node's `bindings`, and a code is never shown without its preferred term (D11). They go about one level down: the class and the element carry codes; the element's values do not appear with codes on the mat (D12). Close matches are marked "(close)". Anatomic locations show their RID and nothing else (S12).

## 4. Inheritance is shown, and marked

**Reversed on 23 September 2026 (D36, applying S55).** Under the reviewer's rule, which the owner took on 16 September, a subtype carries every element, measurement, and edge its parent declares. The mat therefore draws the effective definition that the loader computes: inherited scope, elements, measurements, and context appear on the subtype's mat, each with a "from <parent>" marker, and nothing is copied onto the subtype's own edges (the renderer's tests assert both). The rule this replaced, from 9 September: the renderer read `SCOPED_TO` and each context edge only from the object drawn, a missing edge rendered as unset, and a subtype needing its parent's scope had it asserted again (S3; S13 rejected; the copies were C18, now removed from the graph).

**Mats on other hubs** (S74). `render_cards.py mat <id>` works for any node:

- **A DataElement** shows its values in rank order with the element's select cardinality, its scope and modalities, the classes that bind it (edge boxes mark narrowing), and the classes that fix one of its values.
- **A Measurement** shows its quantity kind, units, and method or "not otherwise specified", its family (a kind of, kinds of, siblings), the classes that bind it or recommend it, what is interpreted from it, and its components (S60, S61).
- **An AnatomicLocation** shows what is scoped to it (findings, diagnoses, groupings, elements, and measurements, the discovery query of S62) and its neighbours in the anatomic locations overlay: unsided, left, right, part of, contained by (S53). Anatomy the graph only references is named from the overlay.
- Any other node shows, per edge type, what points at it.

## 5. Density

The layout is tight: base type 15 px, small text 12.5 px, titles 24 px, and nothing below 12 px (SVG units; about 11 px as rendered on the site at full page width). Mini-cards are 50 px tall and tile three across; tree rows are the card height plus 16 px, the clearance the tree page's relationship labels need above and below a card (§6). One-line stat cells grow only when a cell holds several values. Whitespace is not a way to avoid overlap (D20).

## 6. The tree

The tree is an outline of mini-cards: one mini-card per row, indented by subsumption, rooted at a grouping node or at any finding, diagnosis, or measurement, every descendant included, a subtype's defining value in gray after its name, with thin guide lines from a parent's left edge to its children. Nothing else is drawn statically: no relationship edges, no labels (D21). Each row has the same hover detail as on the mat.

On the site, the tree page adds a click layer (D22): clicking a card draws a dotted edge box (§2.4) around every related card in the visible tree — the relationship in uppercase riding the box's top border, any typicality and specificity in gray on the bottom border, the selected card itself in a solid dark box — and hovering a card previews the same boxes until the pointer leaves. The detail panel (the relationships with their typicality and specificity, plus a fuller card with anatomy, mappings, and stats; names clickable to walk the tree) sits in a sticky column to the right of the diagram, falling back below it on narrow screens; rows are 66 px tall (card plus 16 px) so the border labels fit between rows. The committed SVG is the fully expanded outline with no relationships on it, which is what a static image can honestly carry (D26).

## 7. The report picture

The report picture places the report text at the top, its Observations and their relations beneath it in the upper band, titled **PATIENT CONTEXT**, and the definitions they point into in the lower band, **FOUNDATION CONTEXT** (S68, D35). Each Observation points to its subject class, its location, its element values, and its measurements. The Foundation Context shows the subject classes with their family edges, and an anatomy walk from each observed location up to a scope target through the anatomic locations overlay's relations (unsided, part of, contained by, and native is-a), with the satisfying path drawn heavier; when a refinement rule satisfied the scope instead, the rule is a note under the target (S53, D27 to D33). `tools/render_report.py` validates the text anchors and every vocabulary pointer against the effective definition before it draws the deterministic SVG from the JSON Lines fixture. Its line shapes are in its docstring; the fixtures are in `examples/*.report.jsonl` ([08 §4](./08-worked-examples.md)). A report may also be drawn in parts: a figure view, `examples/<slug>.figure.json`, names a report and the Observations to draw; the whole text stays at the top with only the drawn spans colored, the Foundation Context shows only what those Observations reach, and validation still runs on the whole report. The drawing itself follows the picture grammar approved on 3 September (header bands, tinted name-and-value rows, curved labeled arrows, compact mini-cards, anatomy and elements side by side); the rework of 24 September restored it after a rewrite had lost it (S83). Validator findings never appear on the cards.

## 8. Tooling

| Piece | Where |
|---|---|
| Loader | `tools/foundation.py`: her definition graph plus `graph/*.jsonl`, the effective definition of a class, measurement families, reach; the renderers call its functions on the NetworkX graph it loads, with no adapter (S81) |
| Renderer | `tools/render_cards.py`; `mat <id>` for any hub and `tree <id>`, or a view file |
| Report renderer | `tools/render_report.py`; a text-anchored `*.report.jsonl` file in, deterministic two-plane SVG out; `--validate-only` for the checks alone |
| View files | `examples/*.mat.json`, `examples/*.tree.json`: `{"kind", "hub"}` |
| Committed pictures | `diagrams/mat-*.svg`, `diagrams/tree-*.svg`, byte-checked by `docs/check_bundle.py` |
| Site | `tools/build_site.py` renders a page for every node, saying which source it comes from, with a mat on every class, element, measurement, and anatomy page; a tree page with the click layer for every tree view; and a page for every report fixture with a committed picture |
| Object dossiers | retired 23 September 2026 with their six specs ([archive](archive/2026-09-23-interim-specs/index.md), S74); mats on element, measurement, and anatomy hubs replace them |

## 9. What this replaced

The column-and-curve constellation renderer of 1 to 2 September 2026 ([archive](archive/2026-09-02-constellation-diagrams.md)), and the two rounds of alternatives that led here ([explorations](explorations/2026-09-02-diagram-alternatives/index.md)).
