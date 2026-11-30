---
type: Gap Log
title: Anatomy Gaps and RadLex Change Requests
description: The anatomy the CDE work needs and RadLex lacks, each with its status against RadLex 4.4 and the change request it becomes, plus the gaps of the anatomic locations overlay; recorded so the main documents do not go stale as they close.
tags: [next-gen-schema, anatomy, radlex, gaps, node-requests]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5.1", "codex/gpt-6", "claude-code/claude-opus-5.5"], at: 2026-11-30 }
sources:
  - id: data
    resource: "https://raw.githubusercontent.com/openimagingdata/findingmodel/854d1f55d3ed039c455fe8eaa9a2a2983dcefc32/notebooks/data/anatomic_locations_noembed.json"
    title: The anatomic locations data behind the published anatomic-locations package, pinned to the commit of 2026-03-02; checked 2026-09-13 and 2026-09-14
    author: "human:talkasab"
  - id: radlex
    resource: "https://github.com/RSNA/RadLex"
    title: RadLex 4.4, on main at 852cee4; checked 2026-11-30
  - id: requests
    resource: /docs/plans/2026-11-30-radlex-change-requests.md
    title: The plan that turns these entries into RadLex pull requests
  - id: axis
    resource: /docs/next-gen-schema/11-anatomy-axis.md
    title: The current-state summary of the anatomy axis
---

# Anatomy Gaps and RadLex Change Requests

Anatomy is RadLex. The CDE project defines no anatomic structures or relations of its own: what the vocabulary needs and RadLex lacks is filed as a RadLex change request, never a local node or a CDE-side connection (decision record S111, S120, S121). The requests are written as ROBOT templates for pull requests to the RadLex repository, which the owner opens, under [the RadLex change-request plan](../plans/2026-11-30-radlex-change-requests.md). The status below is against RadLex 4.4 (on `main` at 852cee4), which took in the anatomic locations classes (RID51000 to RID51966), checked 2026-11-30 unless noted. A RadLex synonym is never taken as evidence that two terms name one structure (S109).

## Against RadLex 4.4

| Need | RadLex 4.4 | Request |
|---|---|---|
| Lung parenchyma, part of the lung | `RID35739` lung parenchyma exists, is-a parenchyma, part of nothing | Add `Part_Of` `RID1301` lung. Tissue-type scope itself is deferred (S110) |
| Pulmonary hilum, part of the lung | `RID34566` exists, is-a hilum, part of nothing | Add `Part_Of` the lung; the right whole to confirm |
| The aorta as an artery | `RID480` aorta is-a systemic arterial trunk, not under `RID478` artery | To work out: whether an arterial trunk falls under artery (S111) |
| Vertebral body, part of the vertebra (S127) | `RID7743` is-a zone of vertebra, `Part_Of` `RID7741` spine | Change to part of the vertebra |
| Bone marrow, part of bone (S127) | `RID38594` is-a zone of bone organ, part of nothing | Add `Part_Of` `RID13197` bone organ |
| The kidney poles, part of the sided kidneys | `RID33424` and `RID33425` (superior, right and left) are upper pole of kidney; `RID33426` and `RID33427` (inferior) are lower pole of kidney; none is part of a sided kidney | Add `Part_Of` `RID29662` right kidney and `RID29663` left kidney. The pyelonephritis report's scope walk uses these four links as interim bridges (`RID33424` → `RID29662`, `RID33425` → `RID29663`, `RID33426` → `RID29662`, `RID33427` → `RID29663`); under S111 a stand-in of this kind becomes a change request |
| A sided renal pelvis | `RID51496` left and `RID51497` right renal pelvis exist, is-a renal pelvis, part of nothing | The classes exist; add `Part_Of` the sided kidneys |
| A sided pleural space | `RID1363` pleural space exists, part of pleura; no sided pleural space (there is `RID51012` left pleura). The overlay has compound ids `RID1363_RID5824` and `RID1363_RID5825` | Candidate: left and right pleural space |
| The chest lymph nodes and mediastinal spaces the [lung staging demonstration](14-lung-staging-demonstration.md) marks new | Several exist: aortopulmonary window `RID1444`, superior mediastinum `RID28742`, pulmonary ligament and its sides `RID33197` to `RID33199`, chest wall `RID2468`, parasternal lymph node `RID1518`, right axillary lymph node `RID51442`, upper paratracheal lymph node and its sides `RID1465`, `RID1467`, `RID1469` | Check one by one; request only what is missing (S120) |
| The anatomy zones of partly imaged regions, such as the abdomen seen on chest CT (S108, S122) | — | A finite list, to be drawn up; each zone a request |
| Pericardial space | `RID1408` pericardial cavity, part of pericardium; `RID50780` space of pericardial cavity | None; the classes exist |
| Subarachnoid space | `RID7119` | None |
| Perirenal space and its sides | `RID434`, `RID32986` right, `RID32987` left | None |
| Upper abdomen | `RID29990`, a regional part of the abdomen proper | None as a class; whether it is the zone for "the visualized upper abdomen" is S108 |
| Bronchus | `RID1249`, part of the tracheobronchial tree | None |
| Lung segments | Present, each part of its lobe (`RID1308` anterior segment of upper lobe of right lung, part of `RID1303`) | None |
| Structure types for scope ("applies to tendons", "any bone") | RadLex's own is-a reaches the structure types: artery `RID478`, vein `RID1008`, tendon `RID6067`, muscle organ `RID13196`, bone organ `RID13197`, joint `RID6122`, nerve `RID13189`, lymph node `RID13296`, ligament organ `RID6071`, cartilage organ `RID28456`, anatomical space `RID13217` | None in general; gaps are found case by case, such as the vertebral body and the bone marrow above (S127) |

## The anatomic locations overlay

The anatomic locations data behind the `anatomic-locations` package (2,926 nodes, pinned to the commit of 2026-03-02) is the reviewer's configured anatomy source, an overlay on RadLex (S37, S53). Where it still matters:

| Gap | Status |
|---|---|
| Compound ids for the sided variants RadLex lacks (1,016 nodes, such as `RID1363_RID5825`) | Used as they are until RadLex has real ids, then back-patched (S53) |
| No is-a or type relation over locations; the package's structure-type field is empty | RadLex's native is-a is used instead (above) |
| Uneven external codes: SNOMED CT on 1,782 of 2,926 nodes; 608 with no codes | Open |
| `lung` is contained by `pleural space` | Anatomically odd; any check that walks containment from a lung location passes through it |
| Lung segments, the kidney poles, and the perirenal spaces are absent | RadLex has them (above), and the scope check falls back to native RadLex |
