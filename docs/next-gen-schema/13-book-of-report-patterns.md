---
type: Worked Example
title: The Book of Report Patterns
description: How the assertions of a single report are represented, pattern by pattern. It leads with the basic pattern, a finding that is seen recorded as one Observation (what, where, quote, provenance, and a table of attributes, with certainty unmarked, or flagged near-certain or possible, on each attribute and on the location), of which every other pattern is a variation. The worked reports so far are pyelonephritis with remainder negation, a pleural effusion in the setting of pneumonia, and a part-solid nodule with its solid component.
tags: [next-gen-schema, examples, report-patterns, two-plane, patient-context, foundation-context]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-opus-5.5"], at: 2026-10-24 }
sources:
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; D34 and S70 call for this book, S82 and C20 shape its first entry
    author: "human:talkasab"
  - id: graph
    resource: /docs/next-gen-schema/graph/README.md
    title: The merged graph the entries point into, the reviewer's definition graph plus our additions
  - id: pictures
    resource: /docs/next-gen-schema/09-mat-and-tree.md
    title: The display grammar of the two-plane picture (section 7)
  - id: examples
    resource: /docs/next-gen-schema/08-worked-examples.md
    title: The two worked families the entries draw on
---

# The Book of Report Patterns

**Status:** Draft, begun 23 September 2026. The owner asked for this book on 13 September (D34) and on 23 September set its terms: the owner and Claude build it together, one example per turn, on the reviewer's graph principles and node types and our pictures, the two-plane picture above all (S70). Where examples are authored in the long term is open with her; for now they are JSON Lines fixtures (S71).

## 1. The basic pattern: a finding that is seen

Every pattern in this book is a variation on one: **a radiologist describes a finding that is seen** (the owner, S101). That assertion is recorded as one Observation with five parts. The parts are the owner's; the labels in the left column are Claude's. The object itself, with everything decided about it so far, is described in [the Observation, current understanding](15-the-observation.md).

| Part | What it holds |
|---|---|
| What it is | A reference to a finding class. |
| Where it is | A reference to an anatomic location, with its own certainty when the report hedges it. |
| Quote | The source text of the report. |
| Provenance | When and how the record was generated. If a radiologist did not generate it, whether and when a radiologist reviewed it. A tool's confidence in its own reading goes here, so every certainty on the Observation is the radiologist's. |
| Attributes | A table keyed by references to DataElement or Measurement definitions. It holds the finding's presence (almost always, though not necessarily for a description of a normal structure), its change from prior when the report states one, and its other properties: a size, a "color" (radiodensity, echogenicity, MR signal), enhancement, possibly with its dynamics, and so on. Each descriptor is a sub-object. Each attribute has its own certainty. |

The location and the attributes describe the finding as the radiologist reported it. The provenance describes the record, and nothing in it changes what the radiologist said.

**Certainty** (S136) is the radiologist's, as the report conveys it. A flat statement carries no marking; a qualified one carries one of two flags. Whether the thing is there or not is in the value itself (present or absent), never in the flag:

| Flag | Meaning |
|---|---|
| none | Stated flatly: 99.5% or more. |
| near-certain | A conclusion that leaves the door open to other possibilities: about 97 to 99.5%. |
| possible | Anything less than near-certain. |

Radiologists hedge in many ways and use the words inconsistently, and what a report conveys can differ widely from what its author meant (the owner, S104), so the flags record only what the report conveys.

Certainty goes on each attribute and on the location, not on the Observation as a whole, and each is unmarked unless the report qualifies it. Doubt about whether a finding is there goes on its presence; doubt about where it is goes on its location. A hedge on an absence works the same way: "no definite" and "no [modality] evidence of" are absent, near-certain (the owner, S104). The second has a common wording of its own: "no sonographically evident ureteral calculi", "no CT-evident infection or inflammation", "no radiographically evident osteomyelitis". The modality named adds nothing: every Observation is made in the context of one exam, which has a modality, and every absence is an absence of evidence visible on that modality (the owner, S104). So "no evidence of" is near-certain with or without one, and "No definite pulmonary nodule identified on radiograph" (chest radiograph, 15 March 2022) is pulmonary nodule, absent, near-certain. The finding class never carries a certainty: doubt about what a finding is becomes a second Observation, of the more specific finding, whose presence is uncertain. The second example below shows this.

**Two examples.** Both are from the sample reports of the imaging-problem-list project ([example2](https://github.com/openimagingdata/imaging-problem-list/tree/dev/sample_data/example2), CT abdomen and pelvis of 3 November 2022). The layout is Claude's. Names stand for definitions; each pattern's entry gives the ids.

> Moderate sigmoid diverticulosis is present, increased from mild on prior exam (April 2006), without evidence of diverticulitis.

```
Observation
  what         colonic diverticulosis
  where        sigmoid colon
  quote        "Moderate sigmoid diverticulosis is present, increased from mild on prior exam (April 2006)"
  provenance   generated by an extraction tool (name, version, date); not yet reviewed by a radiologist
  attributes
    presence            present
    severity            moderate
    change from prior   increased
                          from: mild, on the exam of April 2006
```

The rest of the sentence, "without evidence of diverticulitis", is a second Observation: diverticulitis, absent, at the sigmoid colon. "From mild, on the exam of April 2006" is part of the change the radiologist asserts in this report. Connecting it to the April 2006 Observation is the separate matter of linking across time (S102; [notes](../../notes/longitudinal-linking-ideas.md)).

> A small 6 mm hypodense lesion is present in segment 6 (image 22, series 2), too small to characterize, likely representing a simple cyst.

```
Observation
  what         hepatic lesion
  where        segment 6 of the liver
  quote        "A small 6 mm hypodense lesion is present in segment 6 (image 22, series 2)"
  provenance   generated by an extraction tool (name, version, date); not yet reviewed by a radiologist
  attributes
    presence      present
    size          6 mm, single dimension, method not stated
    attenuation   hypodense

Observation
  what         simple cyst of the liver
  where        segment 6 of the liver
  quote        "too small to characterize, likely representing a simple cyst"
  provenance   as above
  attributes
    presence      present   possible
```

"Likely representing a simple cyst" hedges what the lesion is, not whether it is there, so the lesion's presence stays unmarked and the simple cyst is a second Observation whose presence is flagged possible. How the two Observations are tied together as one lesion and its reading is the variation of a finding with its interpretation, and gets its own entry. Flagging "likely" as possible is Claude's reading and is open (S104).

**Open in these examples.**
- Which report phrases take which flag: Claude's placement is in [the Observation document](15-the-observation.md), and "likely" is the doubtful one.
- Where "image 22, series 2" goes: the owner's parts have no place for a reference into the images.
- Whether "small" is a descriptor in its own right when a size is given.

**The sample extractions carry no provenance at all,** and they record only presence and location: no severity, no size, no change from prior.

**The entries below are worked reports whose fixtures keep values and measurements in separate tables and carry a hedge as a phrase on the whole Observation, with no certainty flags and no provenance** ([15 §8](15-the-observation.md)). They are to be reorganized as variations on this pattern, one pattern to a section (the plan of 23 October 2026).

## 2. What an entry is

Each entry has four parts:

1. **The report language.** One or two sentences, as a radiologist would write them.
2. **The two-plane picture.** The report text and its Observations in the upper band, the **Patient Context**, and the definitions they point into in the lower band, the **Foundation Context** (S68, D35). The picture is generated by `tools/render_report.py` from the entry's fixture in `examples/`, which the checker validates and byte-checks.
3. **The definitions it needs.** Every definition node the Observations point at, with its source and status.
4. **What it proves.** One paragraph: what the pattern shows the model can say, and what it needed to say it.

The patterns are the point. An entry earns its place when it shows a way radiologists write that the model has to handle, not when it adds clinical coverage.

## 3. How to read an entry

**Hers and ours.** The Foundation Context is the reviewer's definition graph plus our additions ([graph README](graph/README.md)). Her ids have plain prefixes (`FC-000021`); ours come from reserved blocks in the same prefixes (`FC-900001`), plus `GR-9xxxxx` for the Grouping nodes she does not have (S72). The definitions table of each entry says which is which.

**Status.** A line of ours carries a status (S73). `proposed-to-reviewer` means it implements one of the owner's dispositions of 16 September that goes beyond her build. `pending-confirmation` means it is ours, consistent with her build, and awaiting joint confirmation. No status means it is carried over unchanged in meaning. None of the dispositions is agreed with her; "pending the reviewer" in this book always means that (S49).

**Two kinds of relationship.** Relations between Observations (`SUPPORTS`, `ASSOCIATED_WITH`, `HAS_COMPONENT`, `EXCEPT`) belong to the report plane. They are the radiologist's act in this report, never an instance of a definition edge, and their names are provisional (S22, S24, S25). Edges between definitions (`MAY_MANIFEST_AS`, `MAY_CAUSE`, `SUBTYPE_OF`) are standing potentials in the Foundation Context.

**Unreviewed content.** Every content value in these reports is hypothetical (C16). Clinical content we authored (definitions, typicality and specificity, code choices) is Claude's and unreviewed (10 §C); her clinical content is marked provisional in her own build.

## 4. Pyelonephritis, with remainder negation

> Left kidney demonstrated striated nephrogram, mild hydronephrosis, and perinephric stranding, consistent with pyelonephritis. No associated abscess. Non-obstructing stone measuring 4 mm in the upper pole of the right kidney, unchanged. Right kidney is otherwise unremarkable.

The text is the owner's sentence of 3 September restored, with his two additions: the stone, and "otherwise" in the last sentence (C20). The fixture [`examples/pyelonephritis.report.jsonl`](examples/pyelonephritis.report.jsonl) carries this text and generates the whole-report picture below.

![Pyelonephritis with remainder negation: the whole report, Patient Context above Foundation Context](diagrams/report-pyelonephritis.svg)

![Pyelonephritis left-kidney figure with supporting findings and absent abscess](diagrams/report-pyelonephritis-left.svg)

*Left kidney: three findings support pyelonephritis; renal abscess is absent.*

![Pyelonephritis right-kidney figure with calculus, absent hydronephrosis, and exception relation](diagrams/report-pyelonephritis-right.svg)

*Right kidney: the calculus is the exception to the otherwise absent renal-abnormality grouping.*

**The Observations.**

| Report language | Observation | Location |
|---|---|---|
| "striated nephrogram" | striated nephrogram, present | left kidney |
| "mild hydronephrosis" | hydronephrosis, present, severity mild | left kidney |
| "perinephric stranding" | perinephric fat stranding, present | left perirenal space |
| "consistent with pyelonephritis" | pyelonephritis, present, near-certain (Claude's placement of "consistent with") | left kidney |
| "No associated abscess" | renal abscess, absent | left kidney |
| "Non-obstructing stone measuring 4 mm in the upper pole of the right kidney, unchanged" | renal calculus, present, 4 mm, interval change unchanged | superior pole of right kidney |
| "Non-obstructing" | hydronephrosis, absent | right kidney |
| "Right kidney is otherwise unremarkable" | renal abnormality, absent | right kidney |

The fixture and its pictures still carry "consistent with" as a phrase on the whole Observation, not as a flag on its presence.

Report-plane relations: each of the three left-kidney findings `SUPPORTS` the diagnosis; the absent abscess is `ASSOCIATED_WITH` the diagnosis; the absent renal abnormality has an `EXCEPT` relation to the stone (S82).

**The definitions it needs.**

| Node | Id | Source | Status |
|---|---|---|---|
| striated nephrogram | FC-000026 | hers | |
| hydronephrosis | FC-000035 | hers | |
| perinephric fat stranding | FC-000027 | hers | |
| pyelonephritis (diagnosis) | DX-900002 | ours | proposed to the reviewer (S57); her build argues there is no unqualified pyelonephritis parent |
| acute and chronic pyelonephritis, under it | DX-000021, DX-000022 | hers; the `SUBTYPE_OF` edges are ours | proposed (S57) |
| renal abscess | DX-900008 | ours, under the paired renal lesion diagnosis DX-900009 | proposed (S57, S78) |
| renal calculus | FC-900005 | ours (RadLex RID38586 "renal calculus") | new, pending confirmation; the class definition and its bindings are Claude's and unreviewed (C20) |
| renal abnormality | GR-900002 | ours | Grouping, which her build lists as unresolved, not rejected |
| presence, severity, interval change | DE-000001, DE-000020, DE-000015 | hers | |
| single spatial dimension, method not otherwise specified | MS-900001 | ours | proposed (S60) |
| left kidney, right kidney, left perirenal space | RID29663, RID29662, RID32987 | RadLex, through the anatomic locations overlay where it has them (S53) | |
| superior pole of right kidney | RID33424 | native RadLex; the overlay lacks the kidney poles (C20) | |

Renal calculus sits under renal abnormality in the taxonomy (the owner, on S79), so the right-kidney sweep covers it; that is why the stone needs the exception.

**What it proves.** The diagnosis is no more specific than the radiologist made it: the report says pyelonephritis, so the Observation points at the pyelonephritis diagnosis and not at acute pyelonephritis, however obvious the acute picture is (C14). A named finding can be stated absent: "No associated abscess" is renal abscess with presence absent, not a missing Observation. A whole category can be stated absent: "unremarkable" is the renal abnormality Grouping with presence absent at the right kidney, the category sweep of S29. And the remainder can be stated absent: "otherwise unremarkable" is that same sweep plus an `EXCEPT` relation to the one Observation at that location it does not cover, the stone. Together they say "nothing else here" (S82), a pattern the owner calls "an annoyingly common pattern for radiologists", and one her coverage list marks as not representable. Finally, "non-obstructing" is not a quality of the stone: it is the associated finding, hydronephrosis, stated absent on that side (S59).

**Pending the reviewer.** The paired pyelonephritis and renal lesion diagnoses and the family top for the 4 mm size are proposals (S57, S60). The remainder-negation pattern is **to be put to her** in the next note, with the right-kidney figure as the example (S82). It is framed as the owner framed it: the exception relation is an observation-space entity, outside the semantic definitions, so nothing about it is asked of her graph. The one thing her definitions must supply is the Grouping node the sweep anchors on.

## 5. Pleural effusion in the setting of pneumonia

> Moderate left pleural effusion, in the setting of pneumonia.

![Pleural effusion in the setting of pneumonia: Patient Context above Foundation Context](diagrams/report-pleural-effusion.svg)

**The Observation.** One: pleural effusion, present, amount moderate, in the left pleural space. "In the setting of pneumonia" is not an Observation. The report does not assert pneumonia in this study, so pneumonia is drawn as context: a definition the reader needs in view, listed in the fixture's `context` line ([`examples/pleural-effusion.report.jsonl`](examples/pleural-effusion.report.jsonl)).

**The definitions it needs.**

| Node | Id | Source | Status |
|---|---|---|---|
| pleural effusion (finding) | FC-000021 | hers | |
| presence, amount | DE-000001, DE-000016 | hers | |
| pneumonia, and its `MAY_CAUSE` edge to pleural effusion (frequent) | DX-000016, EDGE-000687 | hers | |
| left pleural space | RID1363_RID5824 | the anatomic locations overlay's compound sided id, used as it is until RadLex mints real ids (S53) | |

The scope check walks from the compound sided id to the pleural space (RID1363) through the overlay's unsided relation.

**What it proves.** A finding whose side is carried by its location needs no side element: the left pleural space satisfies her effusion's pleural-space scope. The report's "in the setting of" is weaker than causation, and the model keeps it that way: the causal potential lives once in the Foundation Context, as her `MAY_CAUSE` edge from pneumonia, and the Patient Context asserts only the effusion. Everything this entry uses is hers except the sided anatomy id, which is the overlay's.

**Pending the reviewer.** Nothing in this entry's definitions is ours. How a report marks context that is neither observed nor concluded ("in the setting of", "given the history of") is a report-plane question for the book, not for her graph.

## 6. A part-solid nodule with its solid component

> There is a 14 mm part-solid nodule in the right upper lobe with a 6 mm solid component.

![A part-solid nodule with its solid component: Patient Context above Foundation Context](diagrams/report-part-solid-nodule.svg)

**The Observations.** Two, joined by a report-level `HAS_COMPONENT` relation ([`examples/part-solid-nodule.report.jsonl`](examples/part-solid-nodule.report.jsonl)). The nodule: part-solid pulmonary nodule, present, pulmonary lesion composition part-solid, 14 mm, in the right upper lobe. The component: the solid component of a part-solid pulmonary nodule, present, 6 mm. The component states no location and takes its whole's.

**The definitions it needs.**

| Node or edge | Id | Source | Status |
|---|---|---|---|
| part-solid pulmonary nodule | FC-000007 | hers | |
| its defining value, pulmonary lesion composition = part-solid | `HAS_VALUE_CONSTRAINT` to V-000011 | hers (S56); her graph names the element attenuation | the name is the owner's (S88, S98), to be put to her |
| pulmonary nodule, its parent, with the lung scope and the lobe refinement rule | FC-000005, ARR-000001 | hers | |
| solid component of part-solid pulmonary nodule | FC-000009 | hers | |
| `HAS_COMPONENT` part-solid nodule → solid component | EDGE-000213 | hers; the minimum count of one is our overlay | proposed (S58) |
| `COMPONENT_OF` solid component → part-solid nodule | EDGE-000226 | hers | |
| single spatial dimension, method not otherwise specified; mean diameter recommended on pulmonary nodule | MS-900001, MS-000003 | the family top is ours, mean diameter hers; the recommendation is our prop | proposed (S60, S61) |
| presence, pulmonary lesion composition | DE-000001, DE-000002 | hers; DE-000002 is named attenuation in her graph | the name is the owner's (S88, S98), to be put to her |
| upper lobe of right lung | RID1303 | RadLex | |

**What it proves.** A named subtype is its parent with one value fixed. The part-solid nodule carries no composition element of its own; it fixes the composition value its parent binds, so the report may state "part-solid" and still reach the same class a reasoner would compute from the value (S56). Everything else it has, it inherits: the lung scope, the refinement rule that lets "right upper lobe" satisfy it, and the elements and measurements of pulmonary nodule (S55). The whole must have the part, and her two component edges say so from each side, with the proposed minimum count of one on the whole's edge (S58). And "14 mm" is recorded at the top of the single-dimension family, not at mean diameter: the report does not say how the nodule was measured, and the class's preferred method is a recommendation, never a default a report value inherits (S60, S61).

**Pending the reviewer.** The minimum count (S58) and the measurement family top with its recommended method (S60, S61) are proposals. Her graph names the element attenuation; the owner's name for it is pulmonary lesion composition, since attenuation is a measurement in Hounsfield units (S88, S98), and the rename is to be put to her.

## 7. Next entries

From [the punch list](../plans/2026-09-14-example-punch-list.md), one per turn with the owner: the renal cyst family with the mural nodule (the part that occurs only in a complex cyst, `COMPONENT_OF`), and the group finding of D34, "Multiple pulmonary nodules are essentially unchanged, including a 6 mm nodule in the left lower lobe ... and a 5 mm nodule in the lingula", whose described members are exemplars, not the whole group.
