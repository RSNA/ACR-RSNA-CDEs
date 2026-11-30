---
type: Analysis
title: What the Vocabulary Must Express
description: What the finding vocabulary has to be able to express — what a FindingClass is, anatomic scope guidance, the breadth of what is reported on, measurement versus interpretation, and what entity_type is recording.
tags: [next-gen-schema, cde, ontology, analysis]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5", "codex/gpt-5", "codex/gpt-6", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: structural-decisions
    resource: /docs/plans/2026-09-14-structural-decision-agenda.md
    title: Owner working positions through S51, including tissue/structure scope families and corrected question status
  - id: companion
    resource: /docs/next-gen-schema/00-current-understanding.md
    title: Current understanding (companion document)
    author: "human:talkasab"
    last_modified: 2026-07-28
  - id: siim-minutes
    resource: /notes/siim-meeting-extract.md
    title: SIIM committee meeting minutes (extract)
    author: team:rsna-acr-cde-committee
    last_modified: 2026-06-12
  - id: deck
    resource: /notes/proposed-schema-changes-deck-extract.md
    title: Proposed schema changes deck (extract)
    author: team:rsna-acr-cde-committee
    last_modified: 2026-06-12
  - id: committee-notes
    resource: /notes/committee-notes-extract.md
    title: Committee meeting notes (extract)
    author: team:rsna-acr-cde-committee
  - id: recommendations-2
    resource: /notes/schema-recommendations-part2.md
    title: "CDE schema recommendations, Part II (extract)"
    author: "human:talkasab"
  - id: anatomiclocations
    resource: "https://raw.githubusercontent.com/talkasab/anatomiclocations.org/main/data/body_parts.json"
    title: AnatomicLocations.org body_parts.json, release 1.0.0-rc.1 — analyzed directly 2026-07-28
    author: "human:talkasab"
  - id: published-corpus
    resource: "https://radelement.org"
    title: The ~1000 published CDE sets (leakage-analysis corpus)
    author: team:rsna-acr-cde-committee
---
# What the Vocabulary Must Express

**Integration status (S49):** the modeling directions below are the owner's working positions within the reviewer's foundation, not a jointly settled model. The decisions, with the owner's words, are in the [decision record](10-decision-record-2026-09-02.md).

**Status:** Working document — reasoning in progress
**Date:** first written 2026-08-19; brought to the current position 2026-11-30
**Companion to:** [00-current-understanding.md](./00-current-understanding.md)

**Purpose:** Work out what the vocabulary has to be able to express, upstream of any technology decision. Nothing here depends on choosing a database, a schema language, or an ontology framework.

---

## 1. What a FindingClass is

**A FindingClass is a term, not a thing.** It names a kind of finding so that an Observation can point at it ([00 §1.3](./00-current-understanding.md)). What is *asserted* — that the finding is present, absent, 8 mm, unchanged — happens in the Observation, through DataElement values.

That settles something that otherwise looks paradoxical. `presence: absent` is a near-universal element in the corpus, and "no pulmonary nodule" is a clinically important statement that both the SIIM material and the OIFM guidance insist on supporting. If a FindingClass named a set of *actual nodules*, an Observation carrying `presence: absent` would be pointing at a nodule that does not exist. As a term it is unremarkable: the Observation uses "pulmonary nodule" to say that no such thing is there.

Three consequences for the vocabulary:

- **Finding and diagnosis are separate nodes.** [02 Q4](./02-review-questions.md) records that "sometimes a fracture is used as a finding, and sometimes as a diagnosis." Where one family term names both something seen and something concluded, the definitions carry a finding node and a paired diagnosis node joined by `MAY_MANIFEST_AS`, and a diagnosis is never a subtype of a finding (S57). An Observation points at whichever the radiologist meant.
- **The vocabulary never makes claims about patients.** A FindingClass says what *could* be said; it is never true or false of anyone. Claims live in Observations, in the result graph, never in the vocabulary ([00 §1.3](./00-current-understanding.md), [15](15-the-observation.md)).
- **Inference runs over the term hierarchy.** "Upper abdomen unremarkable" denying every more specific finding beneath the grouping ([02 Q3](./02-review-questions.md); S100, S123, S124) is a claim about what `is-a` between *terms* licenses — vocabulary business, and [00, Issue A](./00-current-understanding.md).

---

## 2. Anatomic scope guidance

**Scope families** (S50, S110, S127). Scope may name a structure type (solid organs, vessels with artery and vein subtypes, muscles, tendons, ligaments, bone); a finding scoped to a structure type admits any instance of it and any part of one, so a bone lesion may be in the cortex or the marrow (S127). Tissue-type scope (lung parenchyma, hepatic parenchyma, subcutaneous fat) is deferred (S110). A finding may have more than one scope, all of which hold (S99). Their connections to the anatomy hierarchy are in [11 §5](11-anatomy-axis.md#5-anatomy-scope-specifiers-two-families-s50). An Observation uses a sided location (S51).

The vocabulary owes each FindingClass a statement of which anatomic locations are congruent with it ([00 §1.4](./00-current-understanding.md)). The [initial proposal](../../notes/schema-recommendations-part2.md) says what that statement ranges over: "as broad as a body region (e.g., the abdomen), a **structure type** (e.g., arteries), or as specific as a named body structure (e.g., anterior cruciate ligament)."

It is **guidance, not a location**. A `clavicle fracture` class records `clavicle`; an actual fracture is at `left clavicle`. The class-level value is deliberately more general than any instance value and is doing a different job — suggesting and constraining the value space rather than stating where anything is. Laterality in particular is carried by the location node, not by the guidance and not by a DataElement ([00 §2.6](./00-current-understanding.md)).

The three kinds behave differently, and only two are about *where* anything is:

| Guidance | Example | How congruence is checked |
|---|---|---|
| named structure | anterior cruciate ligament | identity, or descendant of |
| region | abdomen | containment |
| **structure type** | arteries; tendons; lymph nodes | **is-a — not spatial at all** |

So calling the field `Location`, as deck slide 19 does, is wrong beyond nomenclature: it invites the containment reading, which fails for the third row. Tendons are scattered across the body and share no common container. **Anatomic scope**, not location — and the guidance should record *which kind* it is rather than leaving a consumer to infer it from the node.

### 2.1 Not every place is a structure

An anatomic **structure** and an anatomic **location** are different things: the thyroid gland is a structure; "in the thyroid gland" is that structure being used to say where something is. The places a finding can be are wider than the structures RadLex names:

| Kind of place | Example |
|---|---|
| structure | right upper lobe |
| potential space | pleural space (pleural effusion) |
| cavity | peritoneal cavity (pneumoperitoneum) |
| region or zone | lung periphery; upper zone |
| interface or junction | gastroesophageal junction |
| position relative to a landmark | 3 cm from the hilum; anterior to the trachea |

A vocabulary in which location means "a pointer to an anatomic structure" cannot express the rest — and authors will do what they did last time: invent a value-set element and fill it with ungrounded strings (the failure documented in [deck slide 14](../../notes/proposed-schema-changes-deck-extract.md)). The last row is what the remaining location-flavoured DataElements are for: shading on top of a location code, not a restatement of it. Which of these places the anatomy substrate can currently name is tracked in [04-anatomy-gaps.md](./04-anatomy-gaps.md).

### 2.2 Guidance must be machine-resolvable

Scope guidance does two jobs: it **suggests** — offering an author or a tool the locations that make sense for this kind of finding — and at the strong end it **constrains**, making some pairings detectable as errors. Enforcement is a grammar concern ([00 §1.1](./00-current-understanding.md)); what the vocabulary owes is guidance a downstream check *can* act on — a resolvable value, a declared kind, and a declared strength.

**Scope combinations (owner S48):** a plain list of scope targets matches any one by default (OR). Explicit must-match-multiple-conditions combinations are also supported (AND), such as a structure-type condition together with a location condition. Named anatomy concepts remain valid targets. Exact syntax and traversal rules are separate questions; this defines required meaning, not an implemented expression language.

**How scope is checked** (S53): the check walks the anatomic locations overlay's relations, unsided, part of, and contained by, with native RadLex is-a as a fallback, from the observed location up to a scope target (`tools/anatomy_overlay.py`); a refinement rule on the class can satisfy scope instead.

Two of the three kinds resolve today by plain traversal. Run against AnatomicLocations.org on 2026-07-28:

```
lung  →  thorax  →  whole body
toe   →  ankle   →  lower extremity  →  whole body
```

The paths diverge immediately, so `lung` guidance rejects a toe location with a tree walk. The resource carries two distinct hierarchies — physical containment and functional part-of — so any such walk must declare which it means ([00 §2.6](./00-current-understanding.md)). The third kind, structure type, resolves by RadLex's is-a over structures (S127).

### 2.3 Guidance strength varies

This cannot be a single "allowed location" field:

| Finding | Guidance | Strength |
|---|---|---|
| pulmonary nodule | lung | definitional — violation is an error |
| rib fracture | ribs | definitional |
| metastasis | almost anywhere | very weak |
| foreign body | anywhere | none |
| free air | air where air should not be | **not anatomic at all** |

So guidance records its strength — required / expected / unconstrained — since that is the difference between rejecting and warning.

### 2.4 Class-level scope versus value-level location

For "pulmonary nodule," the scope and the class's *identity* are the same fact stated twice: it is called pulmonary because it is in the lung. The owner's position settles which way the classes go: only a few generalities are clinically meaningful (lesion, mass, process, anatomic variant, post-operative finding, and a small number like them), and those are patterns applied at a location, not classes. "Hepatic lesion" and "pulmonary nodule" are classes; "lesion" and "nodule" alone are not (S5, S6). The patterns are an authoring guide and possibly a lint check, never written into the graph (S7).

**This is the highest-frequency modelling decision in the corpus.** The smoke test's thyroid-nodule case exists to exercise it.

---

## 3. FindingClasses must cover more than abnormalities

The obvious reading — that a FindingClass names a kind of abnormality — is too narrow.

Radiologists routinely characterize **perfectly normal structures**, giving measurements with no claim that anything is wrong. Common bile duct calibre, ovarian volume, bladder volume, endometrial thickness. A large fraction of ultrasound reporting is exactly this.

So the vocabulary must supply terms for at least:

| Kind of thing reported on | Example |
|---|---|
| an abnormality | pulmonary nodule |
| a **normal structure** | common bile duct caliber — a measurement scoped to the structure, not a FindingClass (§3.1) |
| a physiologic quantity | peak systolic velocity at the renal artery ostium |
| a device | pacemaker lead position |
| the image itself | motion artifact |
| a **normal variant** (?) | cervical rib, azygos fissure |

The last row is unsettled.

### 3.1 Normal structures: descriptors scoped to the anatomy

Describing normal anatomy does not require a FindingClass (S43). In the reviewer's form, a descriptor of a normal structure is a Measurement or DataElement `SCOPED_TO` the anatomy node, and no edge is written on the anatomy node itself (S62). In the definitions the structure takes descriptors as a finding class does, and in a report the Observation's subject is the structure itself (S106). The worked form is [03 §9](./03-draft-structures.md).

What this buys:

- A structure and its descriptor keep separate identities: a kidney's length is a Measurement scoped to the kidney, with no FindingClass for renal length. Its Observation names the particular sided location.
- **A descriptor applies through the anatomy hierarchy without being copied.** Scope `length` to the unsided `kidney`; an Observation of a left or right kidney satisfies that scope because the sided structure is a kidney (S20, S53). A descriptor scoped to the structure type `artery` applies to any artery.
- The abnormality stays a definition of its own: `bile duct dilation` is a diagnosis, `INTERPRETED_FROM` the caliber measurement — the measurement/interpretation split of §4 made concrete.

It needs no grammar change: IDR encodes observations on anatomic entities with no morphology and a property code — its own examples include "pancreatic duct diameter is 2 mm" ([`notes/ihe-idr-extract.md` §2](../../notes/ihe-idr-extract.md)).

**Normal variants are not affected**: a cervical rib or azygos fissure remains a FindingClass with `entity_type: normal_variant` (§5). The location treatment is for the *descriptors of normal anatomy*, not for variant anatomy.

---

## 4. Measurement, method, and interpretation are separate things

"Peak systolic velocity at the renal artery ostium is 350 cm/s" and "this represents hemodynamically significant stenosis" are **two assertions**, with different truth conditions, different provenance, and different failure modes. One is measured, on an occasion, with a technique. The other is inferred, by a person, against a threshold, from a guideline.

### 4.1 Thresholds move; measurands and methods do not

**Thresholds move; measurands and methods do not.**

Store "severe stenosis" and the criteria are later revised: the stored data is now wrong and unrecoverable. Store the velocity plus a separate interpretive assertion citing which criteria it applied: the interpretation can be re-derived and the change audited.

For a corpus intended to support longitudinal analytics across decades, this is not a nicety. It is demonstrated in miniature by Keats & Sistrom's *Atlas of Radiologic Measurement* (2001) — twenty-five years on it remains the reference for *what and how* to measure, while some of its *thresholds* have moved.

### 4.2 Corollaries

- **Certainty belongs to the report's assertions, not to the definitions** (S4, S104). It is a near-certain or possible flag on whichever part of an Observation the report qualifies (S136). Most often that is an interpretation: one does not *possibly* measure 350 cm/s; one possibly concludes stenosis.
- **Measurements must stand alone.** §3 establishes that measurements frequently carry no interpretation at all. So the measurement assertion has to be independently well-formed — so an interpretation is a *separate linked assertion* rather than a field on the measurement (S135).
- **This principle is already written down, in a narrower form.** The OIFM guidance separates a pulmonary nodule model from a Lung-RADS model "because different radiologists might describe the same nodule but assign different risk categories." Finding-vs-assessment is one instance of observation-vs-interpretation.

### 4.3 Measurement method is optional and unspecified by default

A measurement reference entry separates three things:

1. **the measurand** — what is measured, on what structure
2. **the method, when specified** — plane, landmarks, phase, angle correction, caliper placement
3. **the threshold** — what the value means

**Owner decision S39 (14 September):** Measurement is a distinct definition type from DataElement. Method is optional; by default it is not specified. A valid measurement does not require a named technique, and an absent method must not be filled with an assumed default.

Where a method is specified, it is preserved separately from the measured quantity and its interpretation. Measurements form families: each has a top node that states no method, and more specific measurements below it fix one (the mean of two axes by the Fleischner convention, the longest axis); a report value that does not state its method is recorded at the top (S60, S61). Mean diameter is a diameter, under diameter in its family (S119).

---

## 5. `entity_type`: what became of it

`entity_type` resisted definition — its values are not mutually exclusive, and [02 Q1 and Q5](./02-review-questions.md) ask what structural consequences it has and how two of its values differ at all. Most of its values are now node types of their own, and no node type carries obligations (S4):

| OIFM value | Now |
|---|---|
| `finding` | FindingClass: what you SEE |
| `diagnosis` | Diagnosis, a node type of its own: what you CONCLUDE, a nameable pathologic entity; never a subtype of a finding (S57) |
| `measurement` | Measurement, a definition type of its own (S39); method optional (§4.3) |
| `assessment` | AssessmentScheme, with ordinary DataElements as its axes (S40, S41) |
| `grouping` | Grouping, a node type kept narrow: the negative-only nodes such as `renal abnormality`, which parent findings and diagnoses alike and exist so that they can be stated absent (S8, S29) |
| `recommendation` | out of scope for now; the owner's hypothesis is that a recommendation is a result-graph object (S87) |
| `normal_variant`, `device`, `technique_issue` | kinds of FindingClass; whether anything marks them is open |

The finding/diagnosis definitions are OIFM's: a finding is what you see; a diagnosis is what you can name from the imaging appearance.

## 6. What this settles in [00](./00-current-understanding.md)

- **Issue H** — location is a grammar-level pointer; what the vocabulary owes is anatomic scope guidance over three kinds of value, with a declared kind and strength (§2).
- **New requirement** — the anatomy must be able to name structure *types*; RadLex does, through its is-a (S127), and the CDE project defines no anatomy of its own (S121).
- **Owner decision S39** — Measurement is distinct from DataElement; method is optional and unspecified by default (§4.3). DataElement value sets may be ordered or unordered, with that distinction made explicit.
- **`entity_type`** — its values became node types, or are out of scope (§5).
- **Modelling guidance** — classes are location-specific; generalities such as lesion and mass are patterns at a location, not classes (§2.4).
