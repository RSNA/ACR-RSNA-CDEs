# AssessmentScheme

## Definition

A named scheme with an issuing authority and its own version clock, which assigns
a category to a defined unit by applying its published criteria to findings.

## Admission

The candidate's output is assigned by applying published criteria, and is not
read from the images.

## Why this is not a finding class

Four discriminators. Any one of them is enough to separate the two.

**Admission.** A finding is asserted from the images. A category is assigned by
applying criteria to findings.

**Subject.** A scheme states the unit its category applies to. One scheme
categorizes the exam, another categorizes the lesion. A finding class states no
unit of application, because its subject is always what was observed.

**Authority.** Scheme values are fixed by the issuing body and change when that
body publishes. They are not locally extensible, and a local addition is a
different element.

**Output shape.** A scheme produces an ordered category and its modifier axes. A
finding carries attributes and produces nothing.

## Identity

One node per scheme per issuing authority. The version clock is the publisher's,
and it turns independently of the model's own.

A scheme attaches to finding classes and to diagnoses.

## Carries today

The name, the issuing authority, the published version, and its release date.

The scheme node is a leaf. It holds its authority and version and nothing else,
so the category values have no home on it.

## Carries under this boundary (Recommended)

- The unit of application: exam, lesion, organ, or patient
- The category axis, ordered, with its values fixed by the publication
- Modifier axes, each stating its subject

None of these three is in the model today.

## Modifiers (Recommended)

A modifier is an axis of the assessment that runs orthogonal to the category, and
each modifier states its subject.

**A modifier whose subject is not the finding never appears as an element of a
finding class.** A lung screening scheme carries a modifier that may be added
across most of its category range for clinically significant findings unrelated
to lung cancer, and the subject of that modifier is a different finding in the
same exam. A modifier recording prior disease has the patient as its subject.
Neither says anything about the lesion the category was assigned from.

A modifier of that kind is a pointer. It asserts that a qualifying finding exists
elsewhere in the exam. This layer states that the axis exists and what it points
at, and does not resolve the pointer.

Category and modifier are declared as separate axes. A published value list that
enumerates their combinations is a pre-coordinated form, and any such value kept
in the graph states the axis values it fixes. That keeps published lists mappable
instead of stranded at conversion.

## Disqualifiers

- Its values are extended or edited locally.
- Criteria, thresholds, or decision tables sit on the node. The graph records what
  was said and derives nothing.
- Management recommendations sit among the category values. A recommendation is
  an output of the criteria.
- Its categories are modelled as a quantity because they read as numbers. They
  are values.

## Undecided

- Scheme inputs. A published set can carry an element that the criteria read
  rather than assign, such as the baseline status of the study. An input of that
  kind has no declared home.
- The unit of application as a thing in the graph. A scheme that categorizes the
  exam reaches finding classes directly today, and the exam that sits between
  them is not represented.
