# Plan: book entries from the lung staging demonstration

**Written:** 2026-10-19 by Claude, at the owner's request ("look at what we're talking about in our proposed lung cancer use case and see the new patterns we have and use those to flesh out our book of report representation patterns"). **Status:** superseded 2026-10-23 by [the plan built on the basic observation](2026-10-23-report-patterns-from-the-basic-observation.md); kept as history. **Commits:** the owner approves each one, and the messages are written for a reader of the history.

## Goal

The book ([`13-book-of-report-patterns.md`](../next-gen-schema/13-book-of-report-patterns.md)) is the comprehensive documentation of the report patterns (owner, 2026-10-23). Every pattern the lung staging report uses ([`14-lung-staging-demonstration.md`](../next-gen-schema/14-lung-staging-demonstration.md), section 2) is documented there with its lung example. That includes the patterns another report in the book already illustrates. An earlier draft of this plan skipped those as "covered", and the owner rejected that: nothing is left out because an example exists somewhere else.

## Patterns the lung report shares with the book's current examples

The book is organized by report today, so each of these is documented only as part of another report's entry. The lung example is added to each.

| Pattern (working title) | Lung report language | Where the book shows it now |
|---|---|---|
| A named finding stated absent | "No pleural effusion, pleural nodularity, or pneumothorax." "No pericardial effusion." "No chest wall mass." | §3, pyelonephritis: "No associated abscess" |
| A category stated absent | "The adrenal glands are normal." | §3: "Right kidney is otherwise unremarkable" |
| "Otherwise unremarkable" | "The visualized upper abdomen is otherwise unremarkable." Here nothing is excepted, because everything said before it about the upper abdomen is a negative (S100). | §3: the right kidney, where the stone is the exception |
| A diagnosis with a stated confidence, supported by findings | "Highly suspicious for primary lung cancer." | §3: "consistent with pyelonephritis" |
| A finding qualified by values | "Spiculated." "Moderate centrilobular emphysema, upper lobe predominant." "Mild degenerative changes." | §3: "mild hydronephrosis" |
| A subtype that is its parent with one value fixed | "A part-solid … mass" | §5: the part-solid nodule |
| A whole with its component | "… with a solid component measuring 3.4 cm in long axis" | §5: the nodule's solid component |
| A location finer than the scope | "In the anterior segment of the right upper lobe" | §5: "in the right upper lobe" satisfies the lung scope |
| A size with a stated method (new contrast) | "4.1 cm in total long axis." "1.6 cm in short axis." | §5 shows only the other side: "14 mm", with no method stated, is recorded at the top of the measurement family |

**Open: how the book is organized.** Documenting patterns comprehensively points to one section per pattern, each with all its examples from any report. The worked reports (pyelonephritis, pleural effusion, the part-solid nodule, lung staging) would then be the sources the pattern sections draw on, each kept whole once with pointers to its patterns. The alternative is to keep one entry per report and add an index of patterns. The owner decides before any entry is written.

## Patterns the book does not yet show

Each candidate has the report language, what is new about it, and whether the reading is settled. "Settled" means the lung write-up's result-graph blocks and section 4.4 already record the owner's reading. A candidate is a working title, not an agreed term.

| # | Pattern (working title) | Report language | What is new | Reading |
|---|---|---|---|---|
| 1 | Exception to the primary | "No separate nodules in the right upper lobe, in the other ipsilateral lobes, or in the left lung." | An absent parent class covers its subtypes, so a second mass is ruled out as well as a nodule. "Separate" is the exception to the primary. "Other ipsilateral" is read against the primary's side. | Settled (S82, S96, S99) |
| 2 | A measured structure that supports the abnormal call | "An enlarged right lower paratracheal lymph node measures 1.6 cm in short axis." Contrast: "The main pulmonary artery measures 2.7 cm." | The measurement belongs to a description of the structure, separate from the call that it is abnormal. Two Observations when a call is made, one when it is not. | Settled (S90 is a proposal to the reviewer, S92) |
| 3 | "Normal" as a specific abnormality stated absent | "The heart is normal in size." "The thoracic aorta is normal in caliber." "Normal caliber without wall thickening." | "Normal" names no finding; the reading picks out the abnormality it denies: cardiomegaly, aortic dilation, esophageal dilation. | Settled (S92) |
| 4 | One finding denied across a list of locations | "No right upper paratracheal, left paratracheal, prevascular, aortopulmonary window, subcarinal, or paraesophageal lymphadenopathy." | One finding, many locations. An unsided location covers both sides, and a location covers what it contains ("left paratracheal" covers the upper and lower stations). | Settled (S85) |
| 5 | A lesion's relation to its neighbors, denied | "The mass is surrounded by lung parenchyma, with no pleural contact." "No mediastinal invasion." | An absent component with no location means none anywhere. Invasion is a kind of contact, so no contact already entails no invasion. | Settled; the "none anywhere" reading is a result-graph convention |
| 6 | A diagnostic adjective on a finding | "Mild atherosclerotic calcification." | One phrase, two Observations: the finding, and the diagnosis it manifests. | Settled (owner, 2026-10-16) |
| 7 | A plural that is a severity, not a group | "Moderate coronary artery calcifications." | The plural is one finding with a severity, not a group of individual findings. It is the contrast case for the planned group-finding entry. | Settled (S89) |
| 8 | One hedged diagnosis spread over two sites | "Enlarged right lower paratracheal and right hilar lymph nodes, suspicious for nodal metastases." | One phrase yields a diagnosis Observation at each node, each with its confidence and supported by that node's finding. The impression points at the same Observations the findings section made. | Settled |
| 9 | A diagnosis denied over regions | "No evidence of distant metastatic disease in the chest or upper abdomen." | A diagnosis absent at two regions. The suspected nodal metastases are regional, so they are not an exception. What the absence rules out depends on the primary, and a rule reads that. | Settled (S86, S93) |
| 10 | A staging assessment resting on the findings | "cT2a cN2a cM0, stage IIIA. T2a based on the 3.4 cm solid component; N2a for a single involved ipsilateral mediastinal station." | An assessment of the cancer Observation, with a category on each axis and links to the Observations each category rests on. | Settled (S86, S97) |
| 11 | A negative qualified by the exam | "No central pulmonary embolism, within the limits of a non-dedicated study." | A stated limitation of the exam qualifies a negative. "The visualized upper abdomen is otherwise unremarkable" was in this row, and is no longer: it is the abdominal abnormality grouping, absent, at the upper abdomen, and "visualized" adds nothing (owner, 2026-10-23, S100). That is the book's existing category-absent pattern, so it needs no entry. | **Open:** whether "within the limits of" needs any representation |
| 12 | The same lesion as on a prior exam | "Corresponding to the nodule on the screening CT." | It identifies this mass with an Observation of an earlier exam, and the class has changed from nodule to mass. | **Open:** not discussed in the lung write-up; needs the owner's reading first |

Out of scope: the recommendations (S87).

## Recommended order

1. Settled patterns first. They exercise what exists and need the fewest new pieces: 1 and 2, which were already queued, then 3, 6, 7, 5, 8, 9.
2. Then 4 and 10, which each need something new in the tools (below).
3. Then the open patterns, 11 and 12, each after the owner's reading.

The owner can reorder at any point.

## Per entry, one per turn with the owner

1. **Confirm the report language and the reading** with the owner. Settled readings are restated, not reopened.
2. **Definitions.** Most lung definitions exist only as pseudo-code in the demonstration (§3), not in `graph/`. Add only what this entry needs, in the reviewer's line shapes and from our reserved id blocks, with a status:
   - `pending-confirmation` for content consistent with her build.
   - `proposed-to-reviewer` where the entry carries a proposal.

   Proposed home: a new `graph/lung.jsonl`. Anatomy that is not in the anatomic locations data stays provisional and separate from everything else; how it is stored is settled at the first entry that needs it.
3. **Fixture and picture.** Write `examples/<slug>.report.jsonl`, render it with `tools/render_report.py`, and look at the picture.
4. **Book section,** in the four parts of 13 §1. The definitions table says which nodes are hers and which are ours. "Pending the reviewer" lists only her side. Report-plane readings stay out of the definition rows.
5. **Check:** `python3 docs/check_bundle.py` gives 0 errors. Update the log and this plan.
6. **Suggest a commit** and ask.

## Tool work the candidates need (known now)

- **Pattern 2:** the report renderer accepts an Observation subject only if it is a FindingClass, a Diagnosis, or a Grouping. A description of a normal structure (the Anatomy Description proposal, S90) has no node type in either graph, so the entry needs a way to draw it as a proposal.
- **Pattern 4:** the stations are provisional anatomy, outside RadLex and the anatomic locations data. The scope check has to walk containment for them ("left paratracheal" covers the upper and lower stations).
- **Pattern 10:** an assessment with categories and "rests on" links is a new kind of report-plane object for the renderer.
- **Patterns 1 and 9:** each states one absence at several locations. Either the fixture has one Observation per location, or the renderer accepts a list. Decide at the first of them.
- **Composition:** the element "attenuation" is due to be renamed "pulmonary lesion composition" (to-do item 17). Any entry that uses it should come after the rename, or name it as it stands and say so.

## Done means

Every pattern in both tables is documented in the book with its lung example, or the owner has dropped it. The open ones have the owner's readings recorded, or are listed as open in the book's section on next entries. The checker gives 0 errors, and the log and the to-do list match.
