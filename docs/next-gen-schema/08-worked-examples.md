---
type: Worked Example
title: Worked Examples, Acute Pyelonephritis, Pleural Effusion, and One Report
description: Acute pyelonephritis and pleural effusion re-expressed on the reviewer's definition graph - what is hers, what our additions carry, what moved under the dispositions - with their mats and trees and three reports drawn as Patient Context over Foundation Context.
tags: [next-gen-schema, examples, content, pyelonephritis, pleural-effusion, graph]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5.1", "codex/gpt-5", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; every fact here that is not looked up is marked there as a Claude invention (section C)
  - id: graph
    resource: /docs/next-gen-schema/graph/README.md
    title: The canonical graph these examples are written in
    author: "human:talkasab"
  - id: family
    resource: /docs/next-gen-schema/07-relationship-family.md
    title: The relationship family the examples exercise
    author: "human:talkasab"
  - id: hood
    resource: "https://github.com/openimagingdata/findingmodels"
    title: Per-modality finding taxonomies by Michael Hood, exported 2026-08-15 (lists/ directory), used as test material
  - id: radlex
    resource: "https://bioportal.bioontology.org/ontologies/RADLEX"
    title: RadLex via BioPortal, codes verified 2026-09-01 and 2026-09-02 through the molu lookup tool
  - id: snomed
    resource: "https://bioportal.bioontology.org/ontologies/SNOMEDCT"
    title: SNOMED CT via BioPortal, codes verified the same way
---

# Worked Examples, Acute Pyelonephritis, Pleural Effusion, and One Report

**Status:** Draft, re-expressed on 23 September 2026 on the reviewer's foundation (S69). Most of both families is now hers: her definition graph already carries pleural effusion, its five effusion diagnoses and their causes, acute and chronic pyelonephritis and their manifestations, and the elements and measurements they bind. Our graph files ([`graph/pleural-effusion.jsonl`](graph/pleural-effusion.jsonl), [`graph/pyelonephritis.jsonl`](graph/pyelonephritis.jsonl)) now hold only what hers lacks. The mats and trees under `diagrams/` are generated from the merged graph by the renderer of [09](./09-mat-and-tree.md). This document is about *content*: what each example exercises, what moved, and where its facts came from. Structural decisions are in [10](./10-decision-record-2026-09-02.md) and applied in [03](./03-draft-structures.md) and [07](./07-relationship-family.md).

**Read the provenance before trusting a number.** The owner chose the two examples and the effusion's cause list (C1). Every typicality and specificity value we authored, the subtype trees, the element choices, and the close-versus-exact code matches are Claude's clinical and terminological estimates, unreviewed (10 §C); where her graph carries the same edge, hers is the one in use and ours was dropped. Her own clinical content is marked provisional in her build. The codes were looked up, not invented.

## 1. The decisions these examples forced, and what has since moved

The first round is recorded in [10](./10-decision-record-2026-09-02.md) with the owner's words: one taxonomy unrestricted by the finding or diagnosis label (S1, S2); no propagation of anything over `SUBTYPE_OF` (S3; S13 rejected); confidence in the report plane (S4); lesion, mass, and process as patterns, not nodes (S5 to S7); Grouping as a narrow node type (S8); no required elements (S9).

Two of those moved on 16 September, when the owner took the reviewer's rules. **Inheritance** (S55): a subtype carries its parent's elements, measurements, and edges, so the copies made on 9 September (C18) are gone and the mats show inherited items marked with their source (D36). **Diagnosis and finding** (S57): a diagnosis is never a subtype of a finding; a family term gets a finding node and a paired diagnosis node. Empyema is no longer under the pleural effusion finding; it is under the pleural effusion *diagnosis*, which manifests as the finding at obligate typicality. Nothing is copied onto subtypes. The Grouping node type and the other decisions stand.

## 2. Acute pyelonephritis

![The acute pyelonephritis mat](diagrams/mat-acute-pyelonephritis.svg)

![The renal abnormality tree](diagrams/tree-renal-abnormality.svg)

A diagnosis constituted by a constellation ([02 Q4 and Q5](./02-review-questions.md)).

**Hers.** Acute pyelonephritis (`DX-000021`) and chronic pyelonephritis (`DX-000022`); acute manifests as striated nephrogram (frequent, highly suggestive), perinephric fat stranding (frequent, suggestive), and renal enlargement (frequent, suggestive); chronic as renal cortical scarring (very frequent, suggestive). Hydronephrosis, renal lesion, and renal enlargement with her renal length measurement are her findings too. Acute and chronic are separate classes rather than an acuity value, for the reason her build gives and the [25 August exchange](../../notes/review-exchange-2026-08-25-extract.md) gave before it: the distinction changes the relationships.

**Ours** ([`graph/pyelonephritis.jsonl`](graph/pyelonephritis.jsonl)):

| Addition | Why | Status |
|---|---|---|
| `pyelonephritis` `DX-900002` over her acute and chronic diagnoses | the parent a report names when it does not say which (C14); her build argues there is no unqualified parent, so this is a point to discuss | proposed (S57) |
| `emphysematous pyelonephritis` under acute, `xanthogranulomatous pyelonephritis` under chronic | sub-diagnoses her build lacks | proposed (S57) |
| `renal parenchymal gas`, which emphysematous manifests as (obligate, pathognomonic) | a finding her build lacks | carried over |
| `renal lesion` diagnosis `DX-900009`, paired with her renal lesion finding, with `renal abscess` under it | the abscess was a diagnosis under a finding, which S57 rules out | proposed (S57) |
| acute `MAY_CAUSE` renal abscess (occasional); acute `MAY_PROGRESS_TO` chronic | edges her build lacks | pending confirmation |
| extent on striated nephrogram and cortical scarring, severity on perinephric stranding | our old distribution element is her extent; her build binds neither there | pending confirmation |
| renal enlargement `INTERPRETED_FROM` her renal length | S62 retargets it from the old kidney length binding | pending confirmation |
| the `renal abnormality` grouping and its tree; sex, age, and time course | the negation sweep (S8, S29); standard clinical metadata she defers (S31) | carried over |

**Dropped as duplicates of hers or as contrary to her rules:** our copies of the three acute manifestations and the chronic one, our hydronephrosis and renal lesion nodes, the `OCCURS_WITH` between acute pyelonephritis and hydronephrosis (her rule: co-occurrence relates two findings or two diagnoses, never one of each), modality and subspecialty on diagnoses (her edges run from findings), and the region edges (region is derived, S66).

**Where the families meet her rules awkwardly.** Groupings now pass their scope down (S55), so perinephric fat stranding, scoped to the perirenal space, also inherits the kidney scope of `renal abnormality`, and the pleural effusion diagnoses inherit the pleura scope of `pleural abnormality`. Both are consequences of putting the negation groupings in the inheriting taxonomy; they are listed for the owner and the reviewer rather than patched here.

**What writing it broke, first time round:** RadLex has no striated nephrogram (nearest: spotted nephrogram, RID35573) and nothing for perinephric fat stranding; both were marked as candidates for upstream proposal. `INTERPRETED_FROM` had to widen from assessments to any class that interprets a measurement.

## 3. Pleural effusion

![The pleural effusion mat](diagrams/mat-pleural-effusion.svg)

![The pleural abnormality tree](diagrams/tree-pleural-abnormality.svg)

**Hers.** The pleural effusion finding (`FC-000021`), scoped to the pleural space with presence, interval change, amount, internal complexity, volume, and attenuation in Hounsfield units; five effusion diagnoses (empyema, hemothorax, chylothorax, parapneumonic effusion, malignant pleural effusion), each manifesting as the finding at obligate typicality; parapneumonic effusion progressing to empyema; and causes: heart failure, pneumonia, pulmonary edema, pulmonary embolism, nephrotic syndrome, and lung cancer causing the effusion, malignant neoplastic disease causing malignant pleural effusion. Our element choices for the effusion (size as amount, fluid attenuation, internal complexity) are hers in substance and were dropped.

**Ours** ([`graph/pleural-effusion.jsonl`](graph/pleural-effusion.jsonl)):

| Addition | Why | Status |
|---|---|---|
| `pleural effusion` diagnosis `DX-900001`, paired with her finding, with her five effusion diagnoses and our `hepatic hydrothorax` under it | the paired node of S57; the sixth sub-diagnosis her build lacks | proposed (S57) |
| cirrhosis `MAY_CAUSE` hepatic hydrothorax; pancreatitis `MAY_CAUSE` the effusion | causes her build lacks | pending confirmation |
| the effusion diagnosis `MAY_CAUSE` atelectasis (frequent) and mediastinal shift (occasional) | the old finding-to-finding causation, moved onto the paired diagnosis because her causal edge runs from diagnoses; compressive atelectasis is her atelectasis, whose mechanism element carries "compressive" | pending confirmation |
| pleural thickening, nodular pleural thickening, split pleura sign; empyema and malignant effusion manifesting as them; the effusion occurring with pleural thickening | findings her build lacks | pending confirmation |
| the `pleural abnormality` grouping and its tree; sex, age, and time course on the finding and the diagnosis | the negation sweep; standard clinical metadata | carried over |

**Dropped:** our `expected` hints on the causal edges (heart failure bilateral, pancreatitis left, and so on). Her causal edge carries typicality only, S15 left the property's future open, and the hints were unreviewed (C5); they remain in the history. The idiopathic etiology on the effusion was dropped too: under inheritance it would have reached every effusion diagnosis.

**Causes are edges, not properties**, as before: what RadLex's own `May_Cause` and the Gamuts ontology do ([07 §6](./07-relationship-family.md)). Specificity is omitted on every causal edge; an effusion points nowhere in particular.

## 4. Three reports, two planes

Each picture puts the report's text and Observations above (the Patient Context) and the definitions they point into below (the Foundation Context), the owner's terms of S68, drawn by `tools/render_report.py` from its JSON Lines fixture. These are the first entries of the book of report patterns (D34, S70), which the owner and Claude are writing as a separate document; that book, not this one, is where the patterns are discussed. Every content value here is hypothetical (C16).

![Pyelonephritis: one report drawn as Patient Context over Foundation Context](diagrams/report-pyelonephritis.svg)

**Pyelonephritis** ([fixture](examples/pyelonephritis.report.jsonl)). The report reads: "Left kidney demonstrated striated nephrogram, mild hydronephrosis, and perinephric stranding, consistent with pyelonephritis. No associated abscess. Non-obstructing stone measuring 4 mm in the upper pole of the right kidney, unchanged. Right kidney is otherwise unremarkable." Three left findings support the pyelonephritis diagnosis. Renal abscess is absent on the left. A renal calculus is present at the superior pole of the right kidney, with a 4 mm measurement and unchanged interval status. Right hydronephrosis is absent and associated with the stone. The absent right-kidney `renal abnormality` has an `EXCEPT` relation to the stone, so the negation covers other renal abnormalities there (C20, S82). Hydronephrosis is reported at each kidney because neither anatomy source has a sided renal pelvis; the renderer marks that location as coarser than scope.

![Pleural effusion in the setting of pneumonia](diagrams/report-pleural-effusion.svg)

**Pleural effusion** ([fixture](examples/pleural-effusion.report.jsonl)). "Moderate left pleural effusion, in the setting of pneumonia": her amount element, the left pleural space as the overlay's compound sided id (S53), and pneumonia as context, with her pneumonia `MAY_CAUSE` edge in the Foundation Context.

![A part-solid nodule with its solid component](diagrams/report-part-solid-nodule.svg)

**The part-solid nodule** ([fixture](examples/part-solid-nodule.report.jsonl)). The earlier part-solid nodule work of this bundle is superseded by this report and by the book of report patterns: two Observations joined by a report-level component relation, each size recorded at the single-dimension family top because the report does not state a method (S61), and the component edge carrying the proposed minimum count (S58).

## 5. What the two examples share

- **Both need the Grouping node type** (10 S8): `renal abnormality` and `pleural abnormality`, each a negative-only parent of findings and diagnoses alike, and each still ours.
- **Both needed paired finding and diagnosis nodes** (S57): pleural effusion and renal lesion, and a pyelonephritis parent over her two diagnoses.
- **Both leave most content to her graph.** What we add is sub-diagnoses, causes, and findings she lacks, the groupings, and standard clinical metadata.
- **Both surfaced RadLex gaps** that the upstream-proposal workflow should carry: striated nephrogram, perinephric fat stranding, chylothorax, and a pleural space node in AnatomicLocations.org.
- **Neither has an assessment.** No standardized scheme scores either family, which is the ordinary case and worth having on record.

## 6. Sources

Codes were looked up through the molu command-line tool against BioPortal and UMLS on 2026-09-01 and 2026-09-02, with exact-label matches preferred and near matches recorded as `closeMatch`. Malignant pleural effusion has no exact SNOMED CT concept returned by search and is left unmapped rather than guessed. The Hood taxonomies are the per-modality finding lists in the openimagingdata findingmodels repository, exported 2026-08-15; their shape and the numbers cited here are in [the profile](../../notes/hood-taxonomies-profile-2026-09-01.md).
