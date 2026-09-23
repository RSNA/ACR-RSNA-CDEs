# AnatomicLocation

## Definition

A CDE model role for a native RadLex anatomical concept: organ, space, region,
structure, or other concept within the RadLex `RID3` (`anatomical entity`)
taxonomy branch.

## Admission

A concept may occupy the `AnatomicLocation` role only when it is a native RadLex
RID in the configured source and is `RID3` itself or a native
`rdfs:subClassOf` descendant of `RID3`.

Anatomy is not authored in the CDE layer. If the configured RadLex release does
not supply a needed concept or relationship, that absence remains visible. The
CDE model does not add a replacement anatomy concept or relationship.

## Identity

The concept keeps its RadLex identity and IRI. For example, brain is
`RID6434` / `http://www.radlex.org/RID/RID6434`. `AnatomicLocation` identifies
its role in the CDE graph; it does not create a second CDE anatomy identity.

The native RadLex source is indexed in full. The canonical definition graph
materializes an `AnatomicLocation` node only for a native RID explicitly
referenced by a CDE definition. Full native taxonomy, anatomy-to-anatomy
relationships, and RadLex object-property metadata remain in the RadLex-derived
index and configured RadLex ontology.

## Carries

The graph representation may expose source metadata such as preferred label,
definition, synonyms, source release, and terminology binding. Those values come
from RadLex and do not create CDE-owned anatomy facts.

When consumers use anatomy-to-anatomy context from the RadLex-derived index,
those facts retain their native identity. `rdfs:subClassOf` remains the RadLex
taxonomy relation, and every RadLex object property remains its exact native IRI.
Property hierarchy, inverse, domain, range, and OWL-characteristic declarations
remain source metadata rather than being converted into CDE semantics.

## Scope

`SCOPED_TO` points directly to a native RadLex RID. Its `kind` records an authored
scope category such as `specific`, `region`, or `class`. The kind does not choose
a RadLex predicate, expand a property hierarchy, or imply recursive traversal.

The model does not author a separate `IN_REGION` edge. Native RadLex relationships
remain available to consumers as distinct source facts.

## Refinement

A finding may attach an `AnatomicRefinementRule`. The rule separates four
independent controls:

1. the existing scope entry being narrowed;
2. zero or more exact native RadLex predicates;
3. eligible target concepts, expressed as exact RIDs and/or a taxonomy-defined set;
4. explicit traversal behavior when traversal is required.

Predicate selection does not define the target set. Target-set selection does not
define a predicate. A permitted predicate does not imply recursive traversal. A
RadLex `rdfs:subPropertyOf` declaration does not make predicates interchangeable
for application behavior. Multiple permitted predicates remain distinct.

For pulmonary nodule, the base scope is lung (`RID1301`). The current refinement
rule uses `RID34694` (lobe of lung) as a taxonomy root, excludes that root itself,
and includes its seven native descendants. It deliberately authors no native
predicate or traversal behavior because those seven targets do not all share one
direct native relationship back to lung.

## Sidedness

Sidedness is represented through native RadLex anatomy rather than through a CDE
DataElement. When the resolved location is a sided native concept, that concept
carries the side. A more specific native location may also preserve sided context
through native RadLex relationships.

The CDE layer does not create substitute left/right anatomy, add a fallback side
attribute, or author relationships to repair a gap in the configured RadLex
release. If the required sided anatomy is not currently available, the limitation
remains visible as an upstream anatomy limitation.

A pre-coordinated RadLex location remains one concept. If scope points at left
lung, the CDE anatomy reference is that native left-lung RID; the anatomy layer
does not decompose it into structure plus side.

## Disqualifiers

- A locally minted anatomy concept standing in for a RadLex concept.
- A CDE proxy predicate standing in for a native RadLex anatomy predicate.
- A locally authored relationship intended to repair a missing RadLex path.
- A refinement rule that references a non-existent native RadLex concept or predicate.
- Predicate substitution based only on `rdfs:subPropertyOf`.
- Recursive traversal that was not explicitly authored.
- A locally invented relationship used to force a target set into a predicate pattern.

## Undecided

- Whether bilateral involvement should be represented as one finding instance or
  multiple finding instances. Native sided anatomy identifies locations but does
  not by itself settle instance identity or plurality.
- Whether consumers need a separate decomposition layer for pre-coordinated
  anatomy concepts. The current anatomy model preserves the source concept as
  supplied.
