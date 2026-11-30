# Plan: the lung cancer staging demonstration

**Written:** 2026-10-14 by Claude, at the owner's direction. **Status:** in progress. **Owner approves each commit; do not commit.**

## Goal

This work **enables** a later presentation of the example to stakeholders; it does not make the presentation (owner, 2026-10-15). What it produces now:

1. **The clinical scenario and report text** that the presentation will be based on.
2. **Pseudo-code of the proposed nodes and edges** needed in the definition graph to represent the report in the result graph.
3. **Notes on changes** needed to the existing definitions and the provisional graph content.

**Who it goes to.** The reviewer, an ontology engineer and not a clinician, who is primarily responsible for the structure of the finding class, diagnosis, and related part of the definition graph (not the anatomy part, not the exam types). She makes the structural changes and adds what is proposed to the provisional definition graph. The owner then builds the result graph from it; the result graph definition is the owner's for now. Both then draw their areas, and the owner probably the two-plane picture as well.

So the package must keep structure apart from content, keep the definition graph apart from the result graph, and route anatomy items to the anatomy track and result-graph conventions to the owner.

The owner's emphasis (2026-10-14): thoracic lymph node stations and the assessment of lymphadenopathy in lung cancer, because much of the staging turns on them.

The owner's decision on the case (2026-10-14): **a fairly clean case.** "We're aiming to show off the overall network of related concept and how they can be used together. Even a clean case has enough interrelated findings/pertinent negatives, measurements, and assessments to be illustrative. Introducing additional compliction isn't what's wanted here." So there are no borderline nodes, no ambiguous station boundaries, and no judgement calls that change the stage. The nodal detail is there to make the definitions right, not to make the case hard.

The owner's decision on the exam (2026-10-14): **the initial diagnostic contrast CT only**, "with the expectation that there will be further refinement on a PET/CT (which we can maybe even recommend, along with the brain MRI)." No unenhanced phase through the upper abdomen ("too complicated"), so the adrenal adenoma Claude had proposed is dropped.

The owner's decision on the primary (2026-10-14): **a part-solid mass**, "so we can demonstrate the whole component structure issue." Claude's conditions, accepted: predominantly solid (4.1 cm total, 3.4 cm solid), so T stays T2a by the solid component while the whole would read T2b; found on a baseline screening CT rather than as a new nodule; both sizes reported.

The current RadElement content is a historical curiosity and is ignored for this work (owner, 2026-10-14, given to the research agent directly; recorded in the references).

## Steps

- [x] **Reference material.** A research agent gathers current, cited sources on AJCC 9th edition lung cancer staging, with the lymph node map and the nodal assessment in depth. Output: [the staging references](2026-10-14-lung-staging-references.md). Done 2026-10-14; Claude checked the stage table and the 9th edition changes against what is known, and confirmed the RadElement mediastinal node set directly from its API. The owner has not yet reviewed it.
- [x] **The scenario.** Worked with the owner, one piece at a time: the patient, the history, the exam, what the images show, the stage it lands on and why. Accepted 2026-10-14; in [the example](2026-10-14-lung-staging-demo-example.md).
- [x] **The report text.** Findings and impression for the scenario, in the format of the owner's sample chest CT report from the imaging problem list project. Settled 2026-10-15 in [the example](2026-10-14-lung-staging-demo-example.md), with contrast given generically ("The report is not the MAR").
- [x] **The definition pseudo-code.** The finding classes, diagnoses, groupings, elements, anatomic locations (including the nodal stations), and edges the report needs. Built on the reviewer's node types; new terms agreed with the owner before use. Done 2026-10-16: all seven groups reviewed with the owner, then a final review (S84 to S99); the change notes sorted by who acts on them are section 4 of [the example](2026-10-14-lung-staging-demo-example.md).
- [ ] **Placement.** Decide with the owner where the finished example lives (the book of report patterns, a stand-alone demonstration page, or both) and update the bundle's log and the decision record for any decisions made along the way. **Decided 2026-10-16 (owner):** "Let's make a standalone document and make a readable/attractive HTML version of it to push to the oidm-public bucket." Book entries for single patterns may follow later, one at a time.
  - [x] Bundle document `docs/next-gen-schema/14-lung-staging-demonstration.md`, OKF frontmatter, from the working example; the working example in plans marked as its history.
  - [x] Bundle index entry, log entry, and the decision record rows S84 to S99 pointed at the bundle document.
  - [x] A self-contained HTML version, `docs/next-gen-schema/lung-staging-demonstration.html`, generated from the bundle document by `tools/render_doc_html.py` so it can be regenerated: no external assets, no local paths, no links to unpublished files, readable pseudo-code with the marks set off, responsive and printable.
  - [x] Checks: bundle checker, the denylist sweep, no names, desktop and phone rendering. Done 2026-10-16: checker 0 errors; denylist 0 matches; no private paths, addresses, or external assets; no horizontal page overflow at 1440 px or 390 px, light and dark. One file, 92 KB.
  - [x] Upload the one HTML file to `t3://oidm-public/cde-next-gen/2026-10-16-lung-staging-demonstration.html`; the owner runs the upload command. Verify anonymous retrieval and the hash, and record the URL here. Verified 2026-10-29: https://oidm-public.t3.storage.dev/cde-next-gen/2026-10-16-lung-staging-demonstration.html returns HTTP 200 anonymously, 92,453 bytes, and matches the file as committed in a1b42a0 (sha256 60b00292…). It predates the 23 October reading of "the visualized upper abdomen" (S100); the working copy's regenerated page differs and is not yet uploaded.
  - [x] Suggest a commit message; the owner approves any commit. Committed as a1b42a0.

## Ground rules

- Provisional anatomy is made for this example wherever it is needed, and the changes it implies are kept separate for when the anatomy work is taken up (owner, 2026-10-15: "we need to make PROVISIONAL anatomy to use in this graph, we just need to keep the needed changes separate so we can work on them when we work on anatomy").
- Plain-words clinical reasons are not needed in the package (owner, 2026-10-15).

- Every clinical value in the example is illustrative and says so; structure is kept apart from content.
- Plain words; no document or row numbers in conversation; no coined terms without agreement.
