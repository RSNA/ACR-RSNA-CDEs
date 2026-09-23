# Purpose and Method

## What this set is for

Each file defines one node type well enough to decide, at authoring time, if a
candidate concept belongs to it. The last file handles the cases where a
candidate could be argued into two types, and proposes what decides.

The set does not restate the graph. Counts, edge signatures, and property tables
are generated from the build, and duplicating them here would put a second copy
in circulation that goes stale on the next release.

## How each file is laid out

Every node type file uses the same six sections.

| Section | Answers |
|---|---|
| Definition | What this node type is, in one sentence |
| Admission | The test a candidate passes to be this node type |
| Identity | When one node, and when two |
| Carries | What the node holds, and what its edges hold |
| Disqualifiers | What removes a candidate, and where it goes instead |
| Undecided | Questions this file does not answer |

## Status markers

Claims in this set carry one of three markers.

| Marker | Meaning |
|---|---|
| Applied | The mechanism is in the model and in use. This is not agreement from anyone outside this work. |
| Recommended | Authored here, pending review |
| Undecided | Open, stated and unanswered |

## Slots every node type carries

These are the same on all eleven node types, so they are stated once here. Each
node type file lists what is particular to it.

**Identity slots.** An id, a preferred label, and a definition.

**A version block,** so the node can change without its id changing.

**Bindings.** A binding links the node to a concept in an external terminology.
A node may hold several. Each binding records the terminology it points at, the
code, the label that terminology gives the code, the match strength, and the
release the binding was resolved against. Storing the source's own label lets a
re-import detect that an upstream concept was relabelled underneath us. Bindings
are not ranked as primary or secondary.

**RadLex composition.** When a CDE concept is not represented by one exact RadLex
concept but can be expressed from existing RadLex concepts, `radlex_composition`
records a base concept and any modifiers. This is compositional terminology
metadata, not a classification of the CDE concept and not a fallback terminology
workflow.

**Synonyms.** Alternative labels for the node, imported from a terminology. One
category of source term is excluded: terms a source marks as discouraged are
imported into a separate field, never as synonyms, and are left out of duplicate
detection. In RadLex, unsanctioned term, acronym and misspelling are all
subproperties of synonym, so a search that treats every synonym alike can match
nodule to mass through a term RadLex itself rejects.

**Edge identity.** Every edge in the canonical definition graph is CDE-authored
and carries its own id and version block, so a relationship can change or be
retired without either endpoint changing. Native RadLex anatomy relations are
not copied into that graph; they remain source facts in the RadLex-derived index
and configured RadLex ontology.

## Proposed cross-cutting rules

Five rules that hold across every node type. A node type file settles most cases
on its own. These are proposed as what to reach for when a candidate passes two admission
tests, or when the question is where a statement belongs instead of what it is.

### Subject rule (Recommended)

Every node makes a statement, and the subject of that statement is part of what
the node is. Two candidates with different subjects are different node types,
even under the same label.

An assessment category is the clearest case. A lung screening scheme codes the
exam, using the most suspicious nodule to pick the code. The nodule is the
subject of a finding. The exam is the subject of the category. Putting the
category on the nodule makes a statement about the study look like an attribute
of a lesion.

The subject rule has a counterpart one level down, in what the model does not yet
carry. A named finding is fully describable: it takes its attributes, its
measurements and its scope, and it is negated by setting presence to absent. 
The subject of the statement made about the finding has some undefined representation, 
meaning which instance or instances are being described. If a count exists for 
focal lesions and says how many, the mechanism to resolve against which 
ones is not fully worked out, so an attribute cannot yet be attached to one member 
of several. Negating a whole category, negating the remainder, and deciding
if a bilateral finding is one instance or two are also open questions all related
to the same missing piece.

### Collision rule (Recommended)

Some terms name both an observation and a conclusion. Emphysema is a pattern read
off the images, and it is also a condition attributed to the patient. A fracture
is a conclusion; the anatomic discontinuity is what was seen.

When one term passes the admission test for two node types, the proposed path is
to author two nodes and join them with an edge. Do not author one node and let 
it behave as a finding in some contexts and a diagnosis in others. An object 
whose meaning depends on where it is used, violates the model, and separating 
findings from diagnoses was adopted to address exactly that blurred line.

A shared label between two nodes is not an automatic violation, context matters.

### Binding rule (Applied)

A class whose name carries what could also be interpreted as an attribute value 
states that value as a defining condition, and a reasoner computes the class 
from that one axiom. A part-solid pulmonary nodule is a pulmonary nodule whose
attenuation is constrained to part-solid, and nothing about it is written twice.

The axis stays on the parent. A report that states the attenuation separately and
a report that uses the pre-coordinated term therefore reach the same class.

### Declaration rule (Applied)

Something only counts as part of the prposed model once it exists as structure, that is, 
a node, an edge, or a property. Prose or convention on its own does not put 
it in the model.


### Derivation rule (Applied)

The model derives only from declared structure. Regional scope may propagate
only when an explicit rule names the exact native RadLex predicate and 
traversal behavior. Native predicates remain distinct. Eligible refinement 
targets are declared independently as exact native RIDs, a native RadLex 
`rdfs:subClassOf` target set, or both. A pre-coordinated class is computed by 
a reasoner from the element value it fixes. None of these rules authors 
replacement anatomy content.

Deriving one clinical statement from another is not expected. Where a finding can
be reported under two conventions, both should be represented in the graph and 
neither is computed from the other. The semantic layer is not meant to be used 
for interpreting these relationships. As an example, two carotid stenosis 
conventions could give different numbers from the same image. Deriving an ordinal 
band from a percentage would also assert a convention the report may never 
have used. The band definitions state which convention they carry, which is 
documentation and not a conversion rule.


### Underspecification rule (Recommended)

Leaving an attribute unanswered leaves its subject true and less specific. A
pulmonary nodule with no attenuation stated is still a pulmonary nodule.

A candidate that puts the existence of something in doubt when left unanswered is
not an attribute. Nothing is asserted by leaving it blank, so there is no less
specific version of the subject to fall back to.
