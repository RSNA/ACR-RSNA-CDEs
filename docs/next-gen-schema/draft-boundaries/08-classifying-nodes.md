# Classifying nodes

Modality, Subspecialty, and Etiology. Three small closed lists held as nodes.

## Definition

A node reached by its own edge, which classifies a finding or a diagnosis. None
of the three describes what was seen.

## Admission

The list is closed, it is shared across many findings or diagnoses, and it is
reached by its own edge. A closed list that belongs to one finding and describes
that finding is an element with values instead.

## Modality

An imaging technique. A finding class states the techniques it is seen on, and an
element states the techniques it is asked on.

The same vocabulary also appears as a property on the edge that applies an
element, where it restricts that element to a subset of the techniques the class
is seen on. The node and the property do different jobs. The node says where a
thing is visible. The property says where a question is worth asking.

## Subspecialty

A radiology subspecialty, reached from a finding class. It serves filtering and
routing, and carries nothing about what the finding means.

## Etiology

A kind of cause, reached from a diagnosis, and deliberately coarse. It gives
causal edges somewhere to land without starting a causal taxonomy, which is a
different project.

## Disqualifiers

- It describes what was observed. That is an element with values.
- It belongs to one finding. That is an element with values.
- Its members are not fixed. A classifier is a closed list.
