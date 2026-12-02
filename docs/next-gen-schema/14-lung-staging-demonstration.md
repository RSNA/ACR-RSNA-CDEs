---
type: Worked Example
title: The Lung Cancer Staging Demonstration
description: Initial imaging staging of a part-solid lung mass under AJCC 9th edition - the scenario and report, pseudo-code of the definition-graph nodes and edges the report needs (primary tumor, lymph nodes and thoracic nodal stations, pertinent negatives, the staging assessment, background findings), the result graph for orientation, and change notes sorted for the reviewer, RadLex, and the result graph.
tags: [next-gen-schema, examples, lung-cancer, staging, AJCC-9, lymph-nodes, pertinent-negatives]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-opus-5.5"], at: 2026-10-16 }
sources:
  - id: record
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: The decision record; S84 to S100 are the owner's decisions for this demonstration, and S105 to S139 those since the reviewer's analysis of it
    author: "human:talkasab"
  - id: references
    resource: /docs/plans/2026-10-14-lung-staging-references.md
    title: Cited background on AJCC 9th edition lung cancer staging and the IASLC lymph node map
  - id: plan
    resource: /docs/plans/2026-10-14-lung-staging-demo.md
    title: The demonstration plan and its working history
---

# The Lung Cancer Staging Demonstration

**Status:** Draft of 16 October 2026, which the reviewer analysed in November; brought in line on 30 November 2026 with the owner's decisions since (S100 to S139). The changes her analysis calls for that are not yet decided are tracked in [the reviewer response plan](../plans/2026-11-16-reviewer-response-lung-staging.md). It enables a later presentation to stakeholders and does not make it. It has three parts: the clinical scenario and report (sections 1 and 2), pseudo-code of the definition-graph nodes and edges the report needs (section 3), and the change notes sorted by who acts on them (section 4). Every clinical detail is illustrative, invented by Claude for the demonstration; the scenario, the report, and every group of definitions were reviewed with the owner between 14 and 16 October 2026, and values and frequencies marked as Claude's remain illustrative. The owner's decisions are in the [decision record](10-decision-record-2026-09-02.md) (S84 to S99), quoted; background facts on staging come from [the staging references](../plans/2026-10-14-lung-staging-references.md); the working history is [the demonstration plan](../plans/2026-10-14-lung-staging-demo.md).

**Reading the pseudo-code.** It states definitions only: nodes, edges, and values. Each block is followed by "How the report uses it", the result graph, shown for orientation only; report phrases, absent and present Observations, exception relations, connections, and inferences live there and in section 4.4, never in the definitions. In the result graph a flat statement carries no certainty marking, and a qualified one is flagged near-certain or possible (S136); the flag on each hedge below is Claude's placement ([15 §4](15-the-observation.md)). The Findings and the Impression are separate assertions, so a finding the Impression restates is a second Observation about the same thing (S133); where the Impression restates a finding, the blocks below show the Findings' Observation.

## 1. The clinical scenario

Accepted by the owner on 2026-10-14 ("pretty good for our purposes"; no biopsy before the CT, at the owner's wish). The mass is part-solid at the owner's direction, so the example shows the component structure: predominantly solid, so T stays T2a, and found on a baseline screening CT so that its size is plausible.

A 67-year-old former smoker (45 pack-years, quit five years ago) in a lung cancer screening program. The baseline low-dose screening CT showed a 4.1 cm part-solid, spiculated nodule in the right upper lobe, predominantly solid. The patient has no symptoms and is referred for a diagnostic contrast-enhanced CT of the chest, with the upper abdomen through the adrenals included as usual.

The CT shows:

- **The primary.** A part-solid, spiculated right upper lobe mass, 4.1 cm in total long axis, with a 3.4 cm solid component. It is surrounded by lung, with no pleural contact and no invasion.
- **The nodes.** Two enlarged right-sided nodes, at 10R (hilar, 1.3 cm short axis) and 4R (lower paratracheal, 1.6 cm short axis). All other stations are normal in size, including 2R, 2L, 4L, 7, the left hilum, and both supraclavicular regions.
- **Pertinent negatives.** No separate nodules, no effusion, no pleural nodules, no liver or adrenal lesions, no suspicious bone lesions.
- **Background.** Emphysema and coronary calcification.

**Assessment.** A right upper lobe mass highly suspicious for primary lung cancer, presumptive clinical stage cT2a cN2a cM0, stage IIIA. T2a because the solid component, which alone sets T for a part-solid tumor, is over 3 cm and up to 4 cm; measured as a whole the mass would be T2b. N2a because 4R is the only N2 station; 10R is N1 and does not change the count.

**Recommendations.** FDG PET/CT and brain MRI to complete staging, and tissue sampling, with EBUS of 4R giving the diagnosis and the nodal stage together.

## 2. The report text

Format after a sample chest CT report of the owner's. Nodes are named by anatomic description, never by IASLC station number: "radiologists never do that" (owner, 2026-10-14). The mapping from description to station belongs to the definitions.

<!-- report:start -->

---

**CT Chest With Contrast**

**Date of Exam:** October 9, 2026

**Technique:**
Helical acquisition from the lung apices through the adrenal glands following intravenous administration of contrast. Images reconstructed at 1.25 mm and 5 mm, with coronal and sagittal reformats.

**Indication:**
67-year-old male former smoker (45 pack-years) with a right upper lobe nodule on baseline lung cancer screening CT. Evaluate and stage.

**Comparison:**
Baseline low-dose screening CT chest, September 18, 2026.

---

### **Findings:**

**Lungs and Airways:**
A part-solid, spiculated mass in the anterior segment of the right upper lobe measures 4.1 cm in total long axis, with a solid component measuring 3.4 cm in long axis (image 58, series 4, lung window), corresponding to the nodule on the screening CT. The mass is surrounded by lung parenchyma, with no pleural contact. No separate nodules in the right upper lobe, in the other ipsilateral lobes, or in the left lung. No endobronchial lesion, atelectasis, or obstructive pneumonitis. Moderate centrilobular emphysema, upper lobe predominant. The central airways are patent.

**Pleura:**
No pleural effusion, pleural nodularity, or pneumothorax.

**Mediastinum and Hila:**
An enlarged right lower paratracheal lymph node measures 1.6 cm in short axis (image 41, series 3). An enlarged right hilar lymph node measures 1.3 cm in short axis (image 49, series 3). No right upper paratracheal, left paratracheal, prevascular, aortopulmonary window, subcarinal, or paraesophageal lymphadenopathy. No left hilar or supraclavicular lymphadenopathy. No mediastinal invasion. The thymus is involuted.

The heart is normal in size. Moderate coronary artery calcifications. No pericardial effusion.

The thoracic aorta is normal in caliber with mild atherosclerotic calcification. The main pulmonary artery measures 2.7 cm. No central pulmonary embolism, within the limits of a non-dedicated study.

The esophagus is normal in caliber without wall thickening.

**Bones:**
No suspicious lytic or sclerotic lesions. Mild degenerative changes of the thoracic spine.

**Chest Wall and Soft Tissues:**
No chest wall mass. No axillary or internal mammary lymphadenopathy.

**Upper Abdomen:**
No focal liver lesion. The adrenal glands are normal. The visualized upper abdomen is otherwise unremarkable.

---

### **Impression:**

1. **4.1 cm part-solid, spiculated right upper lobe mass with a 3.4 cm solid component, highly suspicious for primary lung cancer.**

2. **Enlarged right lower paratracheal and right hilar lymph nodes, suspicious for nodal metastases.** No contralateral hilar, contralateral mediastinal, or supraclavicular lymphadenopathy.

3. No evidence of distant metastatic disease in the chest or upper abdomen on this examination.

4. **Presumptive clinical stage (AJCC 9th edition): cT2a cN2a cM0, stage IIIA.** T2a based on the 3.4 cm solid component; N2a for a single involved ipsilateral mediastinal station (right lower paratracheal).

5. Recommend FDG PET/CT and brain MRI with and without contrast to complete staging, and tissue sampling, with EBUS-guided sampling of the right lower paratracheal node to establish the diagnosis and the nodal stage together. Multidisciplinary thoracic oncology review.

6. Moderate centrilobular emphysema. Coronary artery calcifications.

---

<!-- report:end -->

## 3. The definitions

The report text was settled by the owner on 2026-10-15 ("this is great"). The definitions are worked in seven groups, one at a time. The owner's dispositions of 2026-10-15 are in the decision record (S84 to S87); in brief:

1. **The primary tumor.** Agreed; the owner wants the specifics. One solid component shared by the part-solid nodule and the part-solid mass, noted as a proposed change to the reviewer's graph (S84). Drafted below.
2. **Lung cancer.** Agreed as it stands in her graph.
3. **The lymph nodes.** Propose hilar and supraclavicular lymphadenopathy. The thoracic nodal stations are anatomic locations, with the sided triad for every lateralized station (S85), taken from RadLex; what RadLex lacks is a RadLex change request, never a local node (S120, S121). Which N category a station gives is a calculation whose result the result graph states; it is not in any definition (S85).
4. **The pertinent negatives.** Agreed as important. The contact and invasion negatives that bear on T ("no pleural contact", "no mediastinal invasion") are connections in the result graph (S105, S131), shown with the primary tumor; the swept nodal stations are in the lymph node group. Drafted below.
5. **The staging assessment.** Only the output representation goes in the definitions: the T, N, and M categories and the stage group. The rule does not (S86). Drafted below.
6. **The recommendations.** Out of scope for now, with the owner's hypothesis of a generic recommendation hierarchy recorded (S87).
7. **The background findings.** Included, with their elements and measurements (severity and so on).

### 3.1 The primary tumor

Claude's draft of 2026-10-15, reviewed with the owner. Marks: **existing** is in the reviewer's graph unchanged; **change** is a proposed change to one of her definitions; **new** is a proposed new definition. Clinical content (definitions, value lists) is hers where existing and Claude's where new. Contact with and invasion of adjacent structures are not definitions: they are connections in the result graph, from the lesion to the structure it touches (S105, S131). Calcification is left out of this illustration (owner: "this is already a complicated enough illustration").

```
FindingClass  pulmonary parenchymal lesion                     new (S96; the name is open: hers is "pulmonary lesion", S110)
  anatomic scope  lung (RID1301), region (required)            lung alone; the lung parenchyma scope is
                                                               dropped for now (S110)
  elements        presence, interval change, pulmonary margin
                  pulmonary lesion composition, on CT
  # The common parent of the nodule and the mass, as hepatic lesion is of hepatic mass.
  # Everything here passes down to both under inheritance (S55, S79): the anatomic scope,
  # the margin, and the composition (the categorizing element stays on the parent, S56).

FindingClass  pulmonary nodule                                 existing
  subtype of      pulmonary parenchymal lesion                 change: added
  elements        - pulmonary margin                           change: moved to pulmonary parenchymal lesion
                  - attenuation, on CT                         change: moved to pulmonary parenchymal lesion,
                                                                       as pulmonary lesion composition (S88, S98)
  may progress to pulmonary mass                               ours, already proposed to her (S67)

FindingClass  pulmonary mass                                   existing
  subtype of      pulmonary parenchymal lesion                 change: added
  anatomic scope  lung (required)
  elements        presence, interval change
                  - pulmonary margin                           change: moved to pulmonary parenchymal lesion
                  - distribution                               change: removed (a property of a group of lesions)
  measurements    single spatial dimension, NOS                change: the size family tops replace
                    (recommended: long-axis diameter)                  the single long-axis binding
                  two-dimensional spatial measurement, NOS
                  three-dimensional spatial measurement, NOS   new
                  volume, NOS
                  - lesion count                               change: removed (a property of a group of lesions)
  # Composition comes from the parent. Long-axis, short-axis, and mean diameter are
  # diameters, under a diameter node in the single-dimension family (S119); the size
  # families name no modalities (S118).

FindingClass  part-solid pulmonary mass                        new
  subtype of      pulmonary mass
  defining value  pulmonary lesion composition = part-solid
  has component   solid component of part-solid pulmonary parenchymal lesion, at least one

FindingClass  part-solid pulmonary nodule                      existing
  subtype of      pulmonary nodule
  defining value  pulmonary lesion composition = part-solid
  has component   solid component of part-solid pulmonary parenchymal lesion, at least one
                                                               change: points at the shared component

FindingClass  solid component of part-solid pulmonary parenchymal lesion   change: one class for both wholes (S84)
  component-of scope  part-solid pulmonary nodule,
                      part-solid pulmonary mass                change: second whole added
  fixed value     pulmonary lesion composition = solid
  elements        presence
  measurements    the same four size family tops as the mass   change: replaces "solid component diameter"
                    (recommended: long-axis diameter)

DataElement   pulmonary lesion composition                     change: renamed from "attenuation" (S88, S98)
  definition      the make-up of a pulmonary nodule or mass on CT: solid, ground glass, or both
  values          solid, part-solid, non-solid

DataElement   pulmonary margin                                 existing
  values          smooth, lobulated, irregular, spiculated

AnatomicLocation  anterior segment of upper lobe of right lung (RadLex RID1308)
  part of         upper lobe of right lung (RID1303)           RadLex
```

**How the report uses it** (result graph, for orientation only):

```
Observation A   part-solid pulmonary mass, present
                margin spiculated; long-axis diameter 4.1 cm
                location: anterior segment of upper lobe of right lung
Observation B   solid component of part-solid pulmonary parenchymal lesion, present
                long-axis diameter 3.4 cm; location taken from its whole
A  HAS_COMPONENT  B
Connection      A contacts pleura, absent ("with no pleural contact")
Connection      A invades mediastinum, absent ("No mediastinal invasion")
```

"No pleural contact" is a contact connection from the mass to the pleura, stated absent (S105, S131). Invasion is a kind of contact (S113), so the absent contact with the pleura also denies invasion of it (Claude's reading). "The mass is surrounded by lung parenchyma" is kept as text: the location says where the mass is, not what surrounds it, and no other denial is read from it (Claude's reading).

The changes this group needs are sorted by who acts on them in section 4.

### 3.2 Lung cancer

Agreed as it stands in the reviewer's graph (owner, 2026-10-15). It has manifestation edges to the pulmonary mass, the part-solid pulmonary nodule, and mediastinal lymphadenopathy. "Highly suspicious for primary lung cancer" is not a definition: in the result graph it is the reading of the mass, an assertion of its own (S135), a lung cancer Observation with its own location, its presence present and flagged (S134, S137), supported by the mass.

### 3.3 The lymph nodes

Claude's draft of 2026-10-15, reviewed with the owner (lymph node metastasis as a subtype; axillary and internal mammary lymphadenopathy kept, "Why wouldn't we?"; the paratracheal grouping kept, "definitely need this grouping"; hilar lymph node distinct from bronchopulmonary). Same marks as 3.1.

```
FindingClass  mediastinal lymphadenopathy                      existing
  anatomic scope  mediastinal lymph node (required)
  elements        presence, interval change
                  - nodal architecture, nodal shape            change: moved to the lymph node (S92)
                  - FDG avidity (on PET)                       change: moved to the lymph node (S92)
  measurements    - short-axis diameter                        change: moved to the lymph node (S92)
  # Lymphadenopathy is the radiologist's call that a node is abnormal. The size and
  # appearance belong to the node itself, which exists whether or not it is called abnormal.

AnatomicLocation  lymph node (RID13296), described directly (S106), and by is-a every
                  kind of node, sided forms included; the descriptors are scoped to it,
                  her form (S62), with no edge written on the RadLex node
  measurements    single spatial dimension, NOS
                    (recommended: short-axis diameter)
                  two-dimensional spatial measurement, NOS
                  three-dimensional spatial measurement, NOS
                  volume, NOS
  elements        nodal architecture, nodal shape, FDG avidity (on PET)

FindingClass  hilar lymphadenopathy                            new (S85)
  anatomic scope  hilar lymph node (required)
  elements        presence, interval change

FindingClass  supraclavicular lymphadenopathy                  new (S85)
  anatomic scope  supraclavicular lymph node (required)
  elements        presence, interval change

FindingClass  axillary lymphadenopathy                         new
  anatomic scope  axillary lymph node (required)
  elements        presence, interval change

FindingClass  internal mammary lymphadenopathy                 new
  anatomic scope  internal mammary lymph node (required)
  elements        presence, interval change

Diagnosis     metastatic disease                               existing
  - may manifest as  mediastinal lymphadenopathy               change: moved to lymph node metastasis (see 3.4)

Diagnosis     lymph node metastasis                            new (S91)
  subtype of      metastatic disease
  anatomic scope  lymph node (required)
  may manifest as mediastinal, hilar, supraclavicular, axillary,
                  and internal mammary lymphadenopathy
Diagnosis     lung cancer                                      existing
  may manifest as  hilar lymphadenopathy,
                   supraclavicular lymphadenopathy             new
Diagnosis     reactive lymphadenopathy                         existing
  may manifest as  hilar lymphadenopathy                       new
```

The anatomy, as drafted on 16 October. Every lateralized location has the sided triad (unsided, left, right), and an Observation names the sided one (S85). The IASLC station is a code on the location, so the report never states it and the result graph can still reach it. Sources as marked then: **data** is in the anatomic locations data; **RadLex** is in RadLex only; **new** was not found. The CDE project defines none of these: what RadLex lacks is a RadLex change request, never a local node (S120, S121). RadLex 4.4 has several of the entries marked new; each is being checked one by one ([04](04-anatomy-gaps.md)), and the hierarchy was drafted by Claude from the IASLC 2009 map (S120).

```
AnatomicLocation  lymph node (RID13296)                            existing in her graph
  mediastinal lymph node (RID28891)            is a lymph node     existing in her graph; is-a edge provisional
    paratracheal lymph node, + left, right     is a mediastinal    RadLex (RID7726); sided forms new
      upper paratracheal lymph node, + left, right                 data (RID1465; RID1469, RID1467)   IASLC 2L, 2R
                                               is a paratracheal
      lower paratracheal lymph node, + left, right                 new                                IASLC 4L, 4R
                                               is a paratracheal
    prevascular lymph node                     is a mediastinal    new                                IASLC 3a
    retrotracheal lymph node                   is a mediastinal    new                                IASLC 3p
    aortopulmonary lymph node                  is a mediastinal    data (RID1477)                     IASLC 5
    para-aortic thoracic lymph node            is a mediastinal    data (RID28935)                    IASLC 6
    subcarinal lymph node                      is a mediastinal    data (RID1482)                     IASLC 7
    paraesophageal lymph node, + left, right   is a mediastinal    data (RID1484; RID1488, RID1486)   IASLC 8L, 8R
    pulmonary ligament lymph node, + left, right                   data (RID1490; RID1494, RID1492)   IASLC 9L, 9R
                                               is a mediastinal
  hilar lymph node, + left, right              is a lymph node     new                                IASLC 10L, 10R
  supraclavicular lymph node, + left, right    is a lymph node     data (RID1516 and sided forms)     IASLC 1L, 1R
  axillary lymph node, + left, right           is a lymph node     data (RID1517 and sided forms)     not on the map (M)
  internal mammary lymph node, + left, right   is a lymph node     new                                not on the map (M)
```

Stations 11 to 14 (interlobar to subsegmental) are not used by this report and are left out.

The tree above is the **is-a** hierarchy (kinds of lymph node). The **contained-in** hierarchy is required as well, and is usually the more important one for anatomy (owner, 2026-10-15). Claude's draft, on the owner's rule: a space goes in the natural division it fits, and otherwise directly in the mediastinum (owner, 2026-10-15).

```
thorax                                                   data
  mediastinum                                            data (RID1384)
    prevascular space                                    new   contains prevascular lymph node (3a); runs apex to carina
    paratracheal space, + left, right                    new   contains upper and lower paratracheal lymph nodes (2, 4)
    retrotracheal space                                  new   contains retrotracheal lymph node (3p); runs apex to carina
    aortopulmonary window                                new   contains aortopulmonary lymph node (5); at the dividing plane
    superior mediastinum                                 new
      para-aortic space                                  new   contains para-aortic thoracic lymph node (6)
    inferior mediastinum                                 new
      middle mediastinum                                 new
        subcarinal space                                 new   contains subcarinal lymph node (7)
      posterior mediastinum                              new   contains paraesophageal lymph nodes (8)
  lung, + left, right                                    data
    pulmonary hilum, + left, right                       data (RID34566 and sided forms)
                                                               contains hilar lymph nodes (10)
  pulmonary ligament, + left, right                      new   contains pulmonary ligament lymph nodes (9)
  chest wall (RID2468)                                   data
    parasternal region, + left, right                    new   contains internal mammary lymph nodes
supraclavicular region, + left, right                    new   contains supraclavicular lymph nodes (1)
axilla, + left, right                                    new   contains axillary lymph nodes
```

The classic division is used (superior and inferior, the inferior split into anterior, middle, and posterior). Stations 3a, 3p, and 4 cross the plane of the sternal angle and station 5 sits on it, so their spaces go directly in the mediastinum.

**How the report uses it** (result graph, for orientation only):

```
Observation E1  right lower paratracheal lymph node, the structure itself (S106)   (IASLC 4R)
                short-axis diameter 1.6 cm
Observation E2  mediastinal lymphadenopathy, present
                location: right lower paratracheal lymph node
                E1 supports E2 ("An enlarged right lower paratracheal lymph node measures 1.6 cm")
Observation F1  right hilar lymph node, the structure itself (S106)               (IASLC 10R)
                short-axis diameter 1.3 cm
Observation F2  hilar lymphadenopathy, present
                location: right hilar lymph node; F1 supports F2
Observation G   lymph node metastasis, present, possible; E2 supports G
                location: right lower paratracheal lymph node; likewise one at the right hilar node
                ("suspicious for nodal metastases", in the Impression; S135, S136)
Absent          mediastinal lymphadenopathy at: right upper paratracheal, left paratracheal
                (covers left upper and left lower), prevascular, aortopulmonary,
                subcarinal, paraesophageal (covers both sides)
Absent          hilar lymphadenopathy at left hilar lymph node;
                supraclavicular lymphadenopathy at supraclavicular lymph node (covers both sides);
                axillary and internal mammary lymphadenopathy (covers both sides)
```

Two Observations per node only because the radiologist calls these nodes abnormal; a node measured and not called abnormal is a single Observation of the node itself (S92, S106). The N category (N2a here) is a result-graph statement computed from these Observations; the rule is not in the definitions (S85, S86).

### 3.4 The pertinent negatives

Claude's draft of 2026-10-15, reviewed with the owner on 2026-10-15 and 2026-10-16 (distant metastatic disease, the "may metastasize to" edge, bone metastasis for "no suspicious lesions", the groupings, obstructive pneumonitis as a diagnosis, the obligate reading, the lesion parents, bone lesion density). Same marks as 3.3. The negatives about contact and invasion are connections, in 3.1 and the swept nodal stations in 3.3; the normal statements that are not about staging (heart size, the pulmonary artery, the aorta, the esophagus, the thymus, the central airways, pulmonary embolism) are background, in group 7. Which T or M category a negative rules out is the rule's business, not the definitions' (S86); the definitions supply only the findings, the diagnoses, and the locations the rule reads.

```
# Separate tumor nodules: same lobe, another ipsilateral lobe, or the other lung
FindingClass  pulmonary parenchymal lesion                     new, defined in 3.1 (S96)
AnatomicLocation  the lobes and lungs                          data (see below)

# The airway
FindingClass  endobronchial lesion                             new
  anatomic scope  bronchus (RID1249) (required)                RadLex
  elements        presence, interval change
  measurements    the size family tops
FindingClass  atelectasis                                      existing, used as it stands
Diagnosis     obstructive pneumonitis                          new
  # A diagnosis, not a finding (owner, 2026-10-16: "a diagnosis, for sure").
  may manifest as consolidation
Diagnosis     lung cancer                                      existing
  may manifest as endobronchial lesion                         new
  may cause       obstructive pneumonitis                      new

# The pleura and the pericardium
FindingClass  pleural effusion                                 existing, used as it stands
FindingClass  nodular pleural thickening                       ours, from the pleural effusion example
FindingClass  pneumothorax                                     existing, used as it stands
FindingClass  pericardial effusion                             new
  anatomic scope  pericardial cavity (RadLex RID1408) (required)
  elements        presence, interval change, amount
Diagnosis     malignant pericardial effusion                   new, after malignant pleural effusion
  may manifest as pericardial effusion (obligate)
Diagnosis     malignant pleural effusion                       existing, used as it stands
  may manifest as pleural effusion (obligate)                  existing

# The chest wall, the bones, and the upper abdomen
FindingClass  chest wall mass                                  new
  anatomic scope  chest wall (RID2468) (required)              data
  elements        presence, interval change
  measurements    the size family tops
FindingClass  bone lesion                                      new
  anatomic scope  bone (RadLex RID13197, "bone organ", a structure type) (required)
  # A structure-type scope admits any bone and any part of one, cortex and marrow
  # included (S127).
  elements        presence, interval change, bone lesion density
  measurements    the size family tops
DataElement   bone lesion density                              new (owner, 2026-10-16: the values apply only to bone lesions)
  values          lytic, sclerotic, mixed lytic and sclerotic
FindingClass  hepatic lesion                                   new
  # A lesion of the liver, after the reviewer's renal lesion. A lesion is focal by
  # definition; regional or diffuse changes are abnormalities, not lesions (owner, 2026-10-16).
  anatomic scope  liver (required)
  elements        presence, interval change
  measurements    the size family tops
FindingClass  hepatic mass                                     existing
  subtype of      hepatic lesion                               change: added (owner, 2026-10-16)
FindingClass  renal mass                                       existing
  subtype of      renal lesion                                 change: added, the same case (owner, 2026-10-16)
Grouping      adrenal abnormality                              new, after renal abnormality (S29)
  anatomic scope  adrenal gland (required)
  elements        presence
FindingClass  adrenal nodule                                   existing
  subtype of      adrenal abnormality                          change: added
Grouping      abdominal abnormality                            new, after renal abnormality (S29)
  anatomic scope  abdomen (required)
  elements        presence
  subtypes        adrenal abnormality, hepatic lesion, renal abnormality, and in time
                  every abdominal finding
  # A grouping of groupings, with open-ended membership; kept by the owner
  # (2026-10-16: "let's keep it"). The findings a grouping covers are its subtypes, and a
  # finding may have a grouping as a second parent (S124): upper abdominal abnormality,
  # under abdominal abnormality, includes hepatic abnormality, and renal abnormality takes
  # a second parent there. The regions these groupings refer to are anatomy, to go to
  # RadLex, and wait on that list (S122).

# Metastatic disease, by site (S91)
Diagnosis     metastatic disease                               existing
  - may manifest as pulmonary nodule, hepatic mass,            change: moved to the site subtypes
                    mediastinal lymphadenopathy, adrenal nodule
  # A subtype carries every edge its parent declares (S55). Left on the parent, these edges
  # would give lymph node metastasis "may manifest as hepatic mass".
Diagnosis     distant metastatic disease                       new (S93)
  subtype of      metastatic disease
  # "Distant" is relative to the primary: a hilar node is regional for a lung primary, an
  # adrenal metastasis distant. Which sites count as distant for which primary is the
  # staging rule's (S86), not a definition.

# Where a lung primary spreads (S94): a new kind of edge, from a primary cancer to a site
# metastasis, carrying how often that primary spreads there. Named "may metastasize to"
# (owner, 2026-10-15). The site metastases stay generic, so there is no node per primary
# and site. Frequencies are illustrative.
Diagnosis     lung cancer                                      existing
  may metastasize to  lymph node metastasis, very frequent     new edge type
                      adrenal metastasis, frequent
                      bone metastasis, frequent
                      hepatic metastasis, frequent
                      pleural metastasis, frequent
                      pulmonary metastasis, occasional
  # What the edge cannot say: that one site looks different by primary (bone metastases
  # from lung cancer mostly lytic, from prostate cancer mostly sclerotic). If that is ever
  # needed, a primary-specific node for just that case is Claude's suggestion, not agreed.
Diagnosis     pulmonary metastasis                             new (S91)
  subtype of      metastatic disease
  anatomic scope  lung (required)
  may manifest as pulmonary parenchymal lesion                 new; covers a nodule or a mass
                  pulmonary nodule, frequent                   moved from metastatic disease; kept as the
                                                               more frequent case (owner, 2026-10-16)
Diagnosis     pleural metastasis                               new (S91)
  subtype of      metastatic disease
  anatomic scope  pleura (required)
  may manifest as nodular pleural thickening
  may cause       malignant pleural effusion
Diagnosis     hepatic metastasis                               new (S91)
  subtype of      metastatic disease
  anatomic scope  liver (required)
  may manifest as hepatic lesion, hepatic mass                 hepatic mass moved from metastatic disease
Diagnosis     adrenal metastasis                               new (S91)
  subtype of      metastatic disease
  anatomic scope  adrenal gland (required)
  may manifest as adrenal nodule                               moved from metastatic disease
Diagnosis     bone metastasis                                  new (S91)
  subtype of      metastatic disease
  anatomic scope  bone (required)
  may manifest as bone lesion
Diagnosis     lymph node metastasis                            new (S91, in 3.3)
  may manifest as mediastinal lymphadenopathy                  moved from metastatic disease
```

The anatomy for this group is RadLex's: bronchus (RID1249), pericardial cavity (RID1408), bone organ (RID13197, a structure type, S127), and upper abdomen (RID29990, a regional part of the abdomen proper). Whether the upper abdomen is the zone for "the visualized upper abdomen" waits on the anatomy zones (S108, S122).

The lobes are in RadLex (upper and lower lobes of the right lung, the middle lobe, the left lung), and the segment of the primary is part of its lobe (3.1). That part-of edge is what lets the rule tell "same lobe" from "another ipsilateral lobe".

**How the report uses it** (result graph, for orientation only):

```
Observation H   pulmonary parenchymal lesion, absent, at upper lobe of right lung
                ("No separate nodules in the right upper lobe")
                H  EXCEPT  A, the primary ("separate")
Observation I   pulmonary parenchymal lesion, absent, at middle lobe of lung and at lower lobe
                of right lung ("in the other ipsilateral lobes")
Observation J   pulmonary parenchymal lesion, absent, at left lung ("or in the left lung")
Absent          endobronchial lesion, atelectasis, obstructive pneumonitis; no location, so none anywhere
Absent          pleural effusion and pneumothorax at pleural space; nodular pleural thickening at pleura
                ("pleural nodularity"); unsided, so both sides
Absent          pericardial effusion at pericardial cavity
Absent          chest wall mass at chest wall
Absent          bone metastasis at bone ("No suspicious lytic or sclerotic lesions"; see 4.4)
Absent          hepatic lesion at liver ("No focal liver lesion")
Absent          adrenal abnormality at adrenal gland, both sides ("The adrenal glands are normal")
Absent          abdominal abnormality at upper abdomen ("The visualized upper abdomen is otherwise
                unremarkable")
Observation K   distant metastatic disease, absent, at thorax and at upper abdomen
                ("No evidence of distant metastatic disease in the chest or upper abdomen")
                no exception edge: the suspected nodal metastases (G) are regional, not distant
```

What the result graph reads from these, using definition facts and adding none (the readings are the owner's, section 4.4):

- An absent parent covers its subtypes. H, I, and J cover a second mass as well as a nodule, because both are subtypes of pulmonary parenchymal lesion; the exception edge on H keeps the primary out ("separate").
- An absent finding rules out a diagnosis whose manifestation it is marked obligate: no pleural effusion, so no malignant pleural effusion, and likewise for the pericardium (S95). Obligate names no modality: the absence is already relative to the exam's modality (S104, S130).
- An absent grouping covers everything under it: adrenal abnormality covers adrenal nodule, and abdominal abnormality covers adrenal abnormality, hepatic lesion, and the rest.

"Distant" says what the radiologist means (S93): the nodes called suspicious for metastases are regional, so the Impression's denial is of distant metastatic disease, not of metastatic disease.

### 3.5 The staging assessment

Claude's draft of 2026-10-16, reviewed with the owner (one scheme with four axes; categories as value nodes that can nest; the edge agreed; "presumptive" needing no representation). S97. Only the output representation is defined: the scheme, its categories, and what it assesses. The rule that computes a stage from the findings is not (S86). Built on the reviewer's AssessmentScheme node type (a named scheme with an issuing authority and its own version clock, holding its categories inline with a rank; here each category is instead a value node, and values can nest, S143). Categories and stage groups are from [the staging references](../plans/2026-10-14-lung-staging-references.md).

```
AssessmentScheme  AJCC lung cancer staging, Version 9          new
  issuing authority  American Joint Committee on Cancer (UICC TNM 9th edition, from IASLC proposals)
  scheme version     Version 9, effective 1 January 2025
  scheme scope       observation
  axes, each an element of the scheme                          change: her schemes have one list
                                                               (owner, 2026-10-16)
    T category       TX, T0, Tis, T1 (T1mi, T1a, T1b, T1c), T2 (T2a, T2b), T3, T4
    N category       NX, N0, N1, N2 (N2a, N2b), N3
    M category       M0, M1 (M1a, M1b, M1c (M1c1, M1c2))
    stage group      occult carcinoma, 0, IA (IA1, IA2, IA3), IB, IIA, IIB,
                     IIIA, IIIB, IIIC, IVA, IVB
    # Each category is its own value node, and value nodes can nest by is-a: N2a and N2b
    # are subtypes of N2, M1c1 and M1c2 of M1c, IA1 to IA3 of IA. change: her scheme
    # categories are held inline as a flat ranked list (owner, 2026-10-16)
  classification     clinical (c), pathological (p), post-therapy clinical (yc),
                     post-therapy pathological (yp), recurrence (r)
    # The prefix says what evidence a stage rests on; the same categories serve all of them.
    # Radiology reports almost never write it ("yc" rarely, on restaging); the multiple-tumor
    # marker (m) stays available (S128).

Diagnosis     lung cancer                                      existing
  assessed by     AJCC lung cancer staging, Version 9          new edge, of a kind she has
                                                               (pulmonary nodule assessed by Lung-RADS);
                                                               agreed by the owner, 2026-10-16
```

**How the report uses it** (result graph, for orientation only):

```
Observation L   lung cancer, present, near-certain (S141); A supports L ("highly suspicious for
                primary lung cancer", in the Impression; 3.2)
                location: upper lobe of right lung, as the Impression states it
Assessment M    AJCC lung cancer staging, Version 9, of L
                classification: clinical, stored once, as the report states it ("Presumptive clinical
                stage"; "presumptive" adds nothing, since every Observation is the radiologist's assertion)
                T category T2a; N category N2a; M category M0; stage group IIIA
                rests on: B, the 3.4 cm solid component (T, "based on the 3.4 cm solid component");
                          E2 and G at the right lower paratracheal node (N, "a single involved
                          ipsilateral mediastinal station"); K and the pertinent negatives (M)
```

"Presumptive" needs nothing in either graph: the result graph is a representation of the radiologist's assertions, so every stage in it is already the radiologist's presumption (owner, 2026-10-16). The "rests on" links from the assessment to its Observations are the owner's. The stage group is computed from T, N, and M by the rule, as each category is computed from the Observations (S85, S86).

### 3.6 The recommendations

Out of scope for now (S87). The owner's hypothesis is recorded: a generic recommendation hierarchy in the definitions, with the details (FDG PET/CT, brain MRI, EBUS of the right lower paratracheal node, multidisciplinary review) in the result graph.

### 3.7 The background findings

Claude's draft of 2026-10-16, reviewed with the owner the same day (airway obstruction, not stenosis; emphysema NOS and three subtypes with defining values of an emphysema type element; no aortic calcification class; interval change on every abnormal-size finding). Same marks as 3.3. Three kinds of statement: findings with a severity (emphysema, the calcifications, the degenerative change); "normal size" and "normal caliber", which are the radiologist's normal call and so are absent abnormal-size findings (S92); and measured or described normal anatomy, the structure described directly (S106).

```
# Emphysema
FindingClass  emphysema                                        new; emphysema NOS, used when the type is not given
  anatomic scope  all of (S48): lung parenchyma (RID35739), tissue type (S50)
                              lung (RID1301), region       required; both hold (S99)
  elements        presence, interval change, severity          severity existing (minimal, mild, moderate, severe)
                  zonal predominance                           new
                  emphysema type                               new (name agreed with the owner, 2026-10-16)
FindingClass  centrilobular emphysema                          new
  subtype of      emphysema
  defining value  emphysema type = centrilobular
FindingClass  paraseptal emphysema                             new
  subtype of      emphysema
  defining value  emphysema type = paraseptal
FindingClass  panlobular emphysema                             new
  subtype of      emphysema
  defining value  emphysema type = panlobular
  # All four: emphysema NOS and the three subtypes, each with a fixed defining value, as in
  # her nodule pattern (owner, 2026-10-16).
DataElement   emphysema type                                   new (name agreed with the owner, 2026-10-16)
  values          centrilobular, paraseptal, panlobular
DataElement   zonal predominance                               new
  values          upper lung, lower lung, no predominance
  # The Fleischner Society visual grading of centrilobular emphysema (trace, mild, moderate,
  # confluent, advanced destructive) is an assessment scheme that could sit beside the
  # generic severity; not drafted. A bare grade word ("moderate") is the generic severity
  # unless the report names Fleischner (S126).

# Arterial calcification
FindingClass  arterial calcification                           new
  anatomic scope  artery (RadLex RID478, a structure type) (required)
  # The aorta is not under artery in RadLex; whether it should be is a RadLex
  # question (S111, S121).
  elements        presence, interval change, severity
FindingClass  coronary artery calcification                    new
  subtype of      arterial calcification
  anatomic scope  set of coronary arteries (RID28727) (required)
                                                               data
Diagnosis     atherosclerosis                                  new
  may manifest as arterial calcification
  # No aortic calcification class: arterial calcification with a location covers the aorta.
  # Coronary artery calcification is called out as its own class, and a few other sites may
  # need the same later; not drafted here (owner, 2026-10-16).

# Abnormal size and caliber, stated absent by "normal" (S92)
FindingClass  cardiomegaly                                     new
  anatomic scope  heart (RID1385) (required)                   data
  elements        presence, interval change, severity
FindingClass  aortic dilation                                  new
  anatomic scope  aorta (RID480) (required)                    data
  elements        presence, interval change
  # No measurement: by S92 the caliber belongs to the aorta, described directly (S106).
FindingClass  esophageal dilation                              new
  anatomic scope  esophagus (RID95) (required)                 data
  elements        presence, interval change
  # No severity: not routinely graded (owner, 2026-10-16).
FindingClass  esophageal wall thickening                       new
  anatomic scope  esophagus (RID95) (required)                 data
  elements        presence, interval change, extent            extent existing
FindingClass  airway obstruction                               new
  anatomic scope  tracheobronchial tree (RID1246) (required)   data
  elements        presence, interval change,                   degree of narrowing existing
                  degree of narrowing

# Pulmonary embolism
Diagnosis     pulmonary embolism                               existing, used as it stands
  may manifest as pulmonary artery filling defect (obligate)   existing

# Degenerative change
FindingClass  degenerative change of spine                     new
  anatomic scope  spine (RID7741) (required)                   data
  elements        presence, interval change, severity

# Measured and described normal anatomy, the structures described directly (S106)
AnatomicLocation  main pulmonary artery (RID975)
  measurements    single spatial dimension, NOS, scoped to it (S62)
                    (recommended: diameter)

# Thymic involution
FindingClass  thymic involution                                new (owner, 2026-12-01, S142)
  anatomic scope  thymus (RID1430) (required)
  elements        presence
```

The anatomy for this group is RadLex's: artery (RID478) as a structure type (S127), heart, aorta, thoracic aorta (RID879), esophagus, trachea (RID1247), main bronchus (RID34918), main pulmonary artery, pulmonary artery (RID974), set of coronary arteries, thymus, spine, thoracic vertebral column (RID34572). The central pulmonary arteries are the pulmonary arteries in the hila (C22); RadLex 4.4 has the pulmonary hilum (RID34566) and the pulmonary artery but no node for the pulmonary artery within the hilum, so the pulmonary artery stands in, pending a request to RadLex.

**How the report uses it** (result graph, for orientation only):

```
Observation N   centrilobular emphysema, present, severity moderate, zonal predominance upper lung
                location: lung, both sides ("Moderate centrilobular emphysema, upper lobe predominant")
Observation O   coronary artery calcification, present, severity moderate
                location: set of coronary arteries ("Moderate coronary artery calcifications")
Observation P   arterial calcification, present, severity mild, location: thoracic aorta
Observation Q   atherosclerosis, present, location: thoracic aorta; P manifests Q
                ("mild atherosclerotic calcification")
Absent          cardiomegaly at heart ("The heart is normal in size")
Absent          aortic dilation at thoracic aorta ("normal in caliber")
Observation R   main pulmonary artery, the structure itself (S106); diameter 2.7 cm
                one Observation only: no normal or abnormal call is made (S92)
Observation S   thymic involution, present, location: thymus ("The thymus is involuted")
Absent          esophageal dilation and esophageal wall thickening at esophagus
                ("normal in caliber without wall thickening")
Absent          airway obstruction at trachea and at main bronchus ("The central airways are patent")
Absent          pulmonary embolism, near-certain, at the pulmonary arteries in the hila (C22)
                ("No central pulmonary embolism, within the limits of a non-dedicated study")
Observation T   degenerative change of spine, present, severity mild, location: thoracic vertebral column
```

## 4. Change notes

Sorted by who acts on them (owner, 2026-10-15: "This is exactly right"). Decision numbers are the decision record's.

### 4.1 Structure, for the reviewer

- **One component class, several wholes** (S84). The solid component of part-solid pulmonary parenchymal lesion has a component-of scope of two classes, the part-solid pulmonary nodule and the part-solid pulmonary mass.
- **Size at the family tops** (owner, 2026-10-15, building on S60 and S61). A finding binds the tops of the size families with a recommended method, so a report may give a long axis, a single dimension without method, three dimensions, or a volume. A **three-dimensional family top** is new.
- **No thing-specific measurements** (S90). There is no "solid component diameter": the component is measured like anything else. Renal length is the same case, as is our own common bile duct caliber.
- **Contact and invasion are connections, not finding classes** (S105, S131): what a specific lesion does in a specific patient, stated in the result graph from the lesion to the structure it touches, with its presence. The definitions hold none of it. Invasion is a kind of contact; compression is a kind of contact and of mass effect; obstruction is a finding of the obstructed structure with its cause (S113, S114). The kinds are to be fleshed out.
- **Call out, a subtle point: a measurement is a separate assertion from the call that something is normal or abnormal** (S92; the owner asked for this to be called out). "The right lower paratracheal lymph node measures 1.6 cm in short axis" states a fact about the node. "The node is enlarged" (lymphadenopathy) is the radiologist's judgment that the node is abnormal, a second assertion. So the measurement is not a property of the lymphadenopathy finding:
  - the size, and the appearance (nodal architecture, nodal shape, FDG avidity), are defined on the lymph node itself, scoped to it in her form (S62, S106), and every kind of node and its sided forms gets them by is-a;
  - lymphadenopathy keeps only presence and interval change;
  - a node that is measured and not called abnormal is one Observation (the node with its measurement); a node called abnormal is two (the measured node, supporting the lymphadenopathy). There are two only when the radiologist actually makes the call;
  - the threshold that turns a size into "abnormal" is a rule and stays out of the definitions (S86);
  - the same split applies to every finding that is the enlargement or abnormal size of a structure (splenomegaly and the spleen's length, an aortic aneurysm and the aortic diameter), and in her graph today those findings carry the structure's measurement.
- **More than one anatomic scope on a finding, all of which hold** (S99, using S48). Her findings have one anatomic scope each, and her kinds of anatomic scope are specific, region, and class; how the combination is encoded is hers. The pulmonary parenchymal lesion is scoped to the lung alone, and tissue-type scope is deferred (S110); emphysema still carries both the tissue type lung parenchyma and the region lung (3.7).
- **Edges on a parent reach every subtype** (S55, S91). The site-specific manifestation edges on metastatic disease (pulmonary nodule, hepatic mass, mediastinal lymphadenopathy, adrenal nodule) move down to the site subtypes; left on the parent they would be inherited by every site, so lymph node metastasis "may manifest as hepatic mass".
- **A new kind of edge: from a primary cancer to a site metastasis** (S94; the owner: "let's PROPOSE a new kind of edge here"). Metastatic disease from a lung primary has different manifestations, or at least different frequencies, from metastatic disease in general. The edge goes from the primary (lung cancer) to each site metastasis (adrenal metastasis, bone metastasis, and so on) and carries the frequency the way her manifestation edges carry typicality. It keeps the site metastases generic, so there is no node for every primary and site. Named "may metastasize to" (owner, 2026-10-15).
- **An organ's mass is a subtype of that organ's lesion** (owner, 2026-10-16, S96). Hepatic mass goes under the new hepatic lesion, and her renal mass under her renal lesion, so that "no liver lesion" covers a mass. In the lung, the new pulmonary parenchymal lesion is the parent of both the nodule and the mass, with the existing "pulmonary nodule may progress to pulmonary mass" edge between them (S67).
- **Worth knowing, no change: three definition facts the pertinent negatives rest on.** Subtype edges; the obligate typicality on her manifestation edges; and the Grouping node type, still the one ask of her for these (S82). The definitions supply only these; how the result graph uses them is the owner's (4.4). New here: a grouping can sit under another grouping (adrenal abnormality under abdominal abnormality), and its anatomic scope then passes down like any other (S79).
- **Describing anatomy directly** (S106, her recommendation). There is no "anatomy description" class: the structure takes its descriptors as a finding class does, in her form, each descriptor scoped to the anatomy node with no edge written on the RadLex node (S62): the lymph node with the size family tops and nodal architecture, nodal shape, and FDG avidity; the main pulmonary artery with its diameter. Thymic involution is a finding class of its own, scoped to the thymus (S142). Is-a carries these to every kind of node. This is what lets a measurement or a description of normal anatomy stand without a finding, and what the split above rests on; in a report the Observation's subject is the structure itself.
- *Under discussion with the owner, not yet for her:* separate nodes for group findings ([note](../plans/2026-10-15-individual-and-group-findings.md), S89).
- **An assessment scheme with several axes** (owner, 2026-10-16, S97). TNM staging is one scheme, with one authority and one version clock, and four axes that are elements of the scheme (T, N, M, and the stage group), where her schemes have one list. A classification prefix (clinical, pathological, post-therapy) is part of the scheme too.
- **Values as their own nodes, and value hierarchies** (owner, 2026-10-16, S97; the owner asked for this to be noted). A possible value of an element is a distinct node, and value nodes can form is-a hierarchies. Her DataElement values are already nodes, with no is-a among them; her scheme categories are held inline. Staging needs both (S143: a scheme has its elements, and a value can be a subtype of another value; the staging definitions are in [`graph/lung-cancer-staging.jsonl`](./graph/lung-cancer-staging.jsonl)): N2a and N2b are subtypes of N2, and reports say "N2 disease" as well as "N2a". The hierarchy is useful elsewhere too; for example (Claude's), interval change could have "changed" with increased and decreased under it, so that a report saying only "changed" has a value to point at.
- **One kind of contact for every lesion.** Because contact and invasion are connections in the result graph (S131), the same kinds serve a pulmonary mass touching the pleura, a renal mass invading the renal vein, and a pancreatic mass contacting the superior mesenteric artery, with no class per organ and no generic "lesion" concept, which the owner does not want (S5, S6).

### 4.2 Content, for the reviewer to add to the provisional graph

All clinical content here is the owner's or Claude's drafts for the owner, never hers to author.

- **Pulmonary lesion composition replaces attenuation** as the element's name in every graph (S88, S98); attenuation in Hounsfield units stays a measurement. Her existing element "composition" (cystic, predominantly cystic, mixed cystic and solid, solid), used by renal cyst, is renamed **renal cyst composition**: an element is named for the situation it is specific to (S98). To-do item 17.
- **Pulmonary parenchymal lesion** (new; the name is open, S110) carries pulmonary margin and pulmonary lesion composition (on CT), moved up from the nodule and the mass so that both inherit them (owner, 2026-10-16).
- **Pulmonary mass:** remove distribution and lesion count (group properties, S89); bind the size family tops. Calcification as a component finding is parked.
- **New:** pulmonary parenchymal lesion, with pulmonary nodule and pulmonary mass under it (S96); part-solid pulmonary mass.
- **Background findings** (3.7, reviewed with the owner, 2026-10-16): new emphysema (NOS) with centrilobular, paraseptal, and panlobular subtypes, each with a fixed defining value of a new emphysema type element, and a new zonal predominance element; arterial calcification with coronary artery calcification under it (agreed with the owner, 2026-10-16: no aortic calcification class; a few other named sites may need their own class later); atherosclerosis; cardiomegaly, aortic dilation, esophageal dilation, esophageal wall thickening, airway obstruction; degenerative change of spine; a new thymic involution finding class (S142).
- **Solid component:** renamed "solid component of part-solid pulmonary parenchymal lesion"; second whole added; "solid component diameter" removed.
- **Lymph nodes:** mediastinal lymphadenopathy loses short-axis diameter, nodal architecture, nodal shape, and FDG avidity, which move to the lymph node (S92); new lymph node metastasis, a subtype of metastatic disease with an anatomic scope of lymph node (S91); new hilar, supraclavicular, axillary, and internal mammary lymphadenopathy; the new manifestation edges in 3.3.
- **Pertinent negatives** (3.4, reviewed with the owner, 2026-10-15 and 2026-10-16): new endobronchial lesion, obstructive pneumonitis, pericardial effusion, malignant pericardial effusion, chest wall mass, bone lesion with the bone lesion density element, hepatic lesion (with hepatic mass under it, and likewise renal mass under her renal lesion), and the groupings adrenal abnormality (with adrenal nodule under it) and abdominal abnormality; new distant metastatic disease (S93); new site metastases (pulmonary, pleural, hepatic, adrenal, bone), each a subtype of metastatic disease with the manifestation edges moved down to them (pulmonary metastasis may manifest as pulmonary parenchymal lesion, and as pulmonary nodule, the more frequent case); lung cancer may manifest as endobronchial lesion and may cause obstructive pneumonitis; lung cancer's "may metastasize to" edges with their frequencies (S94; the frequencies are Claude's, illustrative).

### 4.3 RadLex

The CDE project defines no anatomic structures or relations: whatever this demonstration needs and RadLex lacks is a RadLex change request, written for a pull request to the RadLex repository (S111, S120, S121; [the RadLex change-request plan](../plans/2026-11-30-radlex-change-requests.md), status in [04](04-anatomy-gaps.md)).

- The thoracic nodal stations in 3.3: the stations, their sided forms, the is-a edges up to mediastinal lymph node and lymph node, the IASLC station as a code on each location, and the **contained-in** hierarchy, which is required (owner, 2026-10-15): the mediastinal compartments and spaces, the supraclavicular region, the axilla, and the parasternal region. Spaces go in the classic division they fit and otherwise directly in the mediastinum (owner, 2026-10-15). RadLex 4.4 has several of them; each is checked, and only what is missing is requested.
- Hilar lymph node is its own location, distinct from bronchopulmonary lymph node (owner, 2026-10-15). RadLex lists "hilar lymph node" and the station 10 labels as synonyms of bronchopulmonary lymph node (RID1497 and its sided forms); that is to be corrected, not followed (S109: "RadLex's synonym list is BY FAR the least authoritative POSSIBLE source in this space", owner). SNOMED CT keeps the two apart (53074004, 279816002), and the anatomic locations data places bronchopulmonary lymph node inside the lung. Where bronchopulmonary nodes sit relative to stations 11 to 13 is open.
- IASLC station 1 (low cervical, supraclavicular, and sternal notch) is wider than "supraclavicular lymph node".
- Lung parenchyma and the pulmonary hilum are each part of nothing in RadLex 4.4; part of the lung is to be requested (S111).
- The aorta is not under artery in RadLex (S111).
- The anatomy zone for "the visualized upper abdomen", with the other zones of partly imaged regions (S108, S122).

### 4.4 Result graph, for the owner

- "No pleural contact" is a contact connection from the mass to the pleura, absent; "No mediastinal invasion" an invasion connection to the mediastinum, absent (S105, S131).
- The Findings and the Impression are separate assertions: a finding the Impression restates is a second Observation, joined to the first by `SAME_REFERENT`, the relation saying both are about the same thing (S133).
- "Highly suspicious for primary lung cancer" and "suspicious for nodal metastases" are interpretations, each an assertion of its own: a diagnosis Observation with its own location, present and flagged, supported by the finding (S134, S135, S137).
- Three readings of absence, each resting on a definition fact and adding none: an absent class covers its subtypes (S29); an absent finding rules out a diagnosis whose manifestation it is marked obligate (S95, S130); an absent grouping covers everything under it, its subtypes (S123, S124). "Separate" is the exception relation to the primary (S82, S96).
- The N category, the T and M categories, and the stage group are result-graph statements computed by rules outside the definitions (S85, S86).
- The stage states what each category rests on, the absences included (no other nodal station, nothing on the opposite side, no distant metastatic disease), and that the stage group comes from the T, N, and M categories together (D41).
- Recommendations are result-graph objects; definitions for them are out of scope for now (S87).
- Background findings (3.7, reviewed with the owner, 2026-10-16): "normal in size" and "normal in caliber" are absent abnormal-size findings (S92); "atherosclerotic calcification" is the finding with the diagnosis it manifests; the plural "calcifications" is one finding with a severity, not a group of individual findings (S89); "within the limits of a non-dedicated study" is a limitation of the exam, to be carried on the Observation or the exam; "moderate" in "moderate centrilobular emphysema" is the generic severity (S126).
- The staging assessment (3.5): an assessment of the lung cancer Observation, with the classification stored once, a category on each axis, and links to the Observations each category rests on. "Presumptive" needs no representation: the result graph already represents the radiologist's assertions (owner, 2026-10-16).
- "No evidence of distant metastatic disease in the chest or upper abdomen" is distant metastatic disease, absent, at those regions. Which site metastases it rules out for this patient depends on the primary, so the rule reads it (S86, S93).
- "No suspicious lytic or sclerotic lesions" read as bone metastasis, absent, at bone; lesions the radiologist judges not suspicious are not reported at all (Claude's reading; accepted by the owner, 2026-10-16).
- "Contralateral" in the impression resolves against the side of the primary; the Observations are the same ones the findings state.
- "The visualized upper abdomen is otherwise unremarkable" is abdominal abnormality, absent, at the upper abdomen. "Visualized" adds nothing to represent (owner, 2026-10-23, S100).
