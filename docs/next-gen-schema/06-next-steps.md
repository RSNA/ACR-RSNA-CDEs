---
type: Playbook
title: Next Steps and Open Threads
description: Handoff for whoever picks this up with a clean context - where to start, what exists, what is waiting on the owner, the queue in order, what is half-baked, and which decisions belong to the committee, RadLex, or IHE.
tags: [next-gen-schema, handoff, next-steps]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5.1", "codex/gpt-6", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: live-agenda
    resource: /docs/plans/2026-09-14-structural-decision-agenda.md
    title: Scope families, corrected question status, and communication preference, 15 September 2026
  - id: alpha-analysis
    resource: /docs/next-gen-schema/12-alpha-structural-comparison.md
    title: Structural comparison using the reviewer's implementation as the foundation
  - id: baseline
    resource: /docs/next-gen-schema/00-current-understanding.md
    title: Current understanding
    author: "human:talkasab"
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; every open default below is numbered there
    author: "human:talkasab"
  - id: log
    resource: /docs/next-gen-schema/log.md
    title: What changed when; the dated narrative this handoff no longer carries
---

# Next Steps and Open Threads

Rewritten 2026-09-04 as a current-state handoff. History is in [`log.md`](log.md); decisions and who made them are in [10](./10-decision-record-2026-09-02.md). Run `python3 docs/check_bundle.py` from the repo root before every commit; the owner approves each commit.

## 1. Start here

**State after the cleanup, 23 September 2026.** Read this block before anything else in this section; the paragraphs below it are earlier updates kept for provenance.

- **The reviewer's graph is the base.** Everything the pictures, the site, and the checker read is her definition graph (`alpha/graph/definition-graph.json`, read-only) plus our additions in [`graph/`](graph/README.md), in her line shapes and her ids, merged by `tools/foundation.py` (S69, S73). Our ids come from reserved blocks in her prefixes; `RDE2_` is retired (S72). The documents now describe this model: [03](./03-draft-structures.md), [07](./07-relationship-family.md), [08](./08-worked-examples.md), and [09](./09-mat-and-tree.md) were rewritten in the cleanup, and the "documents lag on purpose" holding pattern of the earlier block is over (S69).
- **What is hers:** node types, edge names and meanings, the defining value constraint, the two component edges, Measurement as its own type, cardinality on the element, scope with strength and refinement rules, and nearly all of both worked families. **What is ours, pending her reply:** the owner's dispositions of 16 September where they go beyond her build, each marked `proposed-to-reviewer` in the graph: paired finding and diagnosis nodes (S57), the minimum count on `HAS_COMPONENT` (S58), measurement family tops (S60, S61), narrowing strength and added values (S64, S65, declared but not yet used), derived region (S66), and the progression edge between findings (S67). Also ours: the Grouping node type and its two trees, and sex, age, and time course (S31). The note carrying the dispositions is published and her answer is awaited; none of them is agreed with her (S49).
- **Two consequences to look at with her:** the negation groupings sit in the inheriting taxonomy, so they pass their scope down (perinephric fat stranding also gets kidney; the effusion diagnoses also get pleura); and her build argues against an unqualified pyelonephritis parent, which S57 as applied adds ([08 §2](./08-worked-examples.md)).
- **To put to the reviewer next:** remainder negation ("Right kidney is otherwise unremarkable") as a grouping Observation absent plus an exception edge to what it does not cover (S82), with the right-kidney figure of the pyelonephritis report as the example. The exception edge is observation-space, ours, and out of scope of her semantic definitions; the ask on her side is only the Grouping node type, which her build lists as unresolved. Her coverage list marks the pattern as not representable; the owner wants it called out because it is a very common report pattern.
- **The examples thread** (S70, S71): the owner and Claude write [the book of report patterns](13-book-of-report-patterns.md) one example per turn, in JSON Lines on her shapes; its first three entries are drafted, the first with remainder negation (S82) to be put to the reviewer. Three reports exist as fixtures with two-plane pictures, pyelonephritis, pleural effusion, and the part-solid nodule ([08 §4](./08-worked-examples.md)); the next are the renal cyst family with the mural nodule and the group finding of D34, from [the punch list](../plans/2026-09-14-example-punch-list.md).
- **Working agreements with the owner** are at the top of [the to-do list](../plans/2026-09-10-todo.md): plain words, no row numbers in conversation, no new term without agreement, one item per turn, structure apart from content.

**Current update, 15 September (S50–S51):** develop tissue-type and structure-type anatomy scope specifiers and their connections to the location hierarchy; [11 §5](11-anatomy-axis.md#5-anatomy-scope-specifiers-two-families-s50) separates the owner's direction from exploratory connection ideas. The original seven broad agenda questions are withdrawn as framed: Measurement nodes, sided Observation locations, and presence=absent already have working-model answers. Keep OWL mappings, export metadata, and verification in later implementation work. The [live agenda](../plans/2026-09-14-structural-decision-agenda.md) records the corrections; the earlier queue below does not reopen those questions.

**Communication preference:** ask the owner questions directly in ordinary chat. Do not use queued/async question widgets; the owner reported a persistent panel whose answer shortcut did not work. Keep this workflow preference out of the public meeting agenda and domain glossary.

**Active direction, 14 September (S38):** the reviewer's implementation is the foundation. Start with [the structural comparison](12-alpha-structural-comparison.md) and its [analysis plan](../plans/2026-09-14-alpha-structural-analysis.md). Resolve substantial structural differences, including Anatomic Locations, before adapting implementation semantics. Presentation will move toward the mat view in a separate workstream; clinical-content corrections belong in a separate thread. The earlier queue below is background and does not override this priority.

Supporting discussion documents:

**Proposal status (S49):** the earlier prototype and owner–assistant discussion do not settle the model for the reviewer's foundation. Inheritance, finding/diagnosis type organization, and component structure remain proposals to discuss. The [live agenda](../plans/2026-09-14-structural-decision-agenda.md) distinguishes that discussion from historical decisions; [ST12](12-alpha-structural-comparison.md#st12-establish-what-is-canonical-and-what-each-deliverable-promises) offers incremental export suggestions, not implementation instructions.

1. [00](./00-current-understanding.md) for prior working positions and the open issues list (§8), read with S49's integration clarification.
2. [10](./10-decision-record-2026-09-02.md) for every decision since, marked as the owner's or Claude's. Do not treat a CLAUDE DEFAULT as settled.
3. [09](./09-mat-and-tree.md) for how the pictures work, [08](./08-worked-examples.md) for the examples and which of their facts are unverified.
4. [`graph/README.md`](graph/README.md) for the canonical form, [`tools/README.md`](tools/README.md) for the scripts and how to look at the pictures.

```
python3 docs/next-gen-schema/tools/graph.py check    # the merged graph through foundation.py, and canonical order
python3 docs/check_bundle.py
uv run docs/next-gen-schema/tools/build_site.py      # then open site/index.html
```

The loader needs NetworkX; the scripts re-run themselves under `uv` when the interpreter lacks it, and the anatomic locations overlay is fetched once into the gitignored `.cache/`.

Plans in `docs/plans/` are working artifacts, not bundle documents; the completed ones are marked so. A separate list of incidental documentation issues is in [`docs/plans/2026-09-03-doc-cleanup-plan.md`](../plans/2026-09-03-doc-cleanup-plan.md); do those in a batch, not as a side effect of other work.

## 2. What exists

- **The merged graph**: her definition graph plus our additions in `graph/*.jsonl` ([README](graph/README.md)), loaded and validated by `tools/foundation.py`; `tools/graph.py` checks canonical order, normalizes, dumps, and reports reach.
- **Three pictures**, all generated: the mat on any hub (class, element, measurement, anatomic location), the tree, and the two-plane report picture. Committed copies under `diagrams/` are byte-checked against the merged graph (S75).
- **The site**, gitignored, built on demand: a page for every node saying which source it comes from, a mat on every class, element, measurement, and anatomy page with hover detail, tree pages with a click layer, and a page per report fixture.
- **The book of report patterns** ([13](13-book-of-report-patterns.md)): each entry a sentence or two of report language, its two-plane picture, the definitions it needs with source and status, and what it proves; three entries so far.
- **Two worked families** re-expressed on her graph, and three report fixtures; the clinical values we authored are Claude's and unreviewed (10 §C).
- **The documents**: 00 to 10, `log.md`, `archive/` for superseded material, `explorations/` for the diagram alternatives.

## 3. Waiting on the owner

Only the owner can do these, and they gate the rest.

- **Review the invented clinical content.** Every typicality and specificity on the two mats, every `expected` hint in the hover, the subtype trees, and the exact-versus-close code choices (10 C2 to C8). A pass over the pleural effusion and acute pyelonephritis mats marking what is wrong turns 10 §C from unreviewed to reviewed.
- **Structural defaults, as the cleanup left them:** propagation down subtypes is settled by inheritance (S55); non-imaging causes remain Diagnosis nodes, now in her form (S14, her `no_imaging_elements`); the `expected` property was dropped with our causal edges (S15); the causal pair takes typicality in her build (S18).
- **Report-plane follow-ups** from the 2026-09-03 example: a certainty vocabulary for `confidence` (S26 carries the phrase verbatim for now); the observation-space relationship type list, including the provisional `SUPPORTS` and `ASSOCIATED_WITH` (S24, S25); how compound severity phrases such as "mild-to-moderate" map to the ordered values (S23).
- **[07 §7](./07-relationship-family.md) questions 1, 3, 4, and 5**: association strength on `OCCURS_WITH`; `typicality: excluded` on a `MAY_MANIFEST_AS` edge; the conditionality fork; whether relation types carry mappings to their prior-art counterparts.
- **The ten-exemplar-sets request** and the workflow push from the [20 August call](../../notes/working-group-call-2026-08-20-extract.md) remain outstanding.
- **Harmonization with the reviewer's viewer** ([review of 2026-09-08](../../notes/viewer-review-2026-09-08.md) §5): which of its twelve proposals to accept, above all the anatomy edge names (`PART_OF`, `IS_A`), the four SKOS match kinds with a source version on mappings, the `SCOPED_TO` domain widened to DataElement as already answered on 25 August, and whether Assessment and Measurement become node types.

## 4. Queue, in order

Each item says what it breaks or proves. Take them in order unless the owner reorders.

1. **Closed, 23 September:** the part-solid nodule is her classes plus the proposed minimum count, and its report is a fixture ([08 §4](./08-worked-examples.md)); what remains is its entry in the book of report patterns (S70). As first written: **Part-solid pulmonary nodule with a solid component.** The `solid component` class (`RDE2_000130`) is referenced but not defined; define it, bind its size, and write the two-Observation report end to end. It exercises `MAY_HAVE_COMPONENT`, the sub-finding report pattern of [03 §5](./03-draft-structures.md), and the subtype-versus-condition question of the [25 August exchange](../../notes/review-exchange-2026-08-25-extract.md), the most contested structural issue still open. Third mat, and the first where the report picture matters as much as the class picture. Plan: [`docs/plans/2026-09-08-part-solid-nodule.md`](../plans/2026-09-08-part-solid-nodule.md); it lists what the [viewer review](../../notes/viewer-review-2026-09-08.md) changed for this item.
2. **Patterns as an authoring guide and a lint rule** (10 S5 to S7). A page saying what a lesion, mass, process, and abnormality class looks like at a location, which elements it binds, and which relationship shape it carries; and a checker rule that flags a class named `<organ> lesion` departing from it. Nothing in the graph.
3. **Closed, 23 September:** the six interim specs, `render_neighborhood.py`, and `spec_to_graph.py` are retired to the [archive](archive/2026-09-23-interim-specs/index.md), and mats on element, measurement, and anatomy hubs replace the dossiers (S74).
4. **Upper abdominal abnormality**: negation propagation over `SUBTYPE_OF`; the test case for [00 Issue A](./00-current-understanding.md) and the closed-world assumption, now that grouping nodes bind presence (S29).
5. **Lung cancer staging**: the stage as an assessment with T, N, and M as component assessments, each `INTERPRETED_FROM` specific finding bindings and never restating their values. Nested assessments and reified binding targets at scale.
6. **Artery as a structure-type binding** (`artery HAS_ELEMENT diameter`). **Blocked** on the is-a relation landing in AnatomicLocations.org ([04](./04-anatomy-gaps.md)).
7. **The review form** of [03 §6.1](./03-draft-structures.md) does not exist. Kimi's annotated outline ([explorations](explorations/2026-09-02-diagram-alternatives/review.md)) is the nearest seed: an indented taxonomy with relationships as margin notes, generated from the graph, for committee redlining.
8. **The site is published** at https://oidm-public.t3.tigrisbucket.io/cde-schema/next-gen-schema/index.html from commit fa2fb7e (2026-09-09), by the process in [`tools/README.md`](tools/README.md); republish after each commit the owner approves. Still to decide: whether `astro-docs/` is retired, and whether the reviewer's `alpha/` directory appears in the site once merged.
9. **The prose pass.** Em-dashes across the prose documents; the owner objects to them. Real rewrites, not substitutions, file by file, checker after each.
10. **Context metadata upstream.** The modality, region, and subspecialty concepts now carry RadLex ids; the DICOM and SNOMED mappings on those nodes are still to be proposed to RadLex rather than kept here, and the provisional etiology, sex, age, and time-course codes need official versions.

Sources to draft examples from: the corresponding OIFM models, treated as drafts ([00 §5.1](./00-current-understanding.md)); the verified nodule content in [`notes/source-review-2026-08-20.md`](../../notes/source-review-2026-08-20.md); the Hood taxonomies as test material ([profile](../../notes/hood-taxonomies-profile-2026-09-01.md)); the [ontology background research note](../../notes/ontology-background-research-2026-09-04.md) of 2026-09-04, which records source facts and follow-up questions without changing the model; and the reviewer's viewer as read in the [viewer review](../../notes/viewer-review-2026-09-08.md), whose solid component, Lung-RADS, Fleischner, and TI-RADS content is draft material and whose codes are unverified until looked up.

## 5. Half-baked in the model

- **Identifiers are in her scheme from reserved blocks** (`FC-9xxxxx` and so on, S72), recorded in the [graph README](graph/README.md) as the interim registry, to be renumbered when our additions merge into her specification. The loader rejects duplicates and any shadowing of her ids.
- **Canonical form.** Her JSON line shapes are ours; the base is her file and our files are additions and overlays (S73). Whether examples are authored long-term in her Python specification or our lines is open with her (S71).
- **The negation groupings in the inheriting taxonomy** pass their scope to everything under them (§1); decide with her whether groupings join `SUBTYPE_OF` or get their own edge.
- **Narrowing strength, added values, and value wording** (S64, S65) are declared on `HAS_DATA_ELEMENT` and drawn by the mat, but no binding uses them yet; how an added value is identified, given that every value belongs to one element, is open with the proposal.
- **Value definitions are her paraphrases or ours**, not committee-grade wording.
- **Binding strength on `rdfs:range`** and whether multi-select elements bind differently: both open in [03 §2](./03-draft-structures.md).
- **RadLex gaps surfaced** and not yet proposed upstream: striated nephrogram, perinephric fat stranding, chylothorax; `pleural space` (RID1363) for AnatomicLocations.org.

## 6. Decisions that belong to others

**Committee** ([00 §8](./00-current-understanding.md) has the full issues list):
- Issue A: does `is-a` carry inference, and is the negation sweep's closed-world assumption a property of the Grouping node type (10 S8)?
- Issue B: OWL classes versus SKOS-style individuals (punning is the likely escape).
- Issue E remainder: how ids are minted in a distributed way now that ours come from reserved blocks in the reviewer's prefixes (S72), and what the URI base is (needs the RadElement operators).
- Presence as the set's own value or as its first child (IDR asks; [`notes/ihe-idr-extract.md` §8](../../notes/ihe-idr-extract.md)).
- The normal-structure proposal ([01 §3.1](./01-what-the-vocabulary-must-express.md)) is the owner's; it still needs to be worked through with others.
- Whether two node types, Finding and Diagnosis, are still warranted: settled for now in the reviewer's favour, with paired nodes for family terms (S57, pending joint confirmation).

**RadLex / AnatomicLocations.org**:
- The anatomy substrate is the anatomic locations file behind the `anatomic-locations` package, an overlay on RadLex and the basis of the RadLex anatomy axis going forward (10 S37; [11](./11-anatomy-axis.md)). The is-a relation and structure-type nodes are the major shortcoming, with a derived interim layer as to-do item 11; the node request list in [04](./04-anatomy-gaps.md) goes to the RadLex track regardless.
- A working session with the reviewer on planned changes to RadLex anatomic locations is owed ([13 September exchange](../../notes/review-exchange-2026-09-13-extract.md)).
- DICOM and SNOMED mappings on modality and other concept nodes (§4 item 10).
- Still unverified against the OWL: the imaging-observation branch ([00 §2.4](./00-current-understanding.md)); the relation axioms were verified 2026-09-01 ([07 §6](./07-relationship-family.md)).

**IHE** (the seven items in [`notes/ihe-idr-extract.md` §8](../../notes/ihe-idr-extract.md)), above all: our default that every report assertion, diagnoses included, is an `Observation`; causal relationships, which FHIR Core lacks; and typed observation-space relationships, now that report edges no longer cite vocabulary relationships (S22).

## 7. Repository housekeeping

- `astro-docs/` and `build_schemas.py` still use the old set/element vocabulary and have not been touched ([00 §6](./00-current-understanding.md)); two Pages workflows exist and one is dead.
- `docs/check_bundle.py` should become a pre-commit hook once the workflow settles.
- A Dependabot alert exists on the repository, almost certainly `astro-docs/` dependencies; unrelated to this work.
- The raw committee material lives in gitignored `raw_sources/`, alongside `raw_sources/denylist.txt` which the checker uses for the name sweep. Neither is in git; do not re-add them.
- The gitignored `.preview/` directory holds the agents' working copies of the diagram alternatives; the kept copies are under `explorations/`. It can be deleted.
- `tools/foundation.py` needs NetworkX; `tools/requires.py` re-runs a script under `uv` when it is missing, and the checker does the same for the tools it calls. A project environment with NetworkX would remove the indirection.
