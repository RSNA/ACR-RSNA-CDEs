# Meeting agenda: the review of the lung staging demonstration

**2026-11-17.** Her analysis predates everything below. Numbers point into [the decision record](../next-gen-schema/10-decision-record-2026-09-02.md). "Proposal" marks Claude's reading, not yet the owner's.

## 1. News for her

**Since her draft**
- Certainty sits on each attribute and the location, not the Observation (S104). It has five values: certain yes, near-certain yes, certain no, near-certain no, everything else (S107).
- Every absence is relative to the exam's modality. "No definite X" means near-certain no (S104).
- One basic Observation pattern underlies every statement (S101); see [the Observation](../next-gen-schema/15-the-observation.md).
- "Visualized upper abdomen unremarkable": upper abdominal abnormality, absent (S100).

**Agreed with her**
- Contact and invasion are connections (S105). Invades is under contacts. Compresses is under contacts and mass effect. "Acts on" becomes "exerts mass effect on", which is the same as displaces (S113, S114).
- No anatomy description class. A structure takes descriptors directly (S106).
- The nodule and mass parent is scoped to lung alone (S110).
- RadLex owns anatomy and its relations. Every gap becomes a change request (S111, S120).
- "Diffuse" is a distribution value; "numerous" is a count category (S115).
- A bare "moderate" is generic severity, not the Fleischner grade (S126).

**Different from her**
- No local anatomy nodes, even while a RadLex request waits (S121).
- "Pleura-based pulmonary nodule" is a true subtype. "Subpleural" is not a location (S112).
- An air-fluid level is not a value; it means both air and fluid. The element becomes "hollow lesion contents" (S116). Likewise "hollow lesion wall", plus septa (S117).
- No modality list on the size families (S118).
- Groupings: covered findings are subtypes, with multiple inheritance. No "covers" connection (S123, S124).
- A structure-type scope admits parts of a bone too, so it is not her class scope (S127).
- Keep the multiple-tumor marker "(m)". Reports don't write the staging prefix (S128).
- Her synonym-based identifications are not settled (S109).

## 2. To work out together

1. Certainty on location, severity, size. Where "likely" falls.
2. Her certainty element on the finding-to-diagnosis link versus ours on attributes.
3. Does "obligate" need a modality? (Owner unsure.)
4. The full set of connection types. Is obstruction a connection or a finding? Can a connection define a subtype?
5. RadLex change requests: who files them, and the list.
6. Anatomy zones for partly imaged regions (S108, S122).
7. The lung parent's name; whether cysts and bullae sit under it.
8. Hollow lesions: a class to bind to? Several contents at once? Septum as a component?
9. Which measurements are modality-specific; other measurement families.
10. What "normal", "unremarkable", "unchanged" each say (S125).

## 3. Her recommendations not yet answered

- One solid component class for both part-solid lesions
- Composition and margin on the nodule and mass, not the parent
- Group classes, count category, group distribution, "predominant" marker
- Size family names; recommended method on the binding
- Measurement hierarchy with intermediate parents
- Lymphadenopathy parent; lymph node metastasis connected once
- Pulmonary metastasis connected to each lesion kind and group
- "May cause" with frequency instead of "may metastasize to"
- Staging schemes: modifier test, "derived from", Lung-RADS on the exam, likelihood edges
- Background findings: emphysema, arterial and coronary calcification scopes
