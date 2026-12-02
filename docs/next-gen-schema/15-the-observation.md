---
type: Draft Specification
title: The Observation, Current Understanding
description: What the Observation, the assertion object of the result graph, is as of 30 November 2026 - one assertion of a single report, with what it is, where it is, the quote, a provenance record, and a table of attributes; certainty as no marking for a flat statement, or a near-certain or possible flag, on each attribute and on the location; presence and absence; interpretations and differentials; the three measurement patterns; the relations between Observations of one report; how the current report fixtures differ; and what is open.
tags: [next-gen-schema, observation, result-graph, certainty, provenance, report-patterns]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-opus-5.5"], at: 2026-11-16 }
sources:
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; S19 to S25, S51, S59, S82, S101 to S104 and the others cited below are the owner's decisions on the Observation
    author: "human:talkasab"
  - id: patterns
    resource: /docs/next-gen-schema/13-book-of-report-patterns.md
    title: The book of report patterns, which documents the variations on the basic pattern one by one
  - id: sample
    resource: https://github.com/openimagingdata/imaging-problem-list/tree/dev/sample_data/example2
    title: imaging-problem-list sample data, example2 (dev branch) - ten reports for one patient and the findings extracted from each; the source of the examples
---

# The Observation, Current Understanding

**Status:** Draft, 30 November 2026. This gathers in one place what has been decided about the Observation, the object that records one assertion of a radiology report. The decisions are the owner's and are cited by their number in the [decision record](10-decision-record-2026-09-02.md), where the owner's words are quoted. Anything marked **Claude's** is Claude's reading or proposal and is not decided. The variations on the basic pattern are documented one by one in the [book of report patterns](13-book-of-report-patterns.md); this document describes the object they all use.

## 1. What an Observation is

**One assertion of one report.** The basic pattern is a radiologist describing a finding that is seen, and every other pattern is a variation on it (S101). Each such assertion is recorded as one Observation (S19).

**It lives in the result graph.** The result graph, also called the Patient Context (S68), holds what was said about this patient on this exam. The definition graph, the Foundation Context, holds the shared, governed definitions: finding classes, diagnoses, groupings, anatomic locations, data elements, measurements. An Observation points into the definition graph and never adds to it. "Pleural effusion may be caused by pneumonia" is a definition; "this effusion is in the setting of this pneumonia" is a relation between two Observations ([00 §1.3](00-current-understanding.md)).

**It belongs to a single report.** Connecting an Observation to the Observations of earlier or later reports about the same thing is a separate subject, kept apart (S102); its ideas are collected in [`notes/longitudinal-linking-ideas.md`](../../notes/longitudinal-linking-ideas.md). A report's own statement of change ("stable", "increased from 4.0 cm", "new") is part of the single-report Observation, as its change-from-prior attribute (S102).

**It is made in the context of one exam,** which has a modality. Every absence is therefore an absence of evidence visible on that modality, and a modality named in the sentence adds nothing to represent (S104). The exam, its modality, and its date belong to the report, not to each Observation (Claude's reading).

**The external standard.** IHE's Imaging Diagnostic Report profile expresses an Observation as a FHIR `Observation` whose target `BodyStructure` carries the anatomy and the pathologic entity ([00 §1.3](00-current-understanding.md)). The parts below map onto it; the mapping of certainty and provenance has not been worked out.

## 2. Its parts

| Part | What it holds | Decided |
|---|---|---|
| What it is | A reference to the definition the assertion is about: a finding class, a diagnosis, or a grouping. For a description of an anatomic structure, the structure itself is the subject and there is no finding; in the definitions the structure takes its descriptors as a finding class does, and there is no "anatomy description" class (S106; [00 §1.3](00-current-understanding.md)). The finding class never carries a certainty. | S19, S101, S104, S106 |
| Where it is | A reference to an anatomic location. The location is sided when the report names a side, and satisfies the class's anatomic scope by walking the anatomy's hierarchy, so a left kidney satisfies a class scoped to the kidney (S20, S51). The location is not an attribute ([00 §1.3](00-current-understanding.md)). It has its own certainty when the report hedges it. | S19, S20, S51, S104 |
| Quote | The text of the report the assertion comes from, with its position in the report. | S19, S101 |
| Provenance | When and how the record was generated. If a radiologist did not generate it, whether and when a radiologist reviewed it. An extraction tool's confidence in its own reading belongs here, never among the radiologist's certainties. | S101 |
| Attributes | A table keyed by references to DataElement or Measurement definitions, each with its value and its certainty. It holds the finding's presence (almost always, though not necessarily for a normal structure), its change from prior when the report states one, and its other properties: severity, size, a "color" (radiodensity, echogenicity, MR signal), enhancement, possibly with its dynamics, and so on. Each descriptor is a sub-object. | S101, S104 |

**What an attribute may be.** An element named in the table must be one the subject's definition provides, and a value the subject's definition fixes may be stated only as that value: a part-solid nodule's composition can only be part-solid (S56). An attribute the report does not state is simply missing. Nothing fills it in, and a report that states a finding with no attributes besides its presence is complete ([12](12-alpha-structural-comparison.md)).

**What is never an attribute.** Anything that is present or absent about a finding, as opposed to a quality or a measurement of it, is a separate finding: an associated one, or a component (S59). "Non-obstructing" on a stone is hydronephrosis, absent, on that side, as its own Observation (S82). A part with properties of its own, like the solid component of a part-solid nodule, is a component Observation with its own size (S58).

## 3. Presence

Presence is the attribute almost every Observation has (S101), with the values present and absent. An absent finding is an Observation of the finding with presence absent, not a missing Observation (S51). The patterns built on it are in the book of report patterns; the main ones:

- **A broad denial covers the narrower findings.** "No pleural effusion" is pleural effusion, absent, and denies every kind of pleural effusion. Groupings exist partly so that they can be stated absent: "Right kidney is unremarkable" is renal abnormality, absent, at the right kidney (S29).
- **The remainder denied, with its exception.** "Right kidney is otherwise unremarkable" is the grouping absent at the right kidney, with an exception relation to each Observation there that the denial does not cover (S82).
- **A denial with nothing to except.** "The visualized upper abdomen is otherwise unremarkable" is abdominal abnormality, absent, at the upper abdomen; "visualized" adds nothing (S100).
- **Normal structures.** A description of a normal structure need not have a presence (S101).

## 4. Certainty

**The flags** (S136). A flat statement carries no certainty marking. A qualified assertion, or a qualified part of one, carries one of two flags; whether the thing is there or not is in the value itself (present or absent, this location, this size), never in the flag. The certainty is the radiologist's, as the report conveys it:

| Flag | Meaning |
|---|---|
| none | Stated flatly: 99.5% or more. |
| near-certain | A conclusion that leaves the door open to other possibilities: about 97 to 99.5%. |
| possible | Anything less than near-certain. |

Radiologists hedge in many ways and use the words inconsistently, and what a report conveys can differ widely from what its author meant; the flags record only what the report conveys (S104). Wording below near-certain is too imprecise to carry more than one value (S107).

**A hedged presence** keeps the value present, and the flag carries the hedge (S134).

**Interpretations and differentials.** A finding that is plainly present but could indicate one or more diagnoses, none certainly, is recorded as the finding and, apart from it, the reading of what it indicates (S134, S135):

- The interpretation is its own assertion, never a "could indicate" attribute of the finding (S135). A single diagnosis named for a finding ("mass highly suspicious for primary lung cancer") is a diagnosis Observation, its presence flagged, supported by the finding's Observation.
- A diagnosis Observation has its own location, or none if the diagnosis is not localizable, and it need not be the finding's: duodenal inflammation secondary to pancreatitis is a finding in the duodenum and a diagnosis in the pancreas (S137).
- A differential, a named group of diagnoses for a finding, is more than a set of separately supported diagnoses (S138). It is its own assertion that points at the finding and lists the candidate diagnoses in the report's order; each candidate is its own Observation, with its own location and flag, and perhaps its own degree of likelihood (S139). The order is typically meant as decreasing likelihood, though the radiologist is not to be pinned to it (S138). "Right lower lobe opacities, likely atelectasis, though aspiration/pneumonia are possible in the appropriate clinical context" is the opacities, present, and a differential listing atelectasis, then aspiration and pneumonia.

**Where it goes** (S104). Certainty goes on each attribute and on the location, each unmarked unless the report qualifies it. The Observation has no certainty of its own. Doubt about whether a finding is there goes on its presence; doubt about where it is goes on its location. Doubt about *what* a finding is becomes a second Observation, of the more specific finding, whose presence is uncertain: "a small 6 mm hypodense lesion …, likely representing a simple cyst" is a hepatic lesion, present, and a simple cyst, present, possible.

**Hedged absence** (S104). "No definite" and "no [modality] evidence of", including the wording "no sonographically evident ureteral calculi", are absent, near-certain. Since every absence is relative to the exam's modality, "no evidence of" is near-certain whether or not it names a modality.

**Which words fall where.** The owner's placements are the hedged absences above. The rest is Claude's, from the imaging-problem-list sample, and open:

| Flag | Report wording (Claude's placement unless marked) |
|---|---|
| none | No hedge ("Cholelithiasis is present", "No ascites"); "representing" ("4.0 cm …, representing mild aneurysmal dilation"); "appears" and "demonstrates", which describe rather than hedge |
| near-certain | "consistent with" and "highly suspicious for" (the owner's, S141); "compatible with"; "no definite", "no evidence of", "no [modality]-evident" (the owner's) |
| possible | "suggestive of", "suggesting", "raising the possibility of", "possible", "likely" (the doubtful one), "suspicious for" |

The sample supports "consistent with" as near-certain: when the findings say it, the impression usually drops the hedge, so "focal airspace opacity … consistent with pneumonia" becomes "Right lower lobe pneumonia". "Acute-appearing" and "chronic in appearance" describe a fracture's age, not certainty.

**Imprecision is not uncertainty** (Claude's). "Approximately 6 mm", "in the region of the supraspinatus tendon insertion", and "stable to minimally increased" are values stated flatly but vaguely. They are recorded as values, at the precision the report gives, with no certainty marking.

**An extraction tool's confidence** is not a certainty of the radiologist's. It goes in the provenance record (S101).

## 5. Measurements

Measurement is three patterns (S103), all recorded as Observations:

1. **A measured finding:** a lesion, a stone, a cyst, a nodule. The size is an attribute of the finding's Observation.
2. **A measured normal structure,** with a call that it is normal or with none: "The common bile duct measures 5 mm, within normal limits"; "The main pulmonary artery measures 2.8 cm". The Observation's target is the structure.
3. **A measured structure called abnormal:** the measurement belongs to the structure and supports a separate abnormal call. "The ascending aorta measures 4.2 cm …, representing mild fusiform aneurysmal dilation" is the aorta, measured, and the aneurysm, present. A lymph node measured and not called abnormal is one Observation; a node called abnormal is two, the measured node supporting the lymphadenopathy (S92). The measured node's Observation has the lymph node itself as its subject (S106).

**The measurement a value is recorded at.** Measurements form families, each with a top node that states no method and more specific nodes below it that fix one. A size whose method the report does not state is recorded at the family's top, even when the finding has a preferred way of being measured; "5 mm pulmonary nodule" is a single dimension, method not stated (S60, S61). There is nothing special about the size of a component or of a structure: a solid component and a kidney carry the general size families (S90).

## 6. Relations between the Observations of one report

Relations in the result graph connect two Observations of the same report. They are not the definition graph's relationships, and a report relation does not point to the definition it parallels (S21, S22). The names are provisional (S24, S25, S82).

| Relation | What it records | Example | Decided |
|---|---|---|---|
| `SUPPORTS` | The radiologist putting these findings together as this diagnosis | Striated nephrogram, hydronephrosis, and perinephric stranding, "consistent with pyelonephritis" | S21, S25 |
| `ASSOCIATED_WITH` | A related Observation, including an absent one | "No associated abscess" with the pyelonephritis | S24 |
| `EXCEPT` | The exception to a denial: from an absent Observation to a present one at or below its location | The stone, excepted from "Right kidney is otherwise unremarkable"; the mass, excepted from "No separate nodules in the right upper lobe" | S82, S140 |
| `HAS_COMPONENT` | A whole and its part | The part-solid nodule and its solid component | S58 |
| (name open) | A finding stated in the Findings and stated again in the Impression: two Observations, distinct assertions, each with its own certainty, about the same thing | The mass in the Findings and "4.1 cm part-solid, spiculated right upper lobe mass" in the Impression | S133 |

**Connections** (S105, S131). Contact, invasion, compression, and mass effect are what a specific lesion does in a specific patient, so they are result-graph relations from an Observation to the anatomic location (or Observation) it touches, each with its presence and, when the report qualifies it, a flag. The definitions hold none of them. Their kinds and nesting (invades under contacts; compresses under contacts and mass effect; S113, S114) are still to be fleshed out.

**An assessment that rests on findings,** such as a staging, is stated in the result graph as the output of the rule, with links to the Observations each category rests on; the rule itself is never in the definitions (S86, S97).

## 7. Examples

From the imaging-problem-list sample. The layout is Claude's; names stand for definitions.

**A finding that is seen** (CT abdomen and pelvis, 3 November 2022):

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

Observation
  what         diverticulitis
  where        sigmoid colon
  quote        "without evidence of diverticulitis"
  provenance   as above
  attributes
    presence   absent   near-certain
```

**A lesion and its uncertain nature** (the same exam):

> A small 6 mm hypodense lesion is present in segment 6 (image 22, series 2), too small to characterize, likely representing a simple cyst.

```
Observation
  what         hepatic lesion
  where        segment 6 of the liver
  quote        "A small 6 mm hypodense lesion is present in segment 6 (image 22, series 2)"
  provenance   as above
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

**A hedged location** (left shoulder radiograph, 22 May 2021):

> Calcific tendonitis of the left shoulder, likely involving the supraspinatus tendon.

```
Observation
  what         calcific tendonitis
  where        left supraspinatus tendon                possible
               left shoulder (what the report is sure of; Claude's proposal, open)
  quote        "Calcific tendonitis of the left shoulder, likely involving the supraspinatus tendon"
  provenance   as above
  attributes
    presence   present   near-certain   (the findings say "consistent with calcific tendonitis")
```

**A hedged absence** (chest radiograph, 15 March 2022):

> No definite pulmonary nodule identified on radiograph.

```
Observation
  what         pulmonary nodule
  where        lung
  quote        "No definite pulmonary nodule identified on radiograph"
  provenance   as above
  attributes
    presence   absent   near-certain
```

## 8. How the current report fixtures differ

The three report fixtures (`examples/*.report.jsonl`) and the result-graph blocks of the [lung staging demonstration](14-lung-staging-demonstration.md) predate S101 and S104; the fixtures follow S136, the demonstration's blocks do not yet:

- They keep values (`values`, keyed by DataElement) and measurements (`measurements`, keyed by Measurement, with number and unit) in two tables, not one.
- The demonstration's blocks carry the hedge as a phrase on the whole Observation (`confidence "suspicious for"`), not a flag on each attribute. The fixtures carry flags (`"certainty": {"DE-000001": "near-certain"}` on "consistent with pyelonephritis"), and the renderer refuses the old phrase.
- They have no provenance record.
- They keep the quote with its character span (`quote`, `span`), which stays.

Bringing them in line, with `tools/render_report.py` and its tests, is step 3 of [the plan of 23 October](../plans/2026-10-23-report-patterns-from-the-basic-observation.md).

## 9. What is open

- **Certainty on properties other than presence:** what a near-certain or possible flag means on a location, a severity, or a size.
- **Which words take which flag,** beyond the owner's hedged absences; "likely" above all, which a differential can set against "possible" for the same finding.
- **Whether a plain absence and a hedged one differ.** "No ureteral calculi" is unmarked and "no sonographically evident ureteral calculi" near-certain under the table above, though both mean nothing was seen on that exam. Asked of the owner on 24 October.
- **Keeping the location the report is sure of** beside a hedged one (Claude's proposal).
- **"Indeterminate" with nothing named:** "Indeterminate 1.6 cm liver lesion"; the lesion is present, unmarked, and no reading is named to carry a certainty.
- **A hedged cause:** "likely sequela of prior pneumonia" as a cause attribute whose value refers to the other Observation, or as a relation with its own certainty.
- **In a differential:** whether "aspiration/pneumonia" is two candidates or a tied pair, and where "in the appropriate clinical context" goes.
- **How a finding and its interpretation are joined,** the lesion and the simple cyst, or a finding and its differential: by `SUPPORTS` or otherwise.
- **The provenance record's fields,** beyond what S101 names.
- **References into the images** ("image 22, series 2"), which no part holds.
- **"Small" beside a size:** a descriptor of its own or not.
- **The mapping of certainty and provenance** to IHE's Imaging Diagnostic Report profile.
