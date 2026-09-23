# Diagnosis

## Definition

What a radiologist concludes from what they see. An interpretation of the
findings, and not a physical description of the image.

## Admission

The candidate is arrived at, and not seen. A reader reaches it by putting
findings together, by reading a finding against clinical context, or by taking
evidence from outside the images, and two readers looking at the same image can
reach different answers without either of them seeing anything different.

A finding is what they objectively see. A diagnosis is what they made of what they saw 
with or without external information.

## Identity

One node per clinical entity, independent of how many findings reach it.

A diagnosis is never a subtype of a finding. Where a diagnosis cannot occur
without a finding, the manifestation edge carries obligate typicality instead.
Empyema without effusion is not a meaningful sentence, and empyema is still a
conclusion while an effusion is still a discrete finding. Subtyping across the 
two would collapse the distinction the node types exist to draw.

A term passing both this admission test and the FindingClass test is expected to 
produce two nodes, joined by a manifestation edge. The proposed collision rule 
(`00-purpose-and-method.md`) is expected to cover this (may need adjustment
on clinically grounded boundaries).

## Carries

- Scope: the anatomic seat of the disease. The scope does not constrain where the
  manifestations sit, and nothing requires the two to agree. Pyelonephritis is
  scoped to the kidney and manifests as perinephric stranding, which is in the
  perirenal space. Widening a diagnosis scope to cover everything the disease can
  produce would scope lung cancer to the whole body and say nothing.
- Manifestation edges to finding classes. Each carries typicality, reading forward
  as how often the diagnosis shows that finding, and specificity, reading backward
  as how much seeing that finding narrows the differential. The relationship itself
  is evidential; assertion-level metadata does not repeat that predicate semantics.
- Cause edges to findings and to other diagnoses, carrying typicality. Causal and
  evidential edges stay separate: pneumonia does not show itself as a pleural
  effusion, it produces one. Merging the two lets an author assert production by
  writing evidence. More nuance may be needed.
- Etiology, pointing at a deliberately coarse kind of cause, so causal edges have
  somewhere to land without starting a causal taxonomy.
- DataElements: presence is expected to differentiate a report that eliminates
  a possible diagnosis versus points at a possible diagnosis.
- Assessment schemes related to the diagnosis itself. Assumed that may be same 
  or separate from FindingClasses, needs further examples worked out.
- Co-occurrence with another diagnosis that asserts nothing about cause or sequence
- Progression to another diagnosis. The current graph uses `MAY_PROGRESS_TO` for
  parapneumonic effusion progressing to empyema. The edge records the authored
  progression relationship between the two diagnoses without making either a
  subtype of the other or asserting that they are the same clinical entity.
  Temporal semantics beyond that relationship remain underspecified and may need
  further clinically grounded examples.
## Disqualifiers

- Asserted from the images with no outside arbiter. FindingClass.
- Modelled as a subtype of a finding.
- Pointing at both a finding class and one of that class's ancestors. The subtype
  inherits the ancestor's edge and would carry two claims at once, with nothing
  saying which one applies where their strengths differ. Point at the level where
  the claim holds: all the subtypes, or the parent, and not both.
- Reaching a finding through co-occurrence. Manifestation and cause are the two
  edges that run between a diagnosis and a finding, and using co-occurrence there
  declines to say which of them is meant.
- A management action or a follow-up interval.

## Undecided

- A conjunction of findings supporting a diagnosis more strongly than any one of
  them. Every edge is binary. Specificity grades each finding alone, and nothing
  says the combination is stronger than its parts.
- Specificity itself, which is unvalidated and may be over-engineering.
- Certainty and hedging. Compatible with, concerning for, and cannot exclude are
  all equally unrepresentable.
- Progression that preserves identity. The distinction between a diagnosis
  evolving into a later state and a second diagnosis is real, and it cannot be
  expressed without time. Progression pairs are also characteristically disjoint,
  so the edge misfires when read atemporally.
