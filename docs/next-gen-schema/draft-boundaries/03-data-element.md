# DataElement

## Definition

A named attribute with a closed list of permitted answers.

## Admission

Substitute each permitted value in turn. Every substitution has to leave the
subject the same thing. A substitution that changes which class is being
described points at a subtype axis instead, and the class and value table decides
that case.

## Three rejection tests

Any one of these rejects the candidate.

**Independent negation.** The candidate would be negated as a standalone sentence
in a report. A reader writing that there is no mural nodule is negating a
finding.

**Underspecification.** Left unanswered, the subject stays true and becomes less
specific. A candidate that leaves the existence of something in doubt when
unanswered is a finding.

**Attribute bearing.** The candidate takes attributes or a measurement of its
own. A mural nodule has size and enhancement. Enhancement has neither.

Independent negation is already an authoring check under another name: an element
whose only values are present and absent is a finding wearing an element's
clothes, and what it asserts belongs in the graph as a finding or a diagnosis.

Attribute bearing is the addition, and it is what keeps absent legal as a value.
Absent answering a property of a finding already asserted is an ordinary value.
Absent deciding that a separately reportable finding exists is a negated finding.

## Identity

Single-select and multi-select are declared on the element itself. A single-select
element is declared functional, meaning one filler at most. Cardinality is
intrinsic to the element and is not set at the point of use, because no case in
the corpus shows one element behaving as single-select on one finding and
multi-select on another. Disjoint values alone do not make an element
single-select, since nothing about disjointness stops two different fillers.

Two elements do not carry identical value sets. Repeated labels across elements
are normal, because the element sets the context the label is read in: solid
means the nodule obscures the parenchyma under attenuation, and means soft tissue
under composition. Thyroid margin and pulmonary margin share a name and share no
values, because the interface they describe is different in each organ. A full
set match leaves nothing to set the context, so the two elements ask one question
under two names.

A shared element is never forced onto a class it does not suit. Making one
element fit every class that reaches for it means widening it, and a single
margin element stretched across three societies lets a tendon lesion be reported
as having extra-thyroidal extension. Published elements do not move to
accommodate new findings.

Authoring patterns are optional authoring guidance, not ontology content. They
list broad topics an author may consider for a kind of finding, but name no
DataElement and insert nothing into a FindingClass, graph, or OWL. An author may
use a pattern, compose authoring considerations where `applies_with` is declared,
or use no pattern when none fits. The author then decides whether an existing
element genuinely fits or a new one is needed. Reuse is never forced.

## Carries

- Values, each owned by this element alone
- Rank, carried on the edge to each value, and present on every value of the
  element or on none of them. Partial ranking is worse than none, because a
  consumer cannot tell an unranked value from one someone forgot to rank.
- Scope, where the element's meaning holds at one anatomy only. A class applying
  it sits at that location or below it.
- The modalities the element is seen on

The edge that applies an element to a class or a diagnosis carries two
restrictions: a narrowed subset of the element's values, and a subset of its
modalities. Narrowing is advisory in the alpha, emitted as an annotation and an
authoring check and not as an axiom. A narrow list names an element the class
actually carries, and never reduces that element to a single value.

## Disqualifiers

- The only values are present and absent. What is being asserted belongs in the
  graph as a finding or a diagnosis, and its presence is then carried by the
  presence element that every finding already has.
- The answer is a quantity taken by a method. Measurement.
- Some values change which class is being described. Subtype axis.
- Its value set duplicates an existing element's.
- Every user answers it the same way. That restates the class definition and
  belongs in the definition.

## Undecided

- Narrowing is advisory by default. Probe `B3_RibFractureWithChronicAcuity`
  already demonstrates the hard form as an `owl:allValuesFrom` restriction in the
  probes file. Promoting an individual narrow requires an explicit per-narrow
  hard/soft flag plus generator support for flagged cases; the authoring model does
  not yet carry that flag.
- One element shared across classes and narrowed at each point of use, in place of
  separate elements carrying repeated value labels.
