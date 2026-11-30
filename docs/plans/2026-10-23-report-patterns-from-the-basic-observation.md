# Plan: the report patterns, as variations on the basic observation

**Written:** 2026-10-23 by Claude, at the owner's direction. **Status:** proposed; the book's lead section is drafted (step 1), with certainty as decided on 24 October (S104). **Supersedes** [the plan of 19 October](2026-10-19-book-entries-from-lung-staging.md), which listed only the lung staging report's patterns and treated the book as a set of reports. **Commits:** the owner approves each one, and the messages are written for a reader of the history.

## Goal

The book of report patterns ([`13-book-of-report-patterns.md`](../next-gen-schema/13-book-of-report-patterns.md)) is the comprehensive documentation of how the assertions of a **single report** are represented (owner, 23 October). It leads with the basic pattern, a radiologist describing a finding that is seen, recorded as one Observation, and every other pattern is a variation on it (S101). Connecting referents across reports over time is a separate subject (S102); its ideas go to [`notes/longitudinal-linking-ideas.md`](../../notes/longitudinal-linking-ideas.md), not here.

## Sources of examples

- **The imaging-problem-list sample data:** <https://github.com/openimagingdata/imaging-problem-list/tree/dev/sample_data/example2>, ten reports for one patient, with the findings extracted from each. Claude compared every sentence with its extraction on 23 October. Cited below by exam and date, for example "CT abdomen, 2022-11-03".
- **The lung staging demonstration** ([`14-lung-staging-demonstration.md`](../next-gen-schema/14-lung-staging-demonstration.md)): its report and result-graph blocks.
- **The book's current entries:** the pyelonephritis report, the pleural effusion in the setting of pneumonia, and the part-solid nodule.

## The patterns

Every pattern below is documented in the book with all its examples. The working titles are not agreed terms. "Reading" says whether the representation is already settled by the owner or is still open.

### 0. The basic pattern (S101)

A finding that is seen, as one Observation. Its parts: what it is; where it is; the quoted text; a provenance record (how and when the record was made; if not by a radiologist, whether and when one reviewed it; any extractor's confidence); and the attribute table (presence, change from prior, size, "color", enhancement, and so on), whose descriptors are sub-objects. Certainty (S104) is flat statement, near-definite, or indeterminate, carried on each attribute and on the location, never on the Observation or its finding class. Examples: "Moderate sigmoid diverticulosis is present, increased from mild on prior exam" (CT abdomen, 2022-11-03); "A small 6 mm hypodense lesion is present in segment 6" (the same exam). **Settled.**

### 1. Variations on presence

| Pattern | Examples | Reading |
|---|---|---|
| A finding stated absent | "No ascites." "No pericardial effusion." "No associated abscess." | Settled |
| Several findings denied in one sentence | "No mass, hemorrhage, or abnormal enhancement." (MR brain, 2023-01-25) | Settled: one Observation each |
| One finding denied at several places | "No ureteral or bladder calculi." "No right upper paratracheal, left paratracheal, … lymphadenopathy." (lung) | Settled (S85) |
| A broad finding denied covers the narrower ones | "No pleural effusion" denies every kind of pleural effusion; the extraction recorded only "massive pleural effusion, absent". "No separate nodules …" (lung) | Settled (S29, S96) |
| "Normal" as a specific abnormality denied | "The heart is normal in size." "The abdominal aorta is of normal caliber." "The biliary ducts are not dilated." | Settled (S92) |
| Preserved, patent, negative | "The glenohumeral joint space is preserved." "The major dural venous sinuses are patent." "Sonographic Murphy sign is negative." | Open: which abnormality each denies |
| An organ unremarkable: the category denied | "Urinary bladder, seminal vesicles, and prostate gland are unremarkable." "The adrenal glands are normal." | Settled (S29) |
| A category across organs | "No acute cardiopulmonary abnormality." "No acute intracranial abnormality." | Open: groupings across organs, and "acute" |
| The remainder denied, with its exception | "No other focal lesion." "No additional nodules identified." "The remainder of the bowel is unremarkable." "Right kidney is otherwise unremarkable." | Settled (S82) |
| The remainder denied, with nothing to except | "The visualized upper abdomen is otherwise unremarkable." (lung) | Settled (S100) |

### 2. Measurements (S103)

| Pattern | Examples | Reading |
|---|---|---|
| A measured finding, method not stated | "A 4 mm solid pulmonary nodule." "Right lower pole stone measures 3 mm." | Settled (S60, S61) |
| A measured finding, method stated | "4.1 cm in total long axis." (lung) | Settled |
| An inexact size | "approximately 3 mm", "about 4–5 mm", "up to 7 mm" | Open |
| A normal structure measured, with a normal call | "The common bile duct measures 5 mm, within normal limits." "The spleen is normal in size measuring 10 cm." | Settled (S90, S92) |
| A normal structure measured, with no call | "The main pulmonary artery measures 2.8 cm." "Common bile duct measures 4 mm." | Settled (S90, S92) |
| A measured structure called abnormal | "The ascending aorta measures 4.2 cm in maximal diameter, representing mild fusiform aneurysmal dilation." "Prostate gland is mildly enlarged, estimated at 35 grams." "An enlarged right lower paratracheal lymph node measures 1.6 cm in short axis." (lung) | Settled (S92, S103) |

### 3. Plurals and groups

| Pattern | Examples | Reading |
|---|---|---|
| A plural with no count | "Multiple gallstones are present." "Small parapelvic cysts are present in the left kidney." | Open |
| A plural with its largest member described | "Multiple small calculi measuring up to 7 mm." "Multiple scattered T2/FLAIR hyperintense foci … The largest focus measures 5 mm in the right frontal subcortical white matter." | Open |
| A group with examples | "Vascular calcifications are present, including at the mitral annulus and within the coronary arteries." "Multiple pulmonary nodules … including a 6 mm nodule in the left lower lobe." | Open (S89; to-do item 18) |
| A plural that names its members | "Healed fractures of the left 7th and 8th ribs." | Open |
| A plural across both sides | "Both kidneys demonstrate small nonobstructing calculi." "Mild mucosal thickening in the maxillary sinuses bilaterally." | Open |
| A plural that is a severity, not a group | "Moderate coronary artery calcifications." (lung) "Mild coronary artery calcification." | Settled (S89) |

### 4. Interpretation and certainty

| Pattern | Examples | Reading |
|---|---|---|
| A finding with its interpretation | "Focal airspace opacity in the right lower lobe consistent with pneumonia." "Wall thickening of the sigmoid colon with pericolonic fat stranding consistent with acute diverticulitis." | Settled (book: pyelonephritis) |
| Degrees of certainty | "consistent with", "compatible with", "suggestive of", "likely representing", "raising the possibility of", "highly suspicious for" | Settled: three values on each attribute and the location (S104). Open: which phrase falls in which value, "likely" above all |
| Certainly present, uncertain in nature | "A small 6 mm hypodense lesion …, likely representing a simple cyst." "A 1.6 cm focal area of increased attenuation …, etiology uncertain." | Open |
| A hedged negative | "No definite pulmonary nodule." "No evidence of obstructive hydrocephalus." The owner's: "no sonographically evident ureteral calculi", "no CT-evident infection or inflammation", "no radiographically evident osteomyelitis". | Settled: "no definite" and "no evidence of", with or without a modality named, are absent, near-definite; every absence is relative to the exam's modality (S104) |
| A hedged location | "Calcific tendonitis of the left shoulder, likely involving the supraspinatus tendon." (left shoulder radiograph, 2021-05-22) | Settled: the certainty is on the location (S104). Open: keeping the location the report is sure of alongside |
| Alternatives | "Suggesting chronic rotator cuff tendinopathy or partial tear." (the same report) | Open: two indeterminate Observations, or one with alternatives |
| "Indeterminate" with nothing named | "Indeterminate 1.6 cm liver lesion." "Etiology uncertain." (CT abdomen, 2025-10-07) | Open: the lesion is present, flat statement, and no reading is named to carry a certainty |
| Findings and impression at different certainty | "Likely sequela of prior pneumonia" in the findings, "sequela of prior pneumonia" in the impression (CT chest, 2022-09-22) | Open |
| A present finding with a complication denied | "Moderate sigmoid diverticulosis …, without evidence of diverticulitis." "Non-obstructing stone." | Settled for "non-obstructing" (S59) |
| A diagnostic adjective on a finding | "Mild atherosclerotic calcification." (lung) | Settled |
| One hedged diagnosis over two sites | "Enlarged right lower paratracheal and right hilar lymph nodes, suspicious for nodal metastases." (lung) | Settled |
| A diagnosis denied over regions | "No evidence of distant metastatic disease in the chest or upper abdomen." (lung) | Settled (S93) |
| An abnormality described, not named | "The humeral head is positioned in a high-riding configuration with reduced acromiohumeral distance." | Open |
| A finding attributed to a cause | "Mild linear scarring …, likely sequela of prior pneumonia." | Open |
| An assessment resting on findings | "cT2a cN2a cM0, stage IIIA. T2a based on the 3.4 cm solid component." (lung) | Settled (S86, S97) |

### 5. Properties of the finding

| Pattern | Examples | Reading |
|---|---|---|
| Qualities as attribute values | "spiculated", "hypodense", "anechoic", "T2/FLAIR hyperintense", "moderate centrilobular emphysema, upper lobe predominant" | Settled (S101) |
| A subtype fixed by one value | "part-solid nodule", "solid pulmonary nodule" | Settled (S56) |
| A whole with its component | "with a 6 mm solid component" | Settled (S58) |
| Change from prior, as stated | "unchanged", "stable", "increased from 4.0 cm", "New small 6 mm liver lesion" | Settled (S101, S102); linking is in the notes |
| Acute, chronic, healed | "An acute-appearing … compression fracture." "Old … compression fracture, chronic in appearance." "Healed fractures." | Open |
| A negative that means "nothing acute" | "without fracture" (left shoulder radiograph, 2021-05-22), with a healed clavicle fracture on the later exams | Open |
| Normal for age | "Mild generalized volume loss appropriate for age." "The thymus is involuted, age-appropriate." | Open |
| Below the threshold of the abnormal call | "A few mildly prominent pericolic lymph nodes …, likely reactive." "A few borderline enlarged lymph nodes." | Open |
| A lesion's relation to its neighbors, denied | "Surrounded by lung parenchyma, with no pleural contact." "No mediastinal invasion." (lung) | Settled |
| A normal structure described | "The thymus is involuted." (lung) | Settled (S90, a proposal to the reviewer) |

### 6. Where, and what the sentence leaves to its context

| Pattern | Examples | Reading |
|---|---|---|
| A location finer than the finding's scope | "In the anterior segment of the right upper lobe." "In segment 6." | Settled (book: part-solid nodule) |
| Location from the section heading | "**Spleen:** No focal lesions." | Open |
| Side from the sentence before | "The right kidney measures 11.2 cm … Multiple small echogenic foci …" (US abdomen, 2022-02-08) | Open |
| Side from the exam | "clavicle" on a left shoulder radiograph | Open |
| Diffuse, with an emphasis | "Diffuse osteopenia, particularly in the thoracic spine." | Open |
| A part not assessed | "The tail is obscured by overlying bowel gas." | Open |
| "Visualized" | "The visualized upper abdomen …" | Settled: needs nothing (S100) |
| Context neither observed nor concluded | "In the setting of pneumonia." | Settled (book: pleural effusion) |
| A statement pointing back within the report | "Pericolonic inflammatory stranding as described above." An impression that restates a finding. | Open |
| A statement made only in the impression | "No abscess or perforation identified." "No evidence of obstruction." | Open |
| A negative qualified by the exam | "No pulmonary embolism identified (unenhanced study, limited evaluation)." "Within the limits of a non-dedicated study." (lung) | Open |

## Steps

1. **[drafted 2026-10-23]** The book's lead section: the basic pattern, its parts, and two examples.
   - **[done 2026-10-26]** At the owner's request, a document on the Observation itself, gathering what is decided about it: [`15-the-observation.md`](../next-gen-schema/15-the-observation.md).
2. **Reorganize the book by pattern.** This is Claude's reading of "everything else is a variation on this"; confirm it with the owner first. One section per pattern, in the order above. The current three report entries become worked reports whose parts are cited from the pattern sections.
3. **The report-fixture shape.** Bring `examples/*.report.jsonl` in line with S101 and S104: one attribute table instead of separate values and measurements, a certainty on each attribute and on the location, and a provenance record. Then update `tools/render_report.py` and its tests, and migrate the three fixtures.
4. **One pattern per turn with the owner,** in the order above. Settled patterns are written from their decisions. Open ones get the owner's reading first, recorded in the decision record.
5. **Definitions:** add only what each pattern's example needs to `graph/`, as in the plan of 19 October.
6. **Check, log, commit:** the checker gives 0 errors, the log and to-do list are updated, and each commit is asked for.

## Done means

Every pattern above is a section of the book with its examples, or the owner has dropped it. The open readings are decided or listed as open in the book, and the checker gives 0 errors.
