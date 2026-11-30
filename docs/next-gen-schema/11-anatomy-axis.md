---
type: Analysis
title: The Anatomy Axis, Current State
description: The anatomy the vocabulary points at as of 30 November 2026 - RadLex 4.4 with the anatomic locations overlay, no anatomy defined by the CDE project, structure-type scope through RadLex's is-a, and what is open.
tags: [next-gen-schema, anatomy, radlex, anatomic-locations, summary]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5.1", "codex/gpt-6", "claude-code/claude-opus-5.5"], at: 2026-11-30 }
sources:
  - id: scope-discussion
    resource: /docs/plans/2026-09-14-structural-decision-agenda.md
    title: The owner's scope-specifier families, 15 September 2026, S50 and S51
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; S12, S20, S37, S53, S99, S108 to S111, S120 to S122, and S127 are the anatomy decisions
    author: "human:talkasab"
  - id: gaps
    resource: /docs/next-gen-schema/04-anatomy-gaps.md
    title: The anatomy gaps against RadLex 4.4 and the change requests they become
  - id: exchange-0908
    resource: /notes/review-exchange-2026-09-08-extract.md
    title: The 8 September exchange, §4 on RadLex anatomy
  - id: exchange-0913
    resource: /notes/review-exchange-2026-09-13-extract.md
    title: The 13 September exchange on the overlay
  - id: data
    resource: "https://raw.githubusercontent.com/openimagingdata/findingmodel/854d1f55d3ed039c455fe8eaa9a2a2983dcefc32/notebooks/data/anatomic_locations_noembed.json"
    title: The anatomic locations data, pinned to the commit of 2026-03-02
    author: "human:talkasab"
---

# The Anatomy Axis, Current State

**Status:** Draft summary, 30 November 2026. The owner's positions are marked with their decision-record numbers. None of them is agreed with the reviewer until she says so (S49).

## 1. The anatomy is RadLex

**A location's id is its RadLex id** (S12). The CDE project defines no anatomic structures or relations of its own, not even as a local stand-in while a request is pending: what it needs and RadLex lacks goes to RadLex as a change request as soon as it is found (S111, S120, S121). The requests are written as ROBOT templates for pull requests to the RadLex repository, which the owner opens ([the RadLex change-request plan](../plans/2026-11-30-radlex-change-requests.md)); their status is in [04](./04-anatomy-gaps.md). A RadLex synonym is not evidence that two terms name one structure; a code offered for a structure is checked by its definition and its place in RadLex's hierarchy (S109, S120).

**RadLex 4.4** (on `main` at 852cee4) took in the anatomic locations classes, RID51000 to RID51966, with their relations as `rdfs:subClassOf` restrictions on `RID:Part_Of` and `RID:Contained_In`; `Segment_Of`, `Regional_Part_Of`, and `Constitutional_Part_Of` are sub-properties of `Part_Of`.

**The anatomic locations overlay.** The data behind the owner's published `anatomic-locations` Python package (2,926 locations keyed by RadLex id, with containment, part-of, left, right, and unsided variants, a body region, SNOMED and other codes, synonyms, and some definitions) is the reviewer's configured anatomy source, an overlay on RadLex, pinned to its commit and pointed to rather than copied (S37, S53). Its compound ids for the sided variants RadLex lacks (`RID1363_RID5825` for the right pleural space) are used as they are until RadLex has real ids, and then back-patched (S53).

## 2. How scope is checked

- **Anatomic scope** (agreed term, S31) is where a kind of finding belongs: a place or a kind of structure. A finding may have more than one scope, all of which hold (S99); a plain list of targets matches any one, and an explicit combination can require several (S48).
- **Sided locations are kinds of the unsided one**, and a class scoped to the unsided organ is satisfied by an Observation on a sided one (S20).
- **The check walks up** from the Observation's location to a scope target, through the overlay's unsided, part-of, and contained-by relations and native RadLex as a fallback (S53). Which hierarchy a given check walks, containment, part-of, or both, must be stated each time; for the lobe-of-lung case they agree.

## 3. Partly imaged regions

A region only partly imaged, such as the abdomen seen on chest CT, needs an explicit anatomy zone; the zones are a finite list, still to be drawn up, and each one is a RadLex request (S108, S121, S122).

## 4. Agreed with the reviewer

- **25 August:** anatomic scope resolves by walking the hierarchy; scope may be stated on data elements too.
- **8 September:** no local "safety layer" project around RadLex; build on the anatomic-locations effort; historical provenance not needed. Her gap-filling concern is legitimate for genuine gaps.
- **13 September:** the anatomic locations file is the overlay; keep a list of specific node requests and feed them upstream regardless; a working session on planned changes is owed.

The owner's answers to her November questions on the chest lymph node stations and the mediastinal spaces (S120) and on CDE-side relations (S111, S121) are recorded in the [reviewer response plan](../plans/2026-11-16-reviewer-response-lung-staging.md).

## 5. Anatomy scope specifiers: two families (S50)

The owner named two families of scope beyond a named place (S50): **structure types** (solid organs; vessels, with arteries and veins as subtypes; muscles; tendons; ligaments; bone) and **tissue types** (lung parenchyma, hepatic parenchyma, subcutaneous fat).

- **A structure-type scope** admits any instance of the type and any part of one: a bone lesion scoped to bone may be in a rib, the cortex, or the marrow (S127). It is checked against RadLex's own is-a, which reaches the structure types: artery, vein, tendon, muscle organ, bone organ, joint, nerve, lymph node, ligament organ, cartilage organ, and anatomical space. In RadLex 4.3 that walk put 352 locations under muscle organ, 221 under artery, 137 under vein, 115 under tendon, 101 under bone organ, 28 each under joint and nerve, and 26 under lymph node. RadLex's own release note warns that some of its is-a categorizations were converted from part-of and may be wrong, and its FMA-style chain (lung is a "lobular organ") is not the clinical layer. Where a part fails the walk, such as the vertebral body or the bone marrow, the fix is a RadLex request ([04](./04-anatomy-gaps.md)).
- **A tissue-type scope**, such as lung parenchyma, is deferred; pulmonary nodule and mass are scoped to the lung (S110).

## 6. Open items

- The RadLex change requests, written and opened as pull requests ([plan](../plans/2026-11-30-radlex-change-requests.md)), and the kidney-pole bridges the pyelonephritis report still uses ([04](./04-anatomy-gaps.md)).
- The anatomy zones for partly imaged regions (S108, S122).
- Tissue-type scope, when the owner takes it up again (S110).
- The working session with the reviewer on planned changes to RadLex anatomic locations.
- The names of the anatomy relations in our graph (`SUBTYPE_OF` or `IS_A`; `PART_OF`), now that RadLex 4.4 names its own (to-do item 5).
