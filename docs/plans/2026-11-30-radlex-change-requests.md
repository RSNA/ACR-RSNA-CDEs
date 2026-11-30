# Plan: RadLex change requests as ROBOT templates

**Written:** 2026-11-30 by Claude, at the owner's direction. **Status:** in progress. **Commits and pull requests:** the owner approves each one, and the owner opens the pull requests on RadLex.

## Goal

Every anatomic structure and relationship the CDE work needs and RadLex lacks goes to RadLex as a change request (S111, S120, S121): never a local node or a CDE connection. The owner wants them written in the form the RadLex repository takes, so that each becomes a pull request on [RSNA/RadLex](https://github.com/RSNA/RadLex).

## How RadLex takes changes

From the repository's `docs/CONTRIBUTING.md` and its first template, `templates/anatomic-locations/`, on `main` at 852cee4 (RadLex 4.4):

- Every change is a pull request with one logical change, a filled-in pull request template (summary, motivation with sources, affected classes by RID and label), and a ROBOT diff. The ROBOT integrity checks must pass, and an editor who is not the author approves.
- Bulk additions are written as a [ROBOT template](https://robot.obolibrary.org/template): a TSV whose first row names the columns and whose second row gives the ROBOT template strings, kept under `templates/<topic>/` with a README saying what it adds, what it leaves out, what is open, and the exact `robot template` and `robot merge` commands that applied it.
- A new class has an IRI `http://www.radlex.org/RID/RIDnnnnn` with the same `RID:RadLexID`, an English `rdfs:label`, a parent by `rdfs:subClassOf`, a definition (`obo:IAO_0000115`) with `RID:Source`, synonyms as `oboInOwl:hasExactSynonym`, and `RID:Radlex_version_of_class_change` such as `4.5 new`. Ranges of RIDs for contributors are not yet set (a to-do in the guide); 4.4 used RID51000 to RID51966.
- Relationships between anatomic classes are `rdfs:subClassOf` restrictions on `RID:Part_Of` and `RID:Contained_In` (with is-a), as drafted in RadLex issue #15 for the Anatomic Locations work, which the owner is uploading. A relationship row in a template is `SC RID:Part_Of some %`.
- Corrections to existing classes found in the Anatomic Locations review are collected in RadLex issue #61.

## Steps

1. **[done 2026-11-30]** Read the RadLex contribution rules and template format (above).
2. **[in progress]** **Check every candidate against RadLex 4.4,** not the older local copy: 4.4 added 963 anatomy classes, and the lung staging demonstration marked as new several structures RadLex already has. Each candidate gets its RID or its absence, its current is-a parents, and its current part-of and contained-in links. The check is a script over the 4.4 OWL file, kept in the scratchpad.
3. **Sort the requests into pull requests,** one logical change each: new classes; new relationships on existing classes; corrections to existing relationships; and the anatomy zones of partly imaged regions (S108, S122), which wait on that list.
4. **Write each as a ROBOT template with its README,** in RadLex's layout, with a draft of its pull request description. Where they are drafted (this repository, or a branch of the RadLex repository) is the owner's call.
5. **Ask the owner about the kidney-pole bridges** in [the anatomy gaps log](../next-gen-schema/04-anatomy-gaps.md).
6. **Bring the anatomy gaps log in line:** each request with its RadLex status, and corrections to entries that 4.4 has overtaken.
7. **Check, log, commit:** the checker gives 0 errors, the log is updated, and each commit is asked for.

## The candidates

From the reviewer response plan (step 5), the anatomy gaps log, and the provisional anatomy of the lung staging demonstration. Status is against RadLex 4.4.

| Candidate | RadLex 4.4 | Request |
|---|---|---|
| Lung parenchyma part of lung | `RID35739` lung parenchyma exists, is-a parenchyma, part of nothing | Add `Part_Of` `RID1301` lung |
| Pulmonary hilum part of lung | `RID34566` exists, is-a hilum, part of nothing | Add `Part_Of` lung (to confirm the right whole) |
| The aorta as an artery | `RID480` aorta is-a systemic arterial trunk, under organ segment; not under `RID478` artery | To work out: whether an arterial trunk should fall under artery |
| Vertebral body part of the vertebra (S127) | `RID7743` part of `RID7741` spine | Change to part of the vertebra |
| Bone marrow part of bone (S127) | `RID38594` is-a zone of bone organ, part of nothing | Add `Part_Of` `RID13197` bone organ |
| The chest lymph nodes and spaces the demonstration marks new | Several exist: aortopulmonary window `RID1444`, superior mediastinum `RID28742`, pulmonary ligament and its sides `RID33197` to `RID33199`, chest wall `RID2468`, parasternal lymph node `RID1518`, right axillary lymph node `RID51442`, upper paratracheal lymph node and its sides `RID1465`, `RID1467`, `RID1469` | Check one by one; request only what is missing |
| The rest of the anatomy gaps log | Not yet checked against 4.4 | Check one by one |
