# Log

Change history for the next-gen schema bundle, newest first. Decisions are recorded in [10](10-decision-record-2026-09-02.md); this log records what changed in the bundle and when.

## 2026-12-02

**A guided tour of the lung staging page** ([plan](../plans/2026-12-02-lung-staging-tour-and-site.md)), five slides for software engineers and architects: one report in two planes; how a finding class is defined; a staging system as a definition; the grammar of assertions; the stage and what it rests on. The page's build moved into the repository (`tools/lung_page/`, inputs in `examples/lung-staging/`, its provisional lung definitions kept apart from `graph/`), and a static site for a Cloudflare Worker is built by `tools/lung_page/build_site.sh`, with a background page (`tour/lung-staging-background.md`) rewritten for outside readers. The renderer draws the link from a class to the scheme that assesses it (lung cancer to its staging scheme); no committed figure changes. The lung staging demonstration ([14](14-lung-staging-demonstration.md)) is corrected where it still followed superseded decisions: lung cancer near-certain, thymic involution a finding class, the scheme's categories as value nodes.

## 2026-12-01

**The two-plane picture** draws no arrows from the report text to the Observations (D38): the colored underline, the id beneath it, and the card's color make the connection. The five report figures were redrawn; nothing else in them changed. When the anatomy is too wide for its column, the elements and measurements go below it in two columns, and a long measurement method wraps in its card. An exception (`EXCEPT`) may now run from any absent Observation, not only from a Grouping (S140), with the check that a present finding under a denial needs one applying to every absent Observation; the renderer's tests cover both.

**The lung staging report** ([14 §2](14-lung-staging-demonstration.md)) has the heart and pericardium, the vessels, and the esophagus in its mediastinum section rather than in sections of their own (C21). The interactive page gets a "show report" modal for choosing the section (D39); progress is in [its plan](../plans/2026-11-30-lung-staging-two-planes-interactive.md).

**The staging definitions** are in the graph as a file of their own, [`graph/lung-cancer-staging.jsonl`](graph/lung-cancer-staging.jsonl): AJCC lung cancer staging, Version 9, with its T, N, M, stage group, and classification elements and their values, N2a and N2b under N2 and the like (S97, S143). Two declarations are widened for it: a scheme has its elements, and a value can be a subtype of another value. With it, lung cancer is assessed by the scheme, which adds a line to the lung cancer card in the part-solid nodule, pleural effusion, and presence mat diagrams. **The two-plane picture** labels the anatomic scope on a class card "anatomy:", and its footer says "anatomic scope" (D43); it names a class's own anatomic scope on its card (D40), so hydronephrosis shows the renal pelvis, perinephric stranding the perirenal space, and pleural effusion the pleural space, in the pyelonephritis, left- and right-kidney, and pleural effusion figures, where they had shown the inherited kidney or pleura; perinephric stranding loses its derived region line, since no region is derived from the perirenal space. In the lung staging report ([14](14-lung-staging-demonstration.md)), thymic involution is a finding class (S142), the central pulmonary arteries are the pulmonary arteries in the hila (C22), and the Impression's restatement relation is `SAME_REFERENT` (S133).

**The pointers** from each Observation to its definition are drawn in the Observation's color and stronger in every two-plane picture (D44), and in the standard layout run down the nearer side margin on lanes of their own; the five report figures were redrawn, and only those pointers changed.

**Certainty in the figures** is a near-certain or possible flag on the qualified part of an Observation (S136): "consistent with" and "highly suspicious for" are near-certain (S141). The pyelonephritis fixture's free-text confidence became a near-certain flag on presence, and that figure and its left-kidney view were redrawn with it; the renderer refuses the old phrase. The renderer also draws connections (S131), Observations of a structure itself (S106), Observations stated in another section of the report, stand-in locations pending RadLex, and a stage with the Observations it rests on (S97); the [tools README](tools/README.md) gives the line formats, and the tests cover the flags and connections.

## 2026-11-30

**The owner's decisions S110 to S139 and D37**, from working through the reviewer's analysis of the lung staging demonstration ([response plan](../plans/2026-11-16-reviewer-response-lung-staging.md)), are in [10](10-decision-record-2026-09-02.md). Anatomy: the CDE project neither defines anatomic structures nor manages their relations; both go to RadLex (S111, S120, S121), and RadLex 4.4, with the anatomic locations classes, is the reference; [a plan](../plans/2026-11-30-radlex-change-requests.md) checks each needed change against 4.4 and writes it as a ROBOT template for a pull request the owner opens. Groupings cover their subtypes (S123, S124). Connections between a lesion and the structures it acts on belong to the result graph alone (S113, S114, S131). Lesion descriptors: cyst and bulla contents, hollow lesion wall, diffuse and numerous for groups, measurement families without modality lists, mean diameter under diameter (S115 to S119); general and specific descriptors, with finding classes that say what they can be described as rather than edges to every general element (S132, the owner's working direction). Obligate typicality names no modality (S130). Certainty is worked through property by property (S129) and is a flag, near-certain or possible, on a qualified statement only (S136). Assertions: the Findings and the Impression are separate assertions about the same thing (S133); a hedged diagnosis is present with a flag, its interpretation its own assertion (S134, S135); a diagnosis has its own location (S137); a differential lists its candidates, each its own Observation, in the report's order (S138, S139). The AJCC classification prefix is not written in radiology staging reports (S128). An interactive two-plane page of the lung staging report was [planned](../plans/2026-11-30-lung-staging-two-planes-interactive.md) (D37), built in preview, and paused by the owner; it must follow the existing two-plane figure.

**The documents consolidated to the current position.** Every main document now states only what holds today, citing the decision that sets it, with no "revised", "superseded", or "earlier text said" passages: [00](00-current-understanding.md), [01](01-what-the-vocabulary-must-express.md), [02](02-review-questions.md), [03](03-draft-structures.md), [04](04-anatomy-gaps.md), [05](05-radlex-baseline.md), [06](06-next-steps.md), [07](07-relationship-family.md), [08](08-worked-examples.md), [09](09-mat-and-tree.md), [11](11-anatomy-axis.md), [12](12-alpha-structural-comparison.md), [13](13-book-of-report-patterns.md), [14](14-lung-staging-demonstration.md), and [15](15-the-observation.md), with the index descriptions to match. Among the changes: certainty as no marking or a near-certain or possible flag (S136) throughout; contact and invasion as result-graph connections rather than finding classes in the lung staging demonstration (S105, S131); anatomy described directly rather than through an "anatomy description" class (S106); anatomy as RadLex ids only, with no CDE-defined anatomy (S120, S121), and the anatomy gaps log, retitled, checked against RadLex 4.4; inheritance (S55) and the finding/diagnosis rule (S57) stated as the current position where documents still described the earlier ones; interpretations and differentials (S134 to S139) in the Observation document; and the handoff rewritten as of today. The rule from now on: history lives only in the decision record and this log; the other documents state the current position.

## 2026-11-16

**The reviewer's analysis of the lung staging demonstration** (an interactive map of its 16 October draft, kept outside the repository) is summarized in [the reviewer response plan](../plans/2026-11-16-reviewer-response-lung-staging.md), with a disposition for each of her eighteen topics. The owner's first responses are S105 to S109: contact and invasion become connections marked present or absent, to be fleshed out; an anatomic structure takes descriptors directly and can be an Observation's subject, with no "anatomy description" class; certainty is worded certain yes, near-certain yes, certain no, near-certain no, and everything else, with certainty on properties other than presence still to be worked through; partly imaged regions get explicit anatomy zones; RadLex synonyms are not yet reliable. [15](15-the-observation.md) and the [book of report patterns](13-book-of-report-patterns.md) note the revised certainty wording.

## 2026-10-26

**The Observation** gets a document of its own, [15](15-the-observation.md): the current understanding of the assertion object of the result graph, gathered from the decision record. It covers its parts, presence, certainty, the three measurement patterns, the relations between the Observations of one report, worked examples from the imaging-problem-list sample, how the current report fixtures differ, and what is open. The [book of report patterns](13-book-of-report-patterns.md) points to it from its basic pattern.

## 2026-10-24

**Certainty** (S104): the radiologist's certainty has three values, flat statement, near-definite, and indeterminate, and is carried on each attribute and on the location rather than on the Observation, which amends S101. "No definite" and "no [modality] evidence of" (also worded "no sonographically evident …") are absence, near-definite, with or without a modality named, since every absence is relative to the exam's modality. The basic pattern in the [book of report patterns](13-book-of-report-patterns.md) is rewritten to match: the certainty part is gone, its examples show a certainty on each attribute, and the simple cyst of the liver lesion example becomes a second Observation whose presence is indeterminate.

## 2026-10-23

**The basic pattern** leads the [book of report patterns](13-book-of-report-patterns.md) as its new section 1 (S101): a finding that is seen, recorded as one Observation with what, where, the radiologist's certainty, the quote, a provenance record (which holds any extraction tool's confidence), and a table of attributes keyed by element and measurement definitions. Two examples come from the imaging-problem-list sample reports. The earlier entries are renumbered and are to be reorganized as variations on it. Single-report assertions are kept apart from linking across time (S102); ideas for the latter start in [`notes/longitudinal-linking-ideas.md`](../../notes/longitudinal-linking-ideas.md). Measurement is three patterns (S103). In the [lung staging demonstration](14-lung-staging-demonstration.md), "visualized" is no longer read as limiting the sweep (S100), and its HTML page is regenerated.

## 2026-10-16

**Lung cancer staging demonstration** added as [14](14-lung-staging-demonstration.md): initial imaging staging of a part-solid right upper lobe mass under AJCC 9th edition (cT2a cN2a cM0, stage IIIA), with the report, the definition pseudo-code in seven groups, and change notes sorted for the reviewer (structure and content), the anatomy track, and the result graph. The owner's decisions are S84 to S99 in [10](10-decision-record-2026-09-02.md); the anatomy requests are in [04](04-anatomy-gaps.md). A self-contained HTML version is [lung-staging-demonstration.html](lung-staging-demonstration.html). The working copy and its history stay in `docs/plans/`.

## 2026-09-24

**Two-plane renderer rework** (S83): the first rewrite of `render_report.py` had lost the approved picture grammar (the owner: the dev-site pictures "don't look as good as the one(s?) on the \"deployed\" site"). The old renderer's drawing was taken as the visual specification and the new model ported into it: type sizes, card anatomy, curved labeled arrows, compact mini-cards, side-by-side anatomy and elements, validator output kept off the cards. **Figures:** a report may be drawn in parts through `examples/<slug>.figure.json`; the pyelonephritis report gains a left-kidney and a right-kidney figure, the latter the remainder-negation example for the next note to the reviewer. **Anatomy:** an explicitly labeled interim part-of bridge for the four native RadLex kidney poles, listed in [04](04-anatomy-gaps.md). All five report pictures regenerated; the book's placeholders replaced by the figures.

## 2026-09-23

**Report example:** Restored the owner's pyelonephritis sentence with absent abscess, a measured right renal calculus, absent right hydronephrosis, and an `EXCEPT` relation for the otherwise unremarkable right kidney (C20, S82). The renderer now checks grouping negation, marks kidney locations coarser than renal-pelvis scope, and draws left- and right-kidney figures for the book from the validated full report.

**Book of report patterns** begun as [13](13-book-of-report-patterns.md) (D34, S70): how to read an entry, and three entries drafted from the fixtures, pyelonephritis with remainder negation (C20, S82), pleural effusion in the setting of pneumonia, and the part-solid nodule with its solid component.

**Cleanup onto the reviewer's foundation** (S69; [plan](../plans/2026-09-23-cleanup-onto-foundation.md)). The graph, pictures, site, checker, and documents now rest on the reviewer's definition graph. **Graph:** `graph/` holds only what hers lacks, in her line shapes and her id prefixes from reserved blocks (S72, S73): the relationship declarations widened for the dispositions, sex, age, and time-course concepts, the measurement family tops (S60), the minimum count overlay and the progression edge between findings (S58, S67), and the two families as paired diagnoses, sub-diagnoses, causes, and findings she lacks, with the two grouping trees (S57). `core.jsonl` is gone; every line that duplicated or shadowed hers was dropped. **Tools:** `graph.py` is a thin command over the loader `foundation.py`; `render_cards.py` draws mats on any hub from the effective definition, with inherited items marked (D36) and defining values as badges; the site marks each node's source; the checker byte-checks nine mats and trees and three reports against the merged graph (S75). Retired to [`archive/2026-09-23-interim-specs/`](archive/2026-09-23-interim-specs/index.md): the six interim specs, their dossier pictures, `render_neighborhood.py`, and `spec_to_graph.py` (S74). **Documents:** 03, 07, 08, 09 rewritten; 01 §2.2, 06, the graph and tools READMEs updated; 00 given pointers. Defaults taken on the way are S76 to S80 and C19. **Follow-up:** the adapter over the loader was removed at the owner's word; the tools query the NetworkX graph through `foundation.py`'s functions directly (S81). **Finished** with the renal calculus added under renal abnormality with its own kidney scope (C20, the owner on S79); the renderer's test exempts Grouping parents from the no-copy check, since a grouping is a sweep and not a place a finding takes its scope from. Both plans of 23 September are complete.

**Handoff refresh** for a context starting on examples: a "State on 23 September" block at the top of 06 §1 (the dispositions in one paragraph, the documents lagging the record on purpose, the published note, the open question of where examples are authored, the first examples); the part-solid nodule plan marked superseded in part by S55 to S61; the to-do tidied. The synonyms Patient Context and Foundation Context recorded (S68).

## 2026-09-16

- Added a [sanitized reviewer-response summary](../../notes/reviewer-reconciliation-response-2026-09-16.md), distinguishing reported refactor behavior, intended semantics, and open design work.
- Updated the reconciliation process and agenda pointers against owner dispositions S53–S58: interim anatomy-overlay integration remains to confirm; several former conflicts now need bounded confirmation. Generated JSON is explicitly not a vetted reviewer contract. No model implementation or joint decisions changed in this pass.

## 2026-09-16

**Dispositions** S53 to S67 recorded from the owner's one-at-a-time review of the eleven places his positions contravened the reviewer's foundation; the reconciliation process gains its dispositions table. **Note to the reviewer** drafted with the Codex agent in three review rounds, kept as `docs/plans/2026-09-16-note-to-reviewer.md`, and published as a page at https://oidm-public.t3.tigrisbucket.io/cde-next-gen/2026-09-16-note-on-draft-boundaries.html at the owner's request.

## 2026-09-15

**Provenance** row added for the reviewer's draft-boundaries files, placed in the bundle under `draft-boundaries/` as her directory and treated by the checker as an external subtree like `alpha/` (S52 widened); the reconciliation process built on them is a plan, `docs/plans/2026-09-15-reconciliation-process.md`.

**Merge** of `origin/next-gen-2026`, the reviewer's six "next-gen alpha first pass" commits (10 to 14 September), all under `alpha/`; no file was touched on both sides. The checker treats `alpha/` as an external subtree from this point (10 S52): denylist and link checks apply, OKF frontmatter and index-coverage rules do not. Her evaluation index links to a missing `2026-09-13.md`, reported as a warning for her attention.

**Housekeeping** (Claude): publishing process written into the tools playbook and the handoff's site item updated; the checker's denylist sweep extended to `docs/plans/` and the root glossary after two plan files were found carrying a participant's name (renamed and sanitized); the agreed terms added to `CONTEXT.md`; the commit-and-merge path written as `docs/plans/2026-09-15-commit-and-merge-path.md`.

- Added tissue-type and structure-type anatomy scope families; their connections to the location hierarchy remain open (S50).
- Corrected the agenda's open-question list: existing Measurement and Observation behavior is stated as background; OWL mapping, export metadata, and verification are deferred implementation work (S51). The meeting agenda is revised without changing the schema or demos.
- Recorded the ordinary-chat question preference in the handoff and working agenda.
- Republished the corrected meeting agenda at its existing public URL; only the agenda HTML changed, with anonymous access and content equality verified.

## 2026-09-14

**Clarification** S49 distinguishes historical prototype instructions and owner working positions from unsettled integration proposals. The comparison now treats inheritance, finding/diagnosis types, and components as discussion items, explains the OWL meaning question, and suggests incremental export improvements for the alpha. No implementation or published artifacts changed.

**Decision** S48 specifies any-match scope lists by default and support for explicit all-match combinations. Recorded as an acceptance criterion for the implementation foundation, not a verified current defect; implementation is unchanged.

**Decision** S47 defines missing modality constraints as no information, not pan-modality applicability. The agenda and structural documentation now distinguish omission from explicit applicability; implementation is unchanged.

**Clarification** S46 makes a categorizing DataElement and a taxonomy alternative representations of the same distinction, not simultaneous ones. The structural discussion question that combined them has been withdrawn; implementation and examples are unchanged.

**Decision** S45 distinguishes modality constraints on findings, individual descriptor bindings, and descriptors themselves. Intrinsic descriptor limits are not overridable defaults; omission semantics remain open. Documentation only.

**Discussion idea** added: multi-component measurements, with component representation and the relationship to derivation left open. This is not a proposal or model decision; no implementation changes.

**Proposal** S44 puts default selection cardinality on DataElement with possible binding-edge adjustment. Adjustment rules remain open for discussion; no implementation changes.

**Decision** S43 permits direct AnatomicLocation bindings to DataElements and Measurements, without requiring a FindingClass to describe normal anatomy. Documentation updated; implementation and example artifacts are unchanged.

**Decision** S42 allows a FindingClass–DataElement binding to restrict permitted values to a subset while retaining the shared element and its full value set. Documentation updated; no implementation or example artifacts changed.

**Decisions** S40–S41 make AssessmentScheme a separate definition type with links to multiple ordinary DataElements, rather than one flattened category list or distinct assessment-specific descriptors. Binding details remain open; no implementation or example artifacts changed.

**Decision** S39 distinguishes Measurements from DataElements, explicitly allows ordered or unordered value sets, and makes measurement method optional and unspecified by default. Requirements and structural documentation reflect the decision; example artifacts are unchanged.

**Analysis** added of [the reviewer's alpha structure](12-alpha-structural-comparison.md), using her implementation approach as the foundation: definition semantics, anatomy, components, identifiers, and JSON/OWL contracts. Clinical-content and mat-presentation work are tracked separately; the implementation direction is recorded as S38.

**Creation** of [11 The Anatomy Axis, Current State](11-anatomy-axis.md), a one-page summary for anyone working on anatomy. **Rewrite** of [04](04-anatomy-gaps.md) against the pinned anatomic locations file (2,926 nodes): pleural space closed, lung parenchyma, perirenal space, and the compound sided ids added, and a running node request list started as the owner asked on 13 September. **Extract** added of the [13 September exchange](../../notes/review-exchange-2026-09-13-extract.md). **Update** to 00 §2.6 and 06 §6 pointing at the new substrate; decisions S30 to S37 recorded in 10 during the week.

## 2026-09-10

**Extract** added of the [8 September email exchange](../../notes/review-exchange-2026-09-08-extract.md) with the reviewer: a cystic lesion with a mural nodule as a second component case, the FindingClass-versus-DataElement boundary, how the definitions are consumed, and RadLex anatomy gaps; its open items are listed at the end and carried on the working to-do list.

## 2026-09-09

**Update** extending the correction below to every subtype: the six pleural effusion subtypes and the chronic, emphysematous, and xanthogranulomatous pyelonephritis nodes now assert their own scope, modality, region, subspecialty, sex, and age edges (10 C18), so their mats and hover cards show context again without any propagation. The four committed mats and trees regenerated. The owner's words recorded verbatim on 10 S13.

**Correction** to subtype semantics and the mat renderer: `SUBTYPE_OF` no longer supplies scope or context from a parent, and no mat or hover card labels anything as inherited. Acute pyelonephritis now carries explicit scope, modality, region, subspecialty, sex, age, course, and etiology assertions, preserving the displayed context without implying OOP-style inheritance. Added focused regression coverage.

## 2026-09-08

**Review** of the single-page knowledge-graph viewer placed in `raw_sources/` on this date, written up as [a note](../../notes/viewer-review-2026-09-08.md): its model in our terms, nine deviations, the new questions it raises, and twelve harmonization proposals, none decided. Pointers added in 06 §3 and §4. The plan for queue item 1, the part-solid nodule, is in `docs/plans/2026-09-08-part-solid-nodule.md`; nothing in the graph or the pictures changed.

## 2026-09-04

**Update** to 06: rewritten as a current-state handoff (start here, what exists, waiting on the owner, the queue in order, half-baked, decisions that belong to others, housekeeping); the dated narrative it carried is in this log.

**Research** added [ontology background and follow-up questions](../../notes/ontology-background-research-2026-09-04.md), connecting primary standards to proposed examples for target identity, assertion context, negation, formal semantics, mappings, and diagnostic reasoning. Recommendations remain separate from model decisions.

**Update** integrating knowledge that had only lived in the working session: the Hood taxonomy profile as a note with a `SOURCES.md` entry; the code-lookup policy folded into 03 §2.1 and an "adding a node" step in the graph README; the purpose of the pictures at the top of 09; the observation that only relationship sourcing now separates Diagnosis from FindingClass, in 03 §1 and 07; a pointer from 07's open question 2 to 10 S18. Process and tooling kept apart in a new [`tools/README.md`](tools/README.md) and a lessons section in the exploration review.

## 2026-09-03

**Report plane, second round.** Added “Right kidney is unremarkable” as an absent renal-abnormality Observation, bound presence to both negative-only Grouping nodes, restricted anatomy in the report picture to referenced locations and scope paths, and made every observation- and definition-space relationship visibly land with source dots and target arrowheads.

**Report plane example.** Added a text-anchored JSON Lines report and a generated two-plane picture for one pyelonephritis sentence. The example shows five report Observations, observation-space relationships, pointers into definition classes, anatomy, and elements, and sided anatomy satisfying unsided scope through explicit `SUBTYPE_OF` edges. Added the report validator/renderer, four-value severity scale, sided perirenal-space nodes, worked-example explanation, and generated-site page.

**Restructure** for the mat-and-tree work. Added [09 The Mat and the Tree](09-mat-and-tree.md) as the display specification and [10 Decision Record](10-decision-record-2026-09-02.md) with every decision marked by provenance and sorted into structure, display, and content. Retitled 08 to [Two Worked Examples](08-worked-examples.md) and moved its decisions section into 10. Created `archive/` for superseded material and `explorations/` for the two rounds of diagram alternatives, both with their own indexes. Extended the bundle checker to subdirectories and to treat `log.md` as reserved. A separate cleanup plan for incidental documentation issues is in `docs/plans/2026-09-03-doc-cleanup-plan.md`.

## 2026-09-02

**Creation** of the mat and the tree. `tools/render_cards.py` replaced `tools/render_constellation.py` (deleted with its view files and diagrams) after two rounds of agent alternatives were reviewed. Four committed diagrams: two mats, two trees. The site's node pages carry the mat with hover detail; tree pages add a click layer.

**Update** to the graph. `required` removed from every `HAS_ELEMENT` edge, spec, and renderer. `graph/concepts.jsonl` added: RadLex ids for modality, region, and subspecialty; provisional codes for etiology, sex, age, and time course. Element-level external codes added. Subspecialty, sex, age, and time-course edges added to the two example families. Placeholder concept ids replaced throughout.

**Creation** of the canonical graph (`graph/*.jsonl`), the loader and validator (`tools/graph.py`), the spec converter (`tools/spec_to_graph.py`), the two worked examples as graph files with report-plane samples, and the site builder (`tools/build_site.py`). Added 08 and amended 01, 03, 06, 07 for the decisions of the day.

## 2026-09-01

**Creation** of [07 The Finding and Diagnosis Relationship Family](07-relationship-family.md).

## 2026-08-21

**Creation** of the bundle: 00 to 06, the object-dossier renderer and specs, and `docs/check_bundle.py`.
