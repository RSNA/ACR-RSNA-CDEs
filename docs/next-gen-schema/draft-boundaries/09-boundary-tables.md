# Boundary Tables

Seven boundaries where two node types can both be argued for one candidate. Each
table states the tests, what happens when both sides pass, and the cases the
tests were built against.

They sit in one file so the recurring tests are visible against each other.
Independent negation, the subject rule, and the binding rule each appear more than
once.

## FindingClass and Diagnosis

| Test | FindingClass | Diagnosis                            |
|---|---|--------------------------------------|
| Established from the images alone | Yes | Can be, but not necessarily          |
| Evidence from outside the images can change it | No | Yes                                  |
| Negated directly by a reader | Yes | More frequently as an interpretation |
| Subject | What was observed | The patient                          |
| Scope means | Where the thing is | The seat of the disease              |

**Both pass.** Two nodes, joined by a manifestation edge. This is the collision
rule, and it is the common outcome for a term naming a pathologic process that is
also read directly off the images.

**Never expected as a subtype across the two.** Where a diagnosis cannot occur without a
finding, the manifestation edge carries obligate typicality. Subtyping there would
collapse the distinction the two node types are expected to draw.

**Scopes do not have to agree.** A diagnosis is scoped to the seat of the disease
and its manifestations sit anywhere. Nothing enforces agreement, and nothing
should.

Status: Applied.

## Subtype and component

| Test | Subtype | Component |
|---|---|---|
| Every instance of the child is an instance of the parent | Yes | No |
| The child replaces the parent in any statement | Yes | No |
| Negating the parent negates the child | Yes | No |
| The child is asserted and negated on its own | No | Yes |
| The child takes its own measurements | Inherited | Its own |

**Two component edges, not one.** A part-solid nodule has a solid component by
definition, so the whole must have the part. A mural nodule occurs only in a
complex cyst, and the cyst does not have one by definition. Both are real and they
need opposite axioms.

**Inherited applicability is preserved, but a subtype may constrain the value space.**
A subtype does not delete an inherited DataElement merely because some values no
longer apply. It may fix the inherited element to one value with
`HAS_VALUE_CONSTRAINT`, or narrow it to a permitted subset. The intracranial-haemorrhage example is a provisional mechanism test, not a
radiologist-backed clinical partition. The current alpha fixes collection shape to
biconvex for epidural, crescentic for subdural, and conforming for subarachnoid
haemorrhage, while intraventricular and intraparenchymal haemorrhage provisionally
narrow collection shape to conforming or rounded. This deliberately exercises both
mechanisms, but the division itself remains subject to clinical review and may
change. A fixed value is not presented as a user choice; a narrowed element remains
selectable within its permitted subset.

Status: Applied.

## FindingClass and DataElement

| Test | Finding | Element |
|---|---|---|
| Negated as a standalone sentence | Yes | No |
| Unanswered leaves the subject true and less specific | No | Yes |
| Takes attributes or a measurement of its own | Yes | No |
| Has scope of its own | Yes | Only where its method or meaning holds at one place |

**Presence in disguise.** An element whose values are only present and absent is a
finding wearing an element's clothes. The thing asserted belongs in the graph as a
finding or a diagnosis, and its presence is carried by the presence element every
finding already has.

**Absent stays legal.** What decides is the question absent is answering. Absent
answering a property of a finding already asserted is an ordinary value. Absent
deciding that a separately reportable finding exists is a negated finding.

**Attribute bearing is the test this set adds.** Enhancement takes nothing of its
own and is an element. A mural nodule takes size and enhancement, which makes it
a finding, reached through a component edge.

Status: presence in disguise is Applied as an authoring check. Attribute bearing
is Recommended.

## Class and value

Two tests decide when a subtype earns its place.

| Test | Says |
|---|---|
| Distinguishing feature | Something in the model separates the subtype from its siblings: a defining element value, a different scope, a required component, or its own elements. A difference only in the label is a value on an element. |
| One axis | Subtypes partition on exactly one axis. A second axis becomes an element. |

**What decides a pre-coordinated term.** The distinction is a value on an element
where it changes only what the finding looks like, and it is separate classes
where it changes which findings the diagnosis reaches.

Acuity is the worked case. Intracranial haemorrhage takes an acuity element:
acute and chronic blood are the same collection at different densities and nothing
else about the finding changes. Acute and chronic pyelonephritis are two classes:
the acute picture is a striated nephrogram with perinephric stranding and an
enlarged kidney, the chronic picture is cortical scarring, and they share none of
it. One class with an acuity value cannot vary its manifestation edges, so it
would assert that chronic pyelonephritis manifests as a striated nephrogram.

The counterexample carries as much of the rule as the worked case does. Five
atelectasis subtypes were separated by nothing: identical scope, identical elements, no defining value, distinguishable
by name alone. They also mixed morphology with mechanism, two axes that co-occur,
so neither could partition the other. One class carrying both as elements
replaced them.

**A subtype never removes the axis.** Where the subtype earns its place, it fixes
one element value as a defining condition and the reasoner computes the class from
that axiom. Nothing is authored twice, and the axis stays on the parent.

**Size is never the distinguishing feature.** Class membership following a
measured value means a lesion followed over time changes class with no author
present.

Status: Applied, and the subtype test needs confirmation on one case. Obstructive
atelectasis implies an obstructing lesion, which is a causal edge no other
mechanism carries, and that may earn it classhood after all.

## FindingClass and AssessmentScheme

| Test | FindingClass | AssessmentScheme |
|---|---|---|
| Asserted from the images | Yes | No |
| States a unit of application | No | Yes |
| Values extensible locally | Yes | No |
| Versions on an outside body's clock | No | Yes |
| Produces a category | No | Yes |
| Carries modifier axes | No | Yes |

**Modifier rule.** A modifier states its subject, and a modifier whose subject is
not the finding never appears as an element of a finding class. A modifier
flagging a significant finding unrelated to the scheme's target has another
finding as its subject. A modifier recording prior disease has the patient as its
subject.

A scheme categorizing the exam reads a lesion and codes the study. Those are two
subjects, and that alone separates the objects.

Status: the separation is Applied. The category axis, the unit of application, and
the modifier axes are Recommended and have no home on the node today.

## AnatomicLocation and element

| Test | Location | Element |
|---|---|---|
| Exists as a concept in the anatomy source | Yes | No |
| Has its own place in the imported hierarchy | Yes | No |
| Applies uniformly across unrelated structures | No | Yes |
| Stated without naming a structure | No | Yes |

**Sidedness falls on the anatomy side.** It is not a CDE DataElement. When native
RadLex provides a sided location, the finding resolves to that native anatomy.
The CDE layer does not create a separate side value or repair missing native
anatomy.

**Scope points at the native concept the source names.** Where that concept is
pre-coordinated, the structure and its sidedness remain represented by that one
native concept unless a consumer separately derives information from the native
anatomy graph.

**Refinement remains explicit and independent.** An `AnatomicRefinementRule` can
define eligible native targets separately from permitted native predicates and
traversal behavior. Sidedness does not create a special refinement rule or
predicate family.

Status: Applied. Bilateral instance identity and decomposing a pre-coordinated terminology concept are
Undecided.

## Classifier and DataElement

| Test | Classifier node | Element |
|---|---|---|
| Describes what was observed | No | Yes |
| Shared across many findings | Yes | Sometimes |
| Members fixed | Yes | Yes |
| Reached by its own edge | Yes | Through an element edge |
| Subject | The finding or the diagnosis | What was seen |

Modality sits on both sides and stays coherent. As a node it says which techniques
a finding is seen on. As a property on the edge applying an element it restricts
that element to a subset of those techniques. The node says where the thing is
visible, the property says where the question is worth asking.


Status: Recommended. The boundary is consistent with what is built and has not
been written down before.
