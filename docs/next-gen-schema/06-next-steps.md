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
    title: The structural discussion agenda of 14 and 15 September 2026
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
    title: What changed when; the dated narrative this handoff does not carry
---

# Next Steps and Open Threads

A current-state handoff, as of 30 November 2026. History is in [`log.md`](log.md); decisions and who made them are in [10](./10-decision-record-2026-09-02.md). Run `python3 docs/check_bundle.py` from the repo root before every commit; the owner approves each commit.

## 1. Start here

- **The reviewer's graph is the base** (S38, S69). Everything the pictures, the site, and the checker read is her definition graph (`alpha/graph/definition-graph.json`, read-only) plus our additions in [`graph/`](graph/README.md), in her line shapes and her ids, merged by `tools/foundation.py` (S73). Our ids come from reserved blocks in her prefixes (S72).
- **What is hers:** node types, edge names and meanings, the defining value constraint, the two component edges, Measurement as its own type, cardinality on the element, scope with strength and refinement rules, and nearly all of both worked families. **What is ours, proposed to her:** the owner's dispositions where they go beyond her build, each marked `proposed-to-reviewer` in the graph: paired finding and diagnosis nodes (S57), the minimum count on `HAS_COMPONENT` (S58), measurement family tops (S60, S61), narrowing strength and added values (S64, S65, declared but not yet used), derived region (S66), and the progression edge between findings (S67). Also ours: the Grouping node type and its trees, and sex, age, and time course (S31). None of them is agreed with her (S49).
- **The current thread: the reviewer's analysis of the lung staging demonstration** (16 November), answered topic by topic in [the reviewer response plan](../plans/2026-11-16-reviewer-response-lung-staging.md); the owner has replied to her. Open in it: certainty worked through property by property (S129), with the flags of S136; general and specific descriptors (S132, the owner's working direction); the kinds of connection between a lesion and the structures it acts on (S131); and the [RadLex change requests](../plans/2026-11-30-radlex-change-requests.md), written as ROBOT templates for pull requests to the RadLex repository, which the owner opens (S111, S120, S121).
- **The Observation** is described in one place, [15](15-the-observation.md): its parts, certainty as flags (S136), Findings and Impression as separate assertions (S133), interpretations and differentials as assertions of their own (S134 to S139).
- **Two consequences to look at with her:** the negation groupings sit in the inheriting taxonomy, so they pass their scope down (perinephric fat stranding also gets kidney; the effusion diagnoses also get pleura); and her build argues against an unqualified pyelonephritis parent, which S57 as applied adds ([08 §2](./08-worked-examples.md)).
- **To put to the reviewer next:** remainder negation ("Right kidney is otherwise unremarkable") as a grouping Observation absent plus an exception relation to what it does not cover (S82), with the right-kidney figure of the pyelonephritis report as the example. The exception relation is in the result graph and outside her definitions; the ask on her side is only the Grouping node type, which her build lists as unresolved. Her coverage list marks the pattern as not representable; the owner wants it called out because it is a very common report pattern.
- **The examples thread** (S70, S71): the owner and Claude write [the book of report patterns](13-book-of-report-patterns.md) one example per turn. Three reports exist as fixtures with two-plane pictures, pyelonephritis, pleural effusion, and the part-solid nodule ([08 §4](./08-worked-examples.md)); the [lung staging demonstration](14-lung-staging-demonstration.md) is the large worked case. The next book entries are the renal cyst family with the mural nodule and the group finding of D34, from [the punch list](../plans/2026-09-14-example-punch-list.md).
- **Working agreements with the owner** are at the top of [the to-do list](../plans/2026-09-10-todo.md): plain words, no row numbers in conversation, no new term without agreement, one item per turn, structure apart from content. Ask the owner questions directly in ordinary chat. History lives only in the decision record and the log; the other documents state the current position.

Read in this order:

1. [00](./00-current-understanding.md) for the baseline and the open issues list (§8).
2. [10](./10-decision-record-2026-09-02.md) for every decision, marked as the owner's or Claude's. Do not treat a CLAUDE DEFAULT as settled.
3. [15](./15-the-observation.md) and [13](./13-book-of-report-patterns.md) for the result graph, [14](./14-lung-staging-demonstration.md) for the large worked case.
4. [09](./09-mat-and-tree.md) for how the pictures work, [08](./08-worked-examples.md) for the examples and which of their facts are unverified.
5. [`graph/README.md`](graph/README.md) for the canonical form, [`tools/README.md`](tools/README.md) for the scripts and how to look at the pictures.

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
- **The book of report patterns** ([13](13-book-of-report-patterns.md)): the basic pattern, and three entries, each a sentence or two of report language, its two-plane picture, the definitions it needs with source and status, and what it proves.
- **The Observation** ([15](15-the-observation.md)) and **the lung staging demonstration** ([14](14-lung-staging-demonstration.md), with its generated HTML page).
- **Two worked families** on her graph, and three report fixtures; the clinical values we authored are Claude's and unreviewed (10 §C).
- **The documents**: 00 to 15, `log.md`, `archive/` for retired material, `explorations/` for the diagram alternatives.

## 3. Waiting on the owner

Only the owner can do these, and they gate the rest.

- **Review the invented clinical content.** Every typicality and specificity on the two mats, the subtype trees, and the exact-versus-close code choices (10 C2 to C8). A pass over the pleural effusion and acute pyelonephritis mats marking what is wrong turns 10 §C from unreviewed to reviewed.
- **Certainty, property by property** (S129, S136): what a near-certain or possible flag means on a location, a severity, or a size; which report words take which flag, "likely" above all, which a differential can set against "possible"; whether a plain absence and a hedged one differ; how compound severity phrases such as "mild-to-moderate" map to the ordered values (S23).
- **The result graph's relations:** the names of `SUPPORTS` and `ASSOCIATED_WITH` (S24, S25), of the relation joining a Findings Observation to its Impression counterpart (S133), and of the link from a finding to its interpretation or differential (S135, S139); the kinds of connection (S113, S114, S131).
- **From the interactive lung page** ([plan](../plans/2026-11-30-lung-staging-two-planes-interactive.md)): an exception from an absent finding class ("no separate nodules in the right upper lobe" beside the mass), and where "central" pulmonary arteries is located.
- **Raised by the consolidation of 30 November:**
  - whether her presence element keeps the values "indeterminate" and "unknown", now that a hedge is a flag on present or absent (S136);
  - whether the anatomic locations overlay is still what scope checks walk, now that RadLex 4.4 holds its classes;
  - whether emphysema is scoped to lung alone, like the nodule and mass parent;
  - whether "no pleural contact" also denies invasion of the pleura, since invasion is a kind of contact (Claude's reading);
  - whether "consistent with" is near-certain (Claude's placement);
  - whether anything should mark normal variants, devices, and technique issues among finding classes, now that `entity_type` is gone.
- **[07 §7](./07-relationship-family.md) questions 1 to 3**: association strength on `OCCURS_WITH`; `typicality: excluded` on a `MAY_MANIFEST_AS` edge; whether relation types carry mappings to their prior-art counterparts.
- **The ten-exemplar-sets request** and the workflow push from the [20 August call](../../notes/working-group-call-2026-08-20-extract.md) remain outstanding.
- **Harmonization with the reviewer's viewer** ([review of 2026-09-08](../../notes/viewer-review-2026-09-08.md) §5): which of its twelve proposals to accept, above all the anatomy edge names (`PART_OF`, `IS_A`), the four SKOS match kinds with a source version on mappings, and the `SCOPED_TO` domain widened to DataElement as already answered on 25 August.

## 4. Queue, in order

Each item says what it breaks or proves. Take them in order unless the owner reorders.

1. **The reviewer response plan's open steps:** certainty on every property, the RadLex change requests, the connection kinds and the anatomy zones for partly imaged regions (S108), general and specific descriptors, then updating the lung staging demonstration and regenerating its page.
2. **The report fixtures in the current Observation shape** (step 3 of [the plan of 23 October](../plans/2026-10-23-report-patterns-from-the-basic-observation.md)): one attributes table, certainty flags, a provenance record, in the three fixtures and in `tools/render_report.py` with its tests ([15 §8](./15-the-observation.md)).
3. **The interactive two-plane page of the lung staging report** ([plan](../plans/2026-11-30-lung-staging-two-planes-interactive.md)), paused by the owner on 30 November. When it resumes it follows the existing two-plane figure and its renderer: pointers from each Observation, attribute, and location across the rule into the Foundation Context (D28).
4. **The next note to the reviewer**: remainder negation (§1), and the renames of S88 and S98, attenuation to pulmonary lesion composition and her composition to renal cyst composition.
5. **Individual and group findings** (S89): flesh out with the owner from [the plan](../plans/2026-10-15-individual-and-group-findings.md); it connects to the group-finding entry of the book.
6. **Patterns as an authoring guide and a lint rule** (10 S5 to S7). A page saying what a lesion, mass, process, and abnormality class looks like at a location, which elements it binds, and which relationship shape it carries; and a checker rule that flags a class named `<organ> lesion` departing from it. Nothing in the graph.
7. **Artery as a structure-type scope**: a diameter measurement scoped to artery (S62), applying to any artery through RadLex's is-a (S127).
8. **The review form** of [03 §6.1](./03-draft-structures.md) does not exist. Kimi's annotated outline ([explorations](explorations/2026-09-02-diagram-alternatives/review.md)) is the nearest seed: an indented taxonomy with relationships as margin notes, generated from the graph, for committee redlining.
9. **The site** was last published at https://oidm-public.t3.tigrisbucket.io/cde-schema/next-gen-schema/index.html from commit fa2fb7e (2026-09-09), by the process in [`tools/README.md`](tools/README.md); republish after each commit the owner approves. Still to decide: whether `astro-docs/` is retired, and whether the reviewer's `alpha/` directory appears in the site.
10. **The prose pass.** Em-dashes across the prose documents; the owner objects to them. Real rewrites, not substitutions, file by file, checker after each.
11. **Context metadata upstream.** The modality, region, and subspecialty concepts carry RadLex ids; the DICOM and SNOMED mappings on those nodes are still to be proposed to RadLex rather than kept here, and the provisional etiology, sex, age, and time-course codes need official versions.

Sources to draft examples from: the corresponding OIFM models, treated as drafts ([00 §5.1](./00-current-understanding.md)); the verified nodule content in [`notes/source-review-2026-08-20.md`](../../notes/source-review-2026-08-20.md); the Hood taxonomies as test material ([profile](../../notes/hood-taxonomies-profile-2026-09-01.md)); the [ontology background research note](../../notes/ontology-background-research-2026-09-04.md) of 2026-09-04, which records source facts and follow-up questions without changing the model; and the reviewer's viewer as read in the [viewer review](../../notes/viewer-review-2026-09-08.md), whose solid component, Lung-RADS, Fleischner, and TI-RADS content is draft material and whose codes are unverified until looked up.

## 5. Half-baked in the model

- **Identifiers are in her scheme from reserved blocks** (`FC-9xxxxx` and so on, S72), recorded in the [graph README](graph/README.md) as the interim registry, to be renumbered when our additions merge into her specification. The loader rejects duplicates and any shadowing of her ids.
- **Canonical form.** Her JSON line shapes are ours; the base is her file and our files are additions and overlays (S73). Whether examples are authored long-term in her Python specification or our lines is open with her (S71).
- **The negation groupings in the inheriting taxonomy** pass their scope to everything under them (§1); decide with her whether groupings join `SUBTYPE_OF` or get their own edge.
- **General and specific descriptors** (S132) are the owner's working direction and not yet reflected in the graph: every class still binds presence and the other general descriptors by an edge.
- **Narrowing strength, added values, and value wording** (S64, S65) are declared on `HAS_DATA_ELEMENT` and drawn by the mat, but no binding uses them yet; how an added value is identified, given that every value belongs to one element, is open with the proposal.
- **Value definitions are her paraphrases or ours**, not committee-grade wording.
- **Binding strength on `rdfs:range`** and whether multi-select elements bind differently: both open in [03 §2](./03-draft-structures.md).
- **RadLex gaps** not yet proposed upstream: striated nephrogram, perinephric fat stranding, chylothorax, and the anatomy gaps in [04](./04-anatomy-gaps.md); the anatomy requests go through [the RadLex change-request plan](../plans/2026-11-30-radlex-change-requests.md).

## 6. Decisions that belong to others

**Committee** ([00 §8](./00-current-understanding.md) has the full issues list):
- Issue A: the closed-world assumption of the negation sweep, and whether it is a property of the Grouping node type (10 S8).
- Issue B: OWL classes versus SKOS-style individuals (punning is the likely escape).
- Issue E remainder: how ids are minted in a distributed way now that ours come from reserved blocks in the reviewer's prefixes (S72), and what the URI base is (needs the RadElement operators).
- Presence as the set's own value or as its first child (IDR asks; [`notes/ihe-idr-extract.md` §8](../../notes/ihe-idr-extract.md)).
- Describing normal structures directly ([01 §3.1](./01-what-the-vocabulary-must-express.md)), now in the reviewer's form (S62, S106); it still needs to be worked through with the committee.
- Whether two node types, Finding and Diagnosis, are warranted: settled for now in the reviewer's favour, with paired nodes for family terms (S57, pending joint confirmation).

**RadLex**:
- Anatomy is RadLex: the CDE project defines no anatomic structures or relations of its own, and every gap is a RadLex change request (S111, S120, S121). RadLex 4.4 has taken in the anatomic locations classes; the anatomic locations overlay is the reviewer's configured source (S53). Status in [11](./11-anatomy-axis.md) and [04](./04-anatomy-gaps.md).
- A working session with the reviewer on planned changes to RadLex anatomic locations is owed ([13 September exchange](../../notes/review-exchange-2026-09-13-extract.md)).
- DICOM and SNOMED mappings on modality and other concept nodes (§4 item 11).
- Still unverified against the OWL: the imaging-observation branch ([00 §2.4](./00-current-understanding.md)); the relation axioms were verified 2026-09-01 ([07 §6](./07-relationship-family.md)).

**IHE** (the seven items in [`notes/ihe-idr-extract.md` §8](../../notes/ihe-idr-extract.md)), above all: our default that every report assertion, diagnoses included, is an `Observation`; causal relationships, which FHIR Core lacks; typed relations between observations, since a report relation never cites a vocabulary relationship (S22); and the mapping of certainty and provenance.

## 7. Repository housekeeping

- `astro-docs/` and `build_schemas.py` still use the old set/element vocabulary and have not been touched ([00 §6](./00-current-understanding.md)); two Pages workflows exist and one is dead.
- `docs/check_bundle.py` should become a pre-commit hook once the workflow settles.
- A Dependabot alert exists on the repository, almost certainly `astro-docs/` dependencies; unrelated to this work.
- The raw committee material lives in gitignored `raw_sources/`, alongside `raw_sources/denylist.txt` which the checker uses for the name sweep. Neither is in git; do not re-add them.
- The gitignored `.preview/` directories hold agents' working copies (the diagram alternatives, the builds of the interactive lung page, a RadLex 4.4 lookup helper); nothing in them is authoritative. The kept diagram alternatives are under `explorations/`.
- The Playwright path in [`tools/README.md`](tools/README.md) is out of date.
- `tools/foundation.py` needs NetworkX; `tools/requires.py` re-runs a script under `uv` when it is missing, and the checker does the same for the tools it calls. A project environment with NetworkX would remove the indirection.
