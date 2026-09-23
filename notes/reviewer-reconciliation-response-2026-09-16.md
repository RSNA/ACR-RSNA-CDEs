---
type: Review Record
title: Reviewer Reconciliation Response — Summary
description: Sanitized summary of the reviewer reply supplied on 16 September 2026, separating reported refactor behavior, intended semantics, open design questions, and implications for reconciliation.
tags: [review, next-gen-schema, reconciliation, anatomy, inheritance]
status: draft
generated: { by: "codex/gpt-6-astra", at: 2026-09-16 }
sources:
  - id: reply
    resource: Owner-supplied conversation, 2026-09-16
    title: Reviewer reply pasted by the owner; original message date not supplied
  - id: decisions
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: Owner working positions, including dispositions S53–S58
  - id: process
    resource: /docs/plans/2026-09-15-reconciliation-process.md
    title: Reconciliation process and current claim status
sanitization: The external participant is identified only as the reviewer. This is a paraphrase, not a verbatim transcript.
---

# Reviewer Reconciliation Response — Summary

The owner supplied this reply on 16 September; its original date is not given. Sections 1–4 summarize the reviewer, preserving her numbering. Section 5 is the assistant's integration assessment against the owner positions recorded through S58. Reported implementation is not independently verified by this note, and convergence is not recorded joint assent.

## 1. Anatomy

**1.1–1.3 — Native RadLex consumption.** The refactor now points directly to RadLex, consuming is-a, structure types, and other native relationships without interpreting or repairing them. Unexpected relationships are logged. She expects the anatomy corrections to become available in a later RadLex release; consuming the interim JSON as an overlay would require a design she can investigate if needed. Mapping predicates to authoring expectations is possible future work, not current behavior.

**1.4 — Anatomy without inventing a finding.** She reports that Finding, Diagnosis, DataElement, and Measurement can all bind to AnatomicLocation. She is experimenting with requiring an element's or measurement's anatomic scope to narrow the containing finding's scope. She recognizes exceptions: a descriptor relating the finding to a second structure, or a measurement relative to a remote landmark. These might change the narrowing rule or require a separately named anatomical relationship. She requests concrete examples and does not regard the rule as settled.

**1.5 — Gap tracking outside the ontology.** The refactor no longer models requests. Gaps would be logged, potentially using the corrected anatomy JSON in a decoupled build-time comparison report to identify corrections already available.

## 2. Apparent conflicts

**2.1 — Monotonic inheritance.** Her argument concerns FindingClass-to-FindingClass subtyping. Essential parent bindings should carry into subtypes; children may add or narrow, not cancel. This enforces shared clinical identity and reuse of the same DataElements, reducing near-duplicate elements and AI-assisted semantic drift. A parent must be defined carefully enough that its shared traits really apply. Her test cases are pulmonary-nodule composition variants and simple/complex renal cysts. She wants concrete counterexamples before adding defeasible inheritance, and an inventory of other proposed uses of subtyping: different desired behaviors may need different relationships.

**2.2 — Findings and diagnoses.** Diagnosis-to-Diagnosis taxonomy is reasonable but not explicitly implemented in this build. A shared ancestor spanning the labels is conceivable; she needs concrete examples of direct Diagnosis/FindingClass crossings. She would likely oppose automatic binding propagation across such a crossing. Her concern is a single subtype mechanism with unpredictable propagation rules, rather than opposition to every possible shared grouping.

**2.3 — Named subtypes and their defining element.** The parent element remains inherited. A necessary-and-sufficient defining value fixes the subtype and removes that element from the subtype's presented choices. This is presentation suppression, not deletion of the element from the definition. She identifies `ontology_map.html` as the clearest representation.

**2.4 — Assessment schemes.** AssessmentScheme is intentionally a stub. Modifiers can concern a different finding in the exam or the patient rather than the categorized finding. Her screening examples illustrate the subject problem; the examples are not independently validated here. An `INTERPRETED_FROM` relationship to finding elements alone may not express it. She has deferred design pending discussion, not rejected further development.

**2.5 — Local restrictions and exports.** There is a scoped route toward enforced narrowing, but choosing which uses are hard constraints is open and enforcement is not built. Generated JSON was produced automatically without her vetting; it should not be treated as her intentional serialization proposal.

## 3. Foundation improvements

- **Components:** interested in counts and component-of scope, especially descriptions whose meaning depends on the containing finding. Concrete examples are still needed; no exact edge/count contract is accepted here.
- **Local value subsets:** intends to exercise `narrow` and requests examples.
- **Selection cardinality:** single/multiple choice is currently an all-or-nothing experiment. She asks for a genuine case where the same element changes selection cardinality by use, and whether that instead indicates distinct elements.
- **Ordering and measurement methods:** broadly aligned, but Measurement is underspecified. Her example is a nodule diameter whose mean-versus-largest-axis method is unstated, with no explicit assessment context to resolve it.
- **Modality:** explicitly accepts omission as no information, not unrestricted applicability. Plans to remove a leftover element-level modality property and represent modality consistently through edges.
- **Multi-component measurements:** exploratory, without a settled design.
- **Consumption:** requests guidance from the owner's export/consumer work. Definition semantics were her alpha focus; existing generated JSON is not a reviewed contract.

## 4. What she asks to do next

Resolve the concrete loose ends above before expanding the remaining abstract questions. Clinical examples and explicit relationship domains are more useful now than another general inventory of possible features.

## 5. Integration assessment

Read this with the [current reconciliation process](../docs/plans/2026-09-15-reconciliation-process.md) and [decision record](../docs/next-gen-schema/10-decision-record-2026-09-02.md). Later owner dispositions supersede this snapshot where applicable.

| Topic | Consequence for the merge discussion |
|---|---|
| Interim anatomy | The source question is answered: she reports native-only consumption, whereas S53 requests the overlay now. Convey that interim requirement and agree its adapter, compound identifiers, predicate treatment, and later replacement with native identifiers. Waiting for a release is not already agreed. |
| Anatomy coverage | Replace the blanket request to add is-a/structure types with a comparison of needed tissue/structure coverage against the refactor and corrected overlay. Keep upstream content gaps separate from application traversal/authoring questions; both lists may live outside the ontology. |
| Inheritance | S55 already moves the owner to her approach. Confirm its FindingClass domain, which parent edges carry, and parent-change impact visibility. Do not reopen no-inheritance versus inheritance or generalize her argument to every relationship/type. |
| Defining values | S56 already accepts retaining the parent categorizing element and deriving subtypes from defining values. S46's either/or rule is historical. Confirm the report equivalence of an explicit composition value and a named subtype; hidden UI controls alone are not that test. |
| Finding/Diagnosis | S57 accepts separate taxonomies and proposes paired, related parent/grouping nodes. Put the paired pleural-effusion or renal-lesion example to her. Direct cross-label inheritance is no longer the owner's requested outcome. |
| Components | S58 accepts two edges and proposes a minimum count on the whole-requires-part edge, without a maximum absent a use case. Ask whether a component restricted to renal cyst is allowed in a complex renal cyst. Her interest in counts is not assent to this precise proposal. |
| Direct anatomy descriptions | Her descriptor-to-anatomy scope does not by itself demonstrate anatomy-to-descriptor authoring/discovery or an anatomy-only report (S43). Test kidney length without a FindingClass, separately from a measurement to a second anatomical landmark. This is an unresolved distinction, not a demonstrated defect. |
| Narrowing | Reclassify blanket advisory-versus-hard enforcement as an open choice per use. Start with one shared element's permitted subset (S42) and separately examine anatomy refinement with a second-structure exception. |
| Modality | Written positions now align on omission (S47). Check that an edge-only representation preserves all three meanings in S45, especially intrinsic descriptor limits; removing a property need not remove the meaning. |
| Measurement method | Work her unstated-diameter example against optional, unspecified-by-default method (S39). Do not infer a method from an assessment that the report never states. Broad alignment is not yet a precise shared contract. |
| Deferred design | Assessment subjects, cardinality overrides, and compound measurements need small examples before mechanisms. Her stubs/experiments are not rejections of the owner's proposals. |
| Export/source choice | Distinguish reviewer intent, current generated artifacts, and the future agreed consumer contract. Keep the one-authored-source decision open; choose meaning before adapters and export parity checks. Do not repair unvetted output as though it were the intended design. |

No model changes or new joint decisions follow from this summary alone. The owner-led, one-claim-at-a-time disposition process remains in force.

**Concurrent owner update:** S59 was recorded while this note was being prepared. The owner also accepts the reviewer's exclusion of presence-only elements, broadening it to associated/component findings and group counts. That topic was not substantively revisited in the pasted reply; use S59 rather than the historical S35 soft-smell alternative when continuing the reconciliation.
