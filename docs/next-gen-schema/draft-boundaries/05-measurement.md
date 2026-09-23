# Measurement

## Definition

A quantitative attribute carrying its own method and units.

## Admission

The candidate's answer is a quantity on a scale, with units, taken by a stated
method.

A numbered scale whose numbers are labels fails this test and is a value list
instead. The distance between one assessment category and the next is undefined,
and arithmetic over them means nothing.

## Identity

A measurement is its method. Mean diameter measured on lung windows by one
convention is a different measurement from the same quantity taken any other way,
and a numeric range cannot say so. That is why a quantitative attribute is its
own node and not an element carrying a range.

There is no generic parent and no subtype hierarchy among measurements. A parent
carrying no method would carry no content, and a parent carrying several methods
would not say which one applied. An organ needing a length gets its own
measurement with its own method, and quantity kind already groups every length
for anyone wanting the set.

## Carries

- Quantity kind, permitted units, and the method
- Scope, where the method holds at one anatomy only. Greatest pole-to-pole length
  is a kidney method, so that measurement is scoped to the kidney. Greatest
  diameter on a single plane holds anywhere, so it is unscoped and reused freely.
- Components, relating a composite measurement to its parts
- Derivation, relating a computed measurement to the measurements it was computed
  from

A measurement describing a normal structure carries a scope and no owning
finding. Hanging elements off anatomy nodes would reach the same result and was
refused, because it makes the descriptor set of a structure depend on a concept
the model does not govern.

## Disqualifiers

- The answers are enumerated and their members are labels. DataElement.
- A threshold on it decides class membership. A lesion followed over time would
  change class silently with no author present.
- It is computed from another encoding of the same criterion. Two conventions
  produce different numbers from the same image, and a consumer reading one as
  the other is wrong by a management threshold. Both are carried and neither is
  derived.

## Undecided

- A measurement defined against a landmark in another anatomic context. One
  stenosis convention divides the residual lumen at the narrowing by the diameter
  of a normal segment further along the vessel. The scope mechanism assumes a
  measurement belongs at one place, and a landmark reference is a second place in
  a different role. Expressing it needs a new edge, because a second scope would
  read as the measurement being taken at both. The authoring check on scope
  agreement assumes one scope is the whole story and would need revisiting.
- Two encodings of one criterion, with nothing relating them. A class carrying
  both an ordinal band and a percentage carries both and relates neither.
