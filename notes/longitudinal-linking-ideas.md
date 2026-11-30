---
type: Working Notes
title: Longitudinal Linking - Ideas
description: A place to collect ideas for connecting the referents of assertions across a patient's reports over time, kept apart from representing the assertions of a single report (decision record S102). Not a plan.
tags: [next-gen-schema, longitudinal, problem-list, observations]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-opus-5.5"], at: 2026-10-23 }
sources:
  - id: decision
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: S102 keeps single-report assertions and longitudinal linking apart; S101 is the observation they link
  - id: sample
    resource: https://github.com/openimagingdata/imaging-problem-list/tree/dev/sample_data/example2
    title: imaging-problem-list sample data, example2 (dev branch) - ten reports for one patient, their extracted findings, the patient-level problem list, and the extraction spreadsheet
---

# Longitudinal Linking - Ideas

**What this is.** A place to collect ideas, not a plan. The owner decided on 23 October 2026 that representing the assertions of a single report comes first, and that connecting their referents across time is kept apart (S102). A report's own statement of change ("stable", "increased from 4.0 cm", "new") is a single-report assertion, recorded as the change-from-prior attribute of its Observation (S101). What belongs here is connecting that Observation to the earlier one it is about.

Unless marked as the owner's, everything below is Claude's, from a sentence-by-sentence comparison on 23 October 2026 of the example2 sample. The sample has ten reports for one patient (MRN0000001), the findings extracted from each, the patient-level problem list built from them (`MRN0000001_ipl.json`), and the extraction spreadsheet.

## How the sample problem list links findings

The problem list groups Observations across exams by two things: the finding code and the coded location. Each problem is one finding type at one location, with the Observations from every exam that match both.

## What that shows

1. **One lesion split by location precision.** The 6 mm liver lesion is located at "posterior inferior area of posterior segment of right lobe of liver" in November 2022 and at "liver" in January 2023. That makes two problems for one lesion.
2. **Two lesions merged.** The 1.6 cm liver lesion of October 2025 joins the problem "hepatic lesion @ liver", which also holds the earlier lesion and the earlier absences. The reports themselves mark identity: "The previously noted 6 mm hypodense lesion in segment 6 is again seen and unchanged", "New small 6 mm liver lesion".
3. **A remainder negation read as a plain absence.** "No other focal lesion" (November 2022) is recorded as hepatic lesion, absent, at the liver, in the same exam that records the 6 mm lesion present at the same organ. Single-report representation has to carry the exception. Linking then must not read the absence as the lesion's resolution.
4. **Apparent contradictions across exams:**
   - **Gallstones:** absent on CT in August 2021 ("no wall thickening or calcified stones"), present on every exam from February 2022, and absent in October 2025 ("Gallbladder is unremarkable").
   - **Prostate:** enlarged in November 2022 ("mildly enlarged, estimated at 35 grams"), within normal limits in January 2023.
   - **Left clavicle:** fracture absent on the left shoulder radiograph of May 2021 ("without fracture or lytic lesion"), and an old healed fracture on every later exam. That negative most likely meant no acute fracture, which is a single-report reading.
5. **A finding's own properties change over time.** The T9 compression fracture is "acute-appearing" in June 2021, then "old" and "chronic/healed". The sigmoid diverticulosis is "increased from mild" to moderate. The ascending aorta grows from 4.0 to 4.2 to 4.3 cm.
6. **One finding at several granularities.** Osteopenia is placed at the thorax, the thoracic vertebral column, and the abdomen on different exams, so it is three problems.
7. **References to prior exams by date in the text.** For example, "increased from 1.5 cm on ultrasound (February 2007)". In this sample those dates do not match the exam dates: the spreadsheet dates the exams 2006 to 2010 and the JSON files 2021 to 2025, and one report (November 2022) cites "September 2007" in its findings and "September 2022" in its impression.

## Ideas to work later

- **An explicit link** between two Observations of one referent on different exams. The longitudinal record holds the link; neither Observation does.
- **Two kinds of evidence for a link.** The report's own words ("previously noted", "again seen", "new", "stable", a comparison by date) are one kind. Inference from matching finding, location, and size is the other.
- **A link carries its own provenance,** as an Observation does (S101): who or what made it, when, and whether a radiologist reviewed it.
- **A problem is a chain of linked Observations of one referent, not a bucket of finding type plus location.** Location precision then cannot split a lesion, and a new lesion cannot join an old one's problem.
