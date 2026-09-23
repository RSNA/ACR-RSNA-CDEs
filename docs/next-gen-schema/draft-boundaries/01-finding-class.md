# FindingClass

## Definition

A discrete observable entity. What a radiologist reports seeing in an image: a
factual description of the image, and not a conclusion drawn from what they see.

## Admission

Given the images and nothing else, a reader can state that the candidate is
physically present or absent. A candidate derived from more than one discrete 
observable entity or needing an arbiter outside the images fails, and
the fail path is Diagnosis.

A FindingClass as a discrete observable in an image is also expected to express
where it is. It carries an anatomic scope, or inherits one from a subtype parent, 
or is reached only through a component edge and takes its location from the 
whole that contains it. A candidate with none of those three describes a shape 
without saying where it occurs, which makes it an authoring topic rather than a 
FindingClass. It does not need to belong to one of the optional authoring patterns. 
Something reportable and placeless would point at a node type the model does not 
have yet.

## Identity

A separate FindingClass is warranted when something in the model distinguishes it from
its siblings: a defining element value, a different scope, a required component,
or elements the siblings do not carry. Where the only difference is the label,
the distinction belongs on the parent as a value of an element.

Subtypes partition their parent on exactly one axis. If a second axis is in
play, that axis becomes an element instead of more subtypes. Atelectasis carries
morphology and mechanism as independent elements because those axes can co-occur;
neither partitions the other.

Size alone is not expected to decide FindingClass membership, but the defining 
threshold may be recorded as a measurement boundary (on the nodule and mass 
pair, a nodule by definition is up to 3cm and a mass starts at 3cm for the 
organ where the evidence for that number sits). 

## Carries

- Scope, stating the congruence rule: identity/subsumption for `specific`, native
  explicitly authored refinement semantics when needed; the scope kind itself 
  does not choose a RadLex predicate or traversal; the edge also records how
  binding the location claim is (required, expected, or unconstrained)
- Scope refinement, represented by an `AnatomicRefinementRule` that keeps the
  starting scope, eligible native RadLex targets, exact permitted native predicates,
  and traversal behavior independent. Eligible targets may be authored as exact
  native RIDs and/or defined by a native taxonomy target set.
- Elements. Presence and interval change are expected to reach almost all if not 
  all FindingClasses. Sidedness is not a DataElement. It is carried by the resolved
  native RadLex anatomy when the native ontology provides a sided location. Gaps 
  are expected to be addressed directly in the anatomy substrate (Radlex). An 
  independent project is already keeping track of those needs.
- Measurements. A measurement carries its own method, so a FindingClass applies 
  one and adds nothing to it. The measurement scope is expected to align with the 
  FindingClass location or below it, which is what stops a kidney method being 
  attached to a lung finding. While a generic length may be valid and sufficient 
  in some cases, if applied to both kidney and lung when each takes a different 
  method and landmarks is not good design.
- A subtype parent, with strict inheritance. A subtype carries every element and
  every edge the parent declares. It can add elements of its own, and it can
  narrow the values of an inherited element. It cannot drop an inherited element.
- Components, in either of two directions. The whole must have this part, which
  is how a part-solid nodule has a solid component by definition. Or this part
  occurs only in that whole, which is how a 'mural nodule' (provisional name) 
  occurs only in a complex cyst while the cyst does not have one by definition.
- A fixed element value as a constraint, where that value is a defining 
  condition of the FindingClass subtype.
- Assessment schemes, the modalities the finding is seen on, and its subspecialty
- Common co-occurrence with another finding, symmetric and stored once, asserts 
  nothing about cause or sequence
- Incoming manifestation and cause edges from diagnoses

The edge that applies an element can carry two restrictions of its own: a narrowed
subset of that element's values, and a subset of the modalities the class is seen
on, when applicable. Narrowing never reduces an element to a single value. An 
element every user answers the same way records no observation and restates the 
FindingClass definition, so the rule sends it to the other mechanism: state the 
value as a defining constrained condition on its own edge, which takes the 
question away from the author instead of asking it and dictating the answer.

## Disqualifiers

- Reached only through additional evidence from outside the images. Diagnosis.
- Assigned by applying a published scheme to findings. You don't see LR3 in an 
  image. AssessmentScheme.
- Placeless: no scope of its own, no scope from a parent, and no containing whole.
- A node asserted only in the negative, so that a grouping like no renal 
  abnormality has something to point at. Not admitted today, and marked 
  unresolved instead of rejected. Two things need settling first: one negative 
  node per organ has to scale, and remainder negation needs a scope over what 
  was examined.

## Undecided

- Counting lesions, and attaching an attribute to one of several. A count says 
  how many and not which ones. Multiple instances that carry little meaning may
  not be adequate.
- Negating a category, and negating the remainder. Negating a named finding
  already works, with presence set to absent on the finding itself.
- A bilateral finding as one instance or as two.

These are one problem in three forms. A named finding is fully describable and
fully negatable. What has no representation is which instance the statement is
about, and all three items turn on that.
