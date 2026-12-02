---
type: Worked Example
title: Lung Cancer Staging Background
description: Worked example of initial imaging staging for a part-solid lung mass under AJCC 9th edition — the clinical scenario, the radiology report, the provisional Foundation Context definitions, and how the Patient Context represents the report.
tags: [next-gen-schema, examples, lung-cancer, staging, AJCC-9, lymph-nodes, pertinent-negatives]
status: draft
generated: { by: ["human:talkasab", "antigravity"], at: 2026-12-02 }
sources: []
---

# Lung Cancer Staging Background

This page is the worked example behind the guided tour of the two-plane lung cancer staging report. All clinical data in the scenario and report is synthesized for this example. Every definition in this page is provisional, and its codes stand for the real codes to come.

**Reading the pseudo-code.** The definition blocks state Foundation Context definitions only: finding classes, diagnoses, groupings, anatomy, elements, values, and the staging scheme. Each block is followed by "How the report uses it", which shows the Patient Context (the result graph) for orientation only; report phrases, present and absent Observations, exception relations, connections, and inferences live there, never in the definitions. In the Patient Context, a flat statement carries no certainty marking, and a qualified one is flagged near-certain or possible. The Findings and the Impression are separate assertions, so a finding the Impression restates is a second Observation about the same thing; where the Impression restates a finding, the blocks below show the Findings' Observation.

## 1. The clinical scenario

This scenario is an example of a reasonably complex radiology report being represented.

A 67-year-old former smoker (45 pack-years, quit five years ago) in a lung cancer screening program. The baseline low-dose screening CT showed a 4.1 cm part-solid, spiculated nodule in the right upper lobe, predominantly solid. The patient has no symptoms and is referred for a diagnostic contrast-enhanced CT of the chest, with the upper abdomen through the adrenals included as usual.

The CT shows:

- **The primary.** A part-solid, spiculated right upper lobe mass, 4.1 cm in total long axis, with a 3.4 cm solid component. It is surrounded by lung, with no pleural contact and no invasion.
- **The nodes.** Two enlarged right-sided nodes, at 10R (hilar, 1.3 cm short axis) and 4R (lower paratracheal, 1.6 cm short axis). All other stations are normal in size, including 2R, 2L, 4L, 7, the left hilum, and both supraclavicular regions.
- **Pertinent negatives.** No separate nodules, no effusion, no pleural nodules, no liver or adrenal lesions, no suspicious bone lesions.
- **Background.** Emphysema and coronary calcification.

**Assessment.** A right upper lobe mass highly suspicious for primary lung cancer, presumptive clinical stage cT2a cN2a cM0, stage IIIA. T2a because the solid component, which alone sets T for a part-solid tumor, is over 3 cm and up to 4 cm; measured as a whole the mass would be T2b. N2a because 4R is the only N2 station; 10R is N1 and does not change the count.

**Recommendations.** FDG PET/CT and brain MRI to complete staging, and tissue sampling, with EBUS of 4R giving the diagnosis and the nodal stage together.

## 2. The report text

Lymph nodes in the report are named by anatomic description rather than by IASLC station number. The mapping from anatomic description to station belongs to the definitions.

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

The Foundation Context definitions needed for this report are organized in seven groups:

1. **The primary tumor.** The pulmonary lesion hierarchy, with one solid component class shared by the part-solid pulmonary nodule and the part-solid pulmonary mass.
2. **Lung cancer.** The lung cancer diagnosis class and its manifestation edges.
3. **The lymph nodes.** Lymphadenopathy finding classes, measurements and descriptors on the lymph node anatomy itself, and thoracic nodal stations as anatomic locations with the sided triad (unsided, left, right) for every lateralized station, taken from RadLex; what RadLex lacks becomes a RadLex change request, never a local node. Which N category a station gives is a calculation whose result the Patient Context states; it is not in any definition.
4. **The pertinent negatives.** The findings, diagnoses, groupings, and locations needed for the report's negative statements. The contact and invasion negatives that bear on T ("no pleural contact", "no mediastinal invasion") are connections in the Patient Context, shown with the primary tumor; the swept nodal stations are in the lymph node group.
5. **The staging assessment.** Only the output representation goes in the definitions: the T, N, and M categories, the stage group, and the classification prefix. The staging rule does not.
6. **The recommendations.** Out of scope for now.
7. **The background findings.** Incidental and normal findings, with their elements and measurements (severity and so on).

### 3.1 The primary tumor

Contact with and invasion of adjacent structures are not definitions: they are connections in the Patient Context, from the lesion to the structure it touches. Calcification is left out of this illustration.

```
FindingClass  pulmonary parenchymal lesion
  anatomic scope  lung (RID1301), region (required)
  elements        presence, interval change, pulmonary margin,
                  pulmonary lesion composition, on CT
  # The common parent of the nodule and the mass, as hepatic lesion is of hepatic mass.
  # Everything here passes down to both under inheritance: the anatomic scope,
  # the margin, and the composition (the categorizing element stays on the parent).

FindingClass  pulmonary nodule
  subtype of      pulmonary parenchymal lesion
  may progress to pulmonary mass

FindingClass  pulmonary mass
  subtype of      pulmonary parenchymal lesion
  anatomic scope  lung (required)
  elements        presence, interval change
  measurements    single spatial dimension, NOS
                    (recommended: long-axis diameter)
                  two-dimensional spatial measurement, NOS
                  three-dimensional spatial measurement, NOS
                  volume, NOS
  # Composition comes from the parent. Long-axis, short-axis, and mean diameter are
  # diameters, under a diameter node in the single-dimension family; the size
  # families name no modalities.

FindingClass  part-solid pulmonary mass
  subtype of      pulmonary mass
  defining value  pulmonary lesion composition = part-solid
  has component   solid component of part-solid pulmonary parenchymal lesion,
                    at least one

FindingClass  part-solid pulmonary nodule
  subtype of      pulmonary nodule
  defining value  pulmonary lesion composition = part-solid
  has component   solid component of part-solid pulmonary parenchymal lesion,
                    at least one

FindingClass  solid component of part-solid pulmonary parenchymal lesion
  component-of scope  part-solid pulmonary nodule,
                      part-solid pulmonary mass
  fixed value     pulmonary lesion composition = solid
  elements        presence
  measurements    the same four size family tops as the mass
                    (recommended: long-axis diameter)

DataElement   pulmonary lesion composition
  definition      the make-up of a pulmonary nodule or mass on CT:
                  solid, ground glass, or both
  values          solid, part-solid, non-solid

DataElement   pulmonary margin
  values          smooth, lobulated, irregular, spiculated

AnatomicLocation  anterior segment of upper lobe of right lung (RadLex RID1308)
  part of         upper lobe of right lung (RID1303)
```

**How the report uses it** (Patient Context, for orientation only):

```
Observation     [mass] part-solid pulmonary mass, present
                margin spiculated; long-axis diameter 4.1 cm
                location: anterior segment of upper lobe of right lung
Observation     [solid-component] solid component of part-solid pulmonary parenchymal lesion, present
                long-axis diameter 3.4 cm; location taken from its whole
[mass]  HAS_COMPONENT  [solid-component]
Connection      [mass] contacts pleura, absent ("with no pleural contact")
Connection      [mass] invades mediastinum, absent ("No mediastinal invasion")
```

"No pleural contact" is a contact connection from the mass to the pleura, stated absent. Invasion is a kind of contact, so the absent contact with the pleura also denies invasion of it. "The mass is surrounded by lung parenchyma" is kept as text: the location says where the mass is, not what surrounds it, and no other denial is read from it.

### 3.2 Lung cancer

The lung cancer diagnosis has manifestation edges to the pulmonary mass, the part-solid pulmonary nodule, and mediastinal lymphadenopathy. "Highly suspicious for primary lung cancer" is not a definition: in the Patient Context it is the reading of the mass, an assertion of its own, a lung cancer Observation with its own location, its presence present and flagged, supported by the mass.

### 3.3 The lymph nodes

```
FindingClass  mediastinal lymphadenopathy
  anatomic scope  mediastinal lymph node (required)
  elements        presence, interval change
  # Lymphadenopathy is the radiologist's call that a node is abnormal. The size and
  # appearance belong to the node itself, which exists whether or not it is called abnormal.

AnatomicLocation  lymph node (RID13296)
  # Described directly, and by is-a every kind of node, sided forms included;
  # the descriptors are scoped to it, with no edge written on the RadLex node.
  measurements    single spatial dimension, NOS
                    (recommended: short-axis diameter)
                  two-dimensional spatial measurement, NOS
                  three-dimensional spatial measurement, NOS
                  volume, NOS
  elements        nodal architecture, nodal shape, FDG avidity (on PET)

FindingClass  hilar lymphadenopathy
  anatomic scope  hilar lymph node (required)
  elements        presence, interval change

FindingClass  supraclavicular lymphadenopathy
  anatomic scope  supraclavicular lymph node (required)
  elements        presence, interval change

FindingClass  axillary lymphadenopathy
  anatomic scope  axillary lymph node (required)
  elements        presence, interval change

FindingClass  internal mammary lymphadenopathy
  anatomic scope  internal mammary lymph node (required)
  elements        presence, interval change

Diagnosis     lymph node metastasis
  subtype of      metastatic disease
  anatomic scope  lymph node (required)
  may manifest as mediastinal, hilar, supraclavicular, axillary,
                  and internal mammary lymphadenopathy
Diagnosis     lung cancer
  may manifest as hilar lymphadenopathy,
                  supraclavicular lymphadenopathy
Diagnosis     reactive lymphadenopathy
  may manifest as hilar lymphadenopathy
```

Every lateralized location has the sided triad (unsided, left, right), and an Observation names the sided one. The IASLC station is a code on the location, so the report never states it and the Patient Context can still reach it. These locations come from RadLex and follow the IASLC 2009 map; what RadLex lacks becomes a RadLex change request, never a local node.

```
AnatomicLocation  lymph node (RID13296)
  mediastinal lymph node (RID28891)              is a lymph node
    paratracheal lymph node, + left, right (RID7726)
                                                 is a mediastinal
      upper paratracheal lymph node, + left, right (RID1465; RID1469, RID1467)
                                                 is a paratracheal  IASLC 2L, 2R
      lower paratracheal lymph node, + left, right
                                                 is a paratracheal  IASLC 4L, 4R
    prevascular lymph node                       is a mediastinal   IASLC 3a
    retrotracheal lymph node                     is a mediastinal   IASLC 3p
    aortopulmonary lymph node (RID1477)          is a mediastinal   IASLC 5
    para-aortic thoracic lymph node (RID28935)   is a mediastinal   IASLC 6
    subcarinal lymph node (RID1482)              is a mediastinal   IASLC 7
    paraesophageal lymph node, + left, right (RID1484; RID1488, RID1486)
                                                 is a mediastinal   IASLC 8L, 8R
    pulmonary ligament lymph node, + left, right (RID1490; RID1494, RID1492)
                                                 is a mediastinal   IASLC 9L, 9R
  hilar lymph node, + left, right                is a lymph node    IASLC 10L, 10R
  supraclavicular lymph node, + left, right (RID1516 and sided forms)
                                                 is a lymph node    IASLC 1L, 1R
  axillary lymph node, + left, right (RID1517 and sided forms)
                                                 is a lymph node    not on the map (M)
  internal mammary lymph node, + left, right     is a lymph node    not on the map (M)
```

Stations 11 to 14 (interlobar to subsegmental) are not used by this report and are left out.

The tree above is the **is-a** hierarchy (kinds of lymph node). The **contained-in** hierarchy is required as well, and is usually the more important one for anatomy. Each space goes in the natural division it fits, and otherwise directly in the mediastinum.

```
thorax
  mediastinum (RID1384)
    prevascular space                      contains prevascular lymph node (3a); runs apex to carina
    paratracheal space, + left, right      contains upper and lower paratracheal lymph nodes (2, 4)
    retrotracheal space                    contains retrotracheal lymph node (3p); runs apex to carina
    aortopulmonary window                  contains aortopulmonary lymph node (5); at the dividing plane
    superior mediastinum
      para-aortic space                    contains para-aortic thoracic lymph node (6)
    inferior mediastinum
      middle mediastinum
        subcarinal space                   contains subcarinal lymph node (7)
      posterior mediastinum                contains paraesophageal lymph nodes (8)
  lung, + left, right
    pulmonary hilum, + left, right (RID34566 and sided forms)
                                           contains hilar lymph nodes (10)
  pulmonary ligament, + left, right        contains pulmonary ligament lymph nodes (9)
  chest wall
    parasternal region, + left, right      contains internal mammary lymph nodes
supraclavicular region, + left, right      contains supraclavicular lymph nodes (1)
axilla, + left, right                      contains axillary lymph nodes
```

The classic division is used (superior and inferior, the inferior split into anterior, middle, and posterior). Stations 3a, 3p, and 4 cross the plane of the sternal angle and station 5 sits on it, so their spaces go directly in the mediastinum.

**How the report uses it** (Patient Context, for orientation only):

```
Observation     [node-4R] right lower paratracheal lymph node, the structure itself   (IASLC 4R)
                short-axis diameter 1.6 cm
Observation     [adenopathy-4R] mediastinal lymphadenopathy, present
                location: right lower paratracheal lymph node
                [node-4R] supports [adenopathy-4R]
                ("An enlarged right lower paratracheal lymph node measures 1.6 cm")
Observation     [node-10R] right hilar lymph node, the structure itself               (IASLC 10R)
                short-axis diameter 1.3 cm
Observation     [adenopathy-10R] hilar lymphadenopathy, present
                location: right hilar lymph node; [node-10R] supports [adenopathy-10R]
Observation     [nodal-met-4R] lymph node metastasis, present, possible;
                [adenopathy-4R] supports [nodal-met-4R]
                location: right lower paratracheal lymph node; likewise one at the right hilar node
                ("suspicious for nodal metastases", in the Impression)
Observation     mediastinal lymphadenopathy, presence: absent, at: right upper paratracheal,
                left paratracheal (covers left upper and left lower), prevascular,
                aortopulmonary, subcarinal, paraesophageal (covers both sides)
Observation     hilar lymphadenopathy, presence: absent, at left hilar lymph node
Observation     supraclavicular lymphadenopathy, presence: absent,
                at supraclavicular lymph node (covers both sides)
Observation     axillary and internal mammary lymphadenopathy, presence: absent (covers both sides)
```

Two Observations per node are used only because the radiologist calls these nodes abnormal; a node measured and not called abnormal is a single Observation of the node itself. The N category (N2a here) is a Patient Context statement computed from these Observations; the rule is not in the definitions.

### 3.4 The pertinent negatives

The negatives about contact and invasion are connections, in 3.1, and the swept nodal stations are in 3.3; the normal statements that are not about staging (heart size, the pulmonary artery, the aorta, the esophagus, the thymus, the central airways, pulmonary embolism) are background findings, in 3.7. Which T or M category a negative rules out is the rule's business, not the definitions'; the definitions supply only the findings, the diagnoses, and the locations the rule reads.

```
# Separate tumor nodules: same lobe, another ipsilateral lobe, or the other lung
FindingClass  pulmonary parenchymal lesion
  # Defined in 3.1.
AnatomicLocation  the lobes and lungs

# The airway
FindingClass  endobronchial lesion
  anatomic scope  bronchus (RID1249) (required)
  elements        presence, interval change
  measurements    the size family tops
FindingClass  atelectasis
Diagnosis     obstructive pneumonitis
  # A diagnosis, not a finding.
  may manifest as consolidation
Diagnosis     lung cancer
  may manifest as endobronchial lesion
  may cause       obstructive pneumonitis

# The pleura and the pericardium
FindingClass  pleural effusion
FindingClass  nodular pleural thickening
FindingClass  pneumothorax
FindingClass  pericardial effusion
  anatomic scope  pericardial cavity (RadLex RID1408) (required)
  elements        presence, interval change, amount
Diagnosis     malignant pericardial effusion
  may manifest as pericardial effusion (obligate)
Diagnosis     malignant pleural effusion
  may manifest as pleural effusion (obligate)

# The chest wall, the bones, and the upper abdomen
FindingClass  chest wall mass
  anatomic scope  chest wall (RID2468) (required)
  elements        presence, interval change
  measurements    the size family tops
FindingClass  bone lesion
  anatomic scope  bone (RadLex RID13197, "bone organ", a structure type) (required)
  # A structure-type scope admits any bone and any part of one, cortex and marrow
  # included.
  elements        presence, interval change, bone lesion density
  measurements    the size family tops
DataElement   bone lesion density
  # The values apply only to bone lesions.
  values          lytic, sclerotic, mixed lytic and sclerotic
FindingClass  hepatic lesion
  # A lesion is focal by definition; regional or diffuse changes are abnormalities,
  # not lesions.
  anatomic scope  liver (required)
  elements        presence, interval change
  measurements    the size family tops
FindingClass  hepatic mass
  subtype of      hepatic lesion
FindingClass  renal mass
  subtype of      renal lesion
Grouping      adrenal abnormality
  anatomic scope  adrenal gland (required)
  elements        presence
FindingClass  adrenal nodule
  subtype of      adrenal abnormality
Grouping      abdominal abnormality
  anatomic scope  abdomen (required)
  elements        presence
  subtypes        adrenal abnormality, hepatic lesion, renal abnormality,
                  and in time every abdominal finding
  # A grouping of groupings, with open-ended membership. The findings a grouping
  # covers are its subtypes, and a finding may have a grouping as a second parent:
  # upper abdominal abnormality, under abdominal abnormality, includes hepatic
  # abnormality, and renal abnormality takes a second parent there. The regions
  # these groupings refer to are RadLex anatomic locations.

# Metastatic disease, by site
Diagnosis     metastatic disease
  # A subtype carries every edge its parent declares. Site-specific manifestation
  # edges sit on the site subtypes, not on the parent; left on the parent, they
  # would give lymph node metastasis "may manifest as hepatic mass".
Diagnosis     distant metastatic disease
  subtype of      metastatic disease
  # "Distant" is relative to the primary: a hilar node is regional for a lung
  # primary, an adrenal metastasis distant. Which sites count as distant for which
  # primary is the staging rule's, not a definition.

# Where a lung primary spreads: the "may metastasize to" edge runs from a primary
# cancer to a site metastasis, carrying how often that primary spreads there. The
# site metastases stay generic, so there is no node per primary and site.
# Frequencies are illustrative.
Diagnosis     lung cancer
  may metastasize to  lymph node metastasis, very frequent
                      adrenal metastasis, frequent
                      bone metastasis, frequent
                      hepatic metastasis, frequent
                      pleural metastasis, frequent
                      pulmonary metastasis, occasional
  # What the edge cannot say: that one site looks different by primary (bone
  # metastases from lung cancer mostly lytic, from prostate cancer mostly sclerotic).
Diagnosis     pulmonary metastasis
  subtype of      metastatic disease
  anatomic scope  lung (required)
  may manifest as pulmonary parenchymal lesion
                  pulmonary nodule, frequent
  # Pulmonary parenchymal lesion covers a nodule or a mass; pulmonary nodule is
  # kept as the more frequent case.
Diagnosis     pleural metastasis
  subtype of      metastatic disease
  anatomic scope  pleura (required)
  may manifest as nodular pleural thickening
  may cause       malignant pleural effusion
Diagnosis     hepatic metastasis
  subtype of      metastatic disease
  anatomic scope  liver (required)
  may manifest as hepatic lesion, hepatic mass
Diagnosis     adrenal metastasis
  subtype of      metastatic disease
  anatomic scope  adrenal gland (required)
  may manifest as adrenal nodule
Diagnosis     bone metastasis
  subtype of      metastatic disease
  anatomic scope  bone (required)
  may manifest as bone lesion
Diagnosis     lymph node metastasis
  # Defined in 3.3.
  may manifest as mediastinal lymphadenopathy
```

The anatomy for this group is RadLex's: bronchus (RID1249), pericardial cavity (RID1408), bone organ (RID13197, a structure type), and upper abdomen (RID29990, a regional part of the abdomen proper).

The lobes are in RadLex (upper and lower lobes of the right lung, the middle lobe, the left lung), and the segment of the primary is part of its lobe (3.1). That part-of edge is what lets the rule tell "same lobe" from "another ipsilateral lobe".

**How the report uses it** (Patient Context, for orientation only):

```
Observation     [no-RUL-nodules] pulmonary parenchymal lesion, presence: absent,
                at upper lobe of right lung ("No separate nodules in the right upper lobe")
                [no-RUL-nodules]  EXCEPT  [mass], the primary ("separate")
Observation     pulmonary parenchymal lesion, presence: absent, at middle lobe of lung and at
                lower lobe of right lung ("in the other ipsilateral lobes")
Observation     pulmonary parenchymal lesion, presence: absent, at left lung ("or in the left lung")
Observation     endobronchial lesion, atelectasis, obstructive pneumonitis, presence: absent;
                no location, so none anywhere
Observation     pleural effusion and pneumothorax at pleural space; nodular pleural thickening at
                pleura ("pleural nodularity"), presence: absent; unsided, so both sides
Observation     pericardial effusion, presence: absent, at pericardial cavity
Observation     chest wall mass, presence: absent, at chest wall
Observation     bone metastasis, presence: absent, at bone ("No suspicious lytic or sclerotic lesions")
Observation     hepatic lesion, presence: absent, at liver ("No focal liver lesion")
Observation     adrenal abnormality, presence: absent, at adrenal gland, both sides
                ("The adrenal glands are normal")
Observation     abdominal abnormality, presence: absent, at upper abdomen
                ("The visualized upper abdomen is otherwise unremarkable")
Observation     [no-distant-mets] distant metastatic disease, presence: absent, at thorax and at
                upper abdomen ("No evidence of distant metastatic disease in the chest or upper abdomen")
                no exception edge: the suspected nodal metastases ([nodal-met-4R]) are regional, not distant
```

What the Patient Context reads from these, using definition facts and adding none:

- An absent parent covers its subtypes. The absent pulmonary parenchymal lesion Observations cover a second mass as well as a nodule, because both are subtypes of pulmonary parenchymal lesion; the exception edge on `[no-RUL-nodules]` keeps the primary out ("separate").
- An absent finding rules out a diagnosis whose manifestation it is marked obligate: no pleural effusion, so no malignant pleural effusion, and likewise for the pericardium. Obligate names no modality: the absence is already relative to the exam's modality.
- An absent grouping covers everything under it: adrenal abnormality covers adrenal nodule, and abdominal abnormality covers adrenal abnormality, hepatic lesion, and the rest.

"Distant" says what the radiologist means: the nodes called suspicious for metastases are regional, so the Impression's denial is of distant metastatic disease, not of metastatic disease.

### 3.5 The staging assessment

Only the output representation is defined: the scheme, its categories, and what it assesses. The rule that computes a stage from the findings is not. An AssessmentScheme is a named scheme with an issuing authority and its own version clock.

```
AssessmentScheme  AJCC lung cancer staging, Version 9
  issuing authority  American Joint Committee on Cancer
                     (UICC TNM 9th edition, from IASLC proposals)
  scheme version     Version 9, effective 1 January 2025
  scheme scope       observation
  axes, each an element of the scheme
    T category       TX, T0, Tis, T1 (T1mi, T1a, T1b, T1c),
                     T2 (T2a, T2b), T3, T4
    N category       NX, N0, N1, N2 (N2a, N2b), N3
    M category       M0, M1 (M1a, M1b, M1c (M1c1, M1c2))
    stage group      occult carcinoma, 0, IA (IA1, IA2, IA3),
                     IB, IIA, IIB, IIIA, IIIB, IIIC, IVA, IVB
    # Each category is its own value node, and value nodes can nest by is-a:
    # N2a and N2b are subtypes of N2, M1c1 and M1c2 of M1c, IA1 to IA3 of IA.
  classification     clinical (c), pathological (p), post-therapy clinical (yc),
                     post-therapy pathological (yp), recurrence (r)

Diagnosis     lung cancer
  assessed by     AJCC lung cancer staging, Version 9
```

**How the report uses it** (Patient Context, for orientation only):

```
Observation     [lung-cancer] lung cancer, present, near-certain; [mass] supports [lung-cancer]
                ("highly suspicious for primary lung cancer", in the Impression; 3.2)
                location: upper lobe of right lung, as the Impression states it
Assessment      AJCC lung cancer staging, Version 9, of [lung-cancer]
                classification: clinical, stored once, as the report states it ("Presumptive clinical
                stage"; "presumptive" adds nothing, since every Observation is the radiologist's assertion)
                T category T2a; N category N2a; M category M0; stage group IIIA
                rests on: [solid-component], the 3.4 cm solid component (T, "based on the 3.4 cm solid
                          component"); [adenopathy-4R] and [nodal-met-4R] at the right lower paratracheal
                          node (N, "a single involved ipsilateral mediastinal station");
                          [no-distant-mets] and the pertinent negatives (M)
```

"Presumptive" needs nothing in either plane: the Patient Context is a representation of the radiologist's assertions, so every stage in it is already the radiologist's presumption. The assessment links to the Observations each category rests on. The stage group is computed from T, N, and M by the rule, as each category is computed from the Observations.

### 3.6 The recommendations

Out of scope for now. The intended direction is a generic recommendation hierarchy in the definitions, with the specific details (FDG PET/CT, brain MRI, EBUS of the right lower paratracheal node, multidisciplinary review) in the Patient Context.

### 3.7 The background findings

These fall into three kinds of statement: findings with a severity (emphysema, the calcifications, the degenerative change); "normal size" and "normal caliber", which are the radiologist's normal call and so are absent abnormal-size findings; and measured or described normal anatomy, where the structure is described directly.

```
# Emphysema
FindingClass  emphysema
  # Emphysema NOS, used when the type is not given.
  anatomic scope  all of: lung parenchyma (RID35739), tissue type
                          lung (RID1301), region (required; both hold)
  elements        presence, interval change, severity,
                  zonal predominance, emphysema type
  # Severity values: minimal, mild, moderate, severe.
FindingClass  centrilobular emphysema
  subtype of      emphysema
  defining value  emphysema type = centrilobular
FindingClass  paraseptal emphysema
  subtype of      emphysema
  defining value  emphysema type = paraseptal
FindingClass  panlobular emphysema
  subtype of      emphysema
  defining value  emphysema type = panlobular
  # Emphysema NOS and the three subtypes, each subtype with a fixed defining value.
DataElement   emphysema type
  values          centrilobular, paraseptal, panlobular
DataElement   zonal predominance
  values          upper lung, lower lung, no predominance
  # The Fleischner Society visual grading of centrilobular emphysema (trace, mild,
  # moderate, confluent, advanced destructive) is an assessment scheme that could sit
  # beside the generic severity. A bare grade word ("moderate") is the generic severity
  # unless the report names Fleischner.

# Arterial calcification
FindingClass  arterial calcification
  anatomic scope  artery (RadLex RID478, a structure type) (required)
  # The aorta is not under artery in RadLex, pending a request to RadLex.
  elements        presence, interval change, severity
FindingClass  coronary artery calcification
  subtype of      arterial calcification
  anatomic scope  set of coronary arteries (RID28727) (required)
Diagnosis     atherosclerosis
  may manifest as arterial calcification
  # No aortic calcification class: arterial calcification with a location covers
  # the aorta. Coronary artery calcification is called out as its own class.

# Abnormal size and caliber, stated absent by "normal"
FindingClass  cardiomegaly
  anatomic scope  heart (RID1385) (required)
  elements        presence, interval change, severity
FindingClass  aortic dilation
  anatomic scope  aorta (RID480) (required)
  elements        presence, interval change
  # No measurement: the caliber belongs to the aorta, described directly.
FindingClass  esophageal dilation
  anatomic scope  esophagus (RID95) (required)
  elements        presence, interval change
  # No severity: not routinely graded.
FindingClass  esophageal wall thickening
  anatomic scope  esophagus (RID95) (required)
  elements        presence, interval change, extent
FindingClass  airway obstruction
  anatomic scope  tracheobronchial tree (RID1246) (required)
  elements        presence, interval change, degree of narrowing

# Pulmonary embolism
Diagnosis     pulmonary embolism
  may manifest as pulmonary artery filling defect (obligate)

# Degenerative change
FindingClass  degenerative change of spine
  anatomic scope  spine (RID7741) (required)
  elements        presence, interval change, severity

# Measured and described normal anatomy, the structures described directly
AnatomicLocation  main pulmonary artery (RID975)
  measurements    single spatial dimension, NOS, scoped to it
                    (recommended: diameter)

# Thymic involution
FindingClass  thymic involution
  anatomic scope  thymus (RID1430) (required)
  elements        presence
```

The anatomy for this group is RadLex's: artery (RID478) as a structure type, heart, aorta, thoracic aorta (RID879), esophagus, trachea (RID1247), main bronchus (RID34918), main pulmonary artery, pulmonary artery (RID974), set of coronary arteries, thymus, spine, thoracic vertebral column (RID34572). The central pulmonary arteries are the pulmonary arteries in the hila; RadLex 4.4 has the pulmonary hilum (RID34566) and the pulmonary artery but no node for the pulmonary artery within the hilum, so pulmonary artery is the nearest class RadLex has, pending a request to RadLex to add the structure meant.

**How the report uses it** (Patient Context, for orientation only):

```
Observation     centrilobular emphysema, present, severity moderate, zonal predominance upper lung
                location: lung, both sides ("Moderate centrilobular emphysema, upper lobe predominant")
Observation     coronary artery calcification, present, severity moderate
                location: set of coronary arteries ("Moderate coronary artery calcifications")
Observation     [aortic-calc] arterial calcification, present, severity mild, location: thoracic aorta
Observation     [atherosclerosis] atherosclerosis, present, location: thoracic aorta;
                [aortic-calc] manifests [atherosclerosis] ("mild atherosclerotic calcification")
Observation     cardiomegaly, presence: absent, at heart ("The heart is normal in size")
Observation     aortic dilation, presence: absent, at thoracic aorta ("normal in caliber")
Observation     main pulmonary artery, the structure itself; diameter 2.7 cm
                one Observation only: no normal or abnormal call is made
Observation     thymic involution, present, location: thymus ("The thymus is involuted")
Observation     esophageal dilation and esophageal wall thickening, presence: absent, at esophagus
                ("normal in caliber without wall thickening")
Observation     airway obstruction, presence: absent, at trachea and at main bronchus
                ("The central airways are patent")
Observation     pulmonary embolism, presence: absent, near-certain, at the pulmonary arteries in the hila
                ("No central pulmonary embolism, within the limits of a non-dedicated study")
Observation     degenerative change of spine, present, severity mild, location: thoracic vertebral column
```
