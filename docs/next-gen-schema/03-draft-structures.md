---
type: Draft Specification
title: Draft Structures for Worked Examples
description: The vocabulary as a graph on the reviewer's foundation - her node types plus Grouping and Concept, the edge catalog from relationships.jsonl, elements, values, and measurements under the dispositions, the mats, the report plane, and the canonical form as her definition graph plus our additions.
tags: [next-gen-schema, cde, draft, examples, graph]
status: draft
generated: { by: ["human:talkasab", "claude-code/claude-fable-5", "codex/gpt-5", "codex/gpt-6", "claude-code/claude-opus-5.5"], at: 2026-09-23 }
sources:
  - id: structural-decisions
    resource: /docs/plans/2026-09-14-structural-decision-agenda.md
    title: Owner working positions through S51, including scope families, provisional integration status, and existing Observation answers
  - id: baseline
    resource: /docs/next-gen-schema/00-current-understanding.md
    title: Current understanding — scope, decisions, open issues
    author: "human:talkasab"
  - id: requirements
    resource: /docs/next-gen-schema/01-what-the-vocabulary-must-express.md
    title: What the vocabulary must express
    author: "human:talkasab"
  - id: oifm-metadata
    resource: /notes/oifm-metadata-fields.md
    title: OIFM metadata field reference — source of the borrowed metadata vocabularies
    author: "human:talkasab"
  - id: current-schema
    resource: /cde.schema.json
    title: Current CDE schema — source of identity, lifecycle, and evidence fields
    author: team:rsna-acr-cde-committee
  - id: radiopaedia-pn
    resource: "https://radiopaedia.org/articles/pulmonary-nodule-1"
    title: Radiopaedia — Pulmonary nodule (content verification)
    last_modified: 2026-08-20
  - id: radiopaedia-tirads
    resource: "https://radiopaedia.org/articles/acr-thyroid-imaging-reporting-and-data-system-acr-ti-rads"
    title: Radiopaedia — ACR TI-RADS (content verification)
    last_modified: 2026-08-20
  - id: radassistant-fleischner
    resource: "https://radiologyassistant.nl/chest/plumonary-nodules/fleischner-2017-guideline"
    title: Radiology Assistant — Fleischner 2017 guideline (content verification)
  - id: radassistant-tirads
    resource: "https://radiologyassistant.nl/head-neck/ti-rads/ti-rads"
    title: Radiology Assistant — TI-RADS (content verification)
---

# Draft Structures for Worked Examples

**Status:** Strawman — a shape concrete enough to write examples against, so modelling arguments happen over real cases instead of in the abstract.

**On the reviewer's foundation (S38, S69).** The node types, edge names, and line shapes are hers; her definition graph is the base and our [graph files](graph/README.md) add only what hers lacks. The owner's dispositions (S53 to S67) are layered on where they go beyond her build, each marked in the graph as proposed to the reviewer; none of them is agreed with her (S49), and they are proposals for discussion, not a settled model to impose on her work.

**Anatomy** (S120, S121). Anatomic locations are RadLex ids. The CDE project defines no anatomic structures or relations of its own; what RadLex lacks becomes a RadLex change request. Anatomic scope may name a place or a kind of structure (S50, S127); a tissue-type scope such as lung parenchyma is deferred (S110).

**The model is a graph** ([00 §2.2](./00-current-understanding.md)): nodes carry only scalars; everything shared is a node, and everything that points at something shared is an edge. The flat text forms in §6 are *serializations of the graph*, not the model. Open choices are marked **⟨?⟩**.

---

## 1. Nodes

**Named subtypes** (S56). A distinction can be drawn as a taxonomy of named classes. Each named subtype is its parent with one value of the parent's categorizing element fixed by `HAS_VALUE_CONSTRAINT`, and the element stays on the parent. Other descriptors remain explicit bindings.

**Measurements** (S39, S60, S61). Measurement is a definition type of its own, distinct from DataElement. A DataElement says whether its value set is ordered or unordered; display order alone does not make it ordered. A class binds a measurement with `HAS_MEASUREMENT`. Measurements form families, each under a top that states no method, and a report value whose method is not stated is recorded at the top.

| Node type | Carries | Source |
|---|---|---|
| **FindingClass** | id, name, definition, typed synonyms, `defined_concept`, `bindings`, version | hers (`FC-`); ours from the `FC-9xxxxx` block (S72) |
| **Diagnosis** | as FindingClass | hers (`DX-`); ours from `DX-9xxxxx`. A diagnosis is never a subtype of a finding; a family term such as pleural effusion or renal lesion gets a finding node and a paired diagnosis node joined by `MAY_MANIFEST_AS` (S57) |
| **Grouping** | id, name, definition | ours only (`GR-9xxxxx`): the negative-only nodes (`renal abnormality`) of the negation sweep (S8, S29). Her build lists Grouping as unresolved, not rejected |
| **DataElement** | id, name, definition, `select_cardinality` (single or multi, on the element, S63), `bindings` | hers (`DE-`); ours from `DE-9xxxxx` |
| **Value** | id, name, value, definition, `bindings` | hers (`V-`); every value belongs to exactly one element through `HAS_VALUE`, ranked on all values or none |
| **Measurement** | id, name, definition, `quantity_kind`, `permitted_units`, `method` | hers (`MS-`); ours from `MS-9xxxxx`, including the family tops whose method is "not otherwise specified" (S60) |
| **AssessmentScheme** | issuing authority, version, scope, categories | hers (`AS-`) |
| **AnatomicLocation** | the RadLex RID and its label | RadLex (S120, S121); the anatomic locations overlay, her configured source, supplies the sided ids and the unsided, part-of, and contained-by relations RadLex has not yet taken in (S53) |
| **AnatomicRefinementRule** | the scope it narrows, a taxonomy root, root and descendant inclusion | hers (`ARR-`) |
| **Etiology** · **Modality** · **Subspecialty** | name, definition, `bindings` | hers; they replace our concept rows for etiology, modality, and subspecialty |
| **Concept** | name, definition, `scheme` | ours only (`CN-9xxxxx`): sex, age, and time course, which her build defers (S31) |
| **RelationshipType** | domain, range, inverse, symmetric, props | [`graph/relationships.jsonl`](graph/README.md): hers, widened where a disposition needs it, plus ours |
| **Observation** | a claim in one report | the report plane (§5), not part of the definition graph |

**Inheritance** (S55). A subtype carries every element, measurement, and edge of its parent; it may add elements and narrow inherited values, and it cannot drop any. Cardinality, single- or multi-select, is declared on the element, not at the point of use (S63).

Identity metadata every owned node also carries: index codes, contributors, references, exemplar images with rights (all from the current schema). Status *history* lives in the separate event log, not on nodes ([00 §4](./00-current-understanding.md), topic 6).

**AssessmentScheme** (S40, S41, S97). A scheme has edges to ordinary DataElements, as a FindingClass does; there is no assessment-specific descriptor type. The scheme, its elements, and their values are different objects: AJCC lung cancer staging is one scheme whose T, N, M, and stage group are elements of the scheme. The rule that computes a stage is never in the definitions; the stage a report states is a result-graph assessment linked to the Observations it rests on (S86).

## 2. Edges — the actual content of the model

**Scope combinations (S48):** a plain list of anatomic scope targets matches any one by default (OR). Explicit combinations must also support matching multiple conditions together (AND). Named anatomy targets remain available; no particular grouping syntax or unlimited Boolean language is selected. Combining conditions is separate from choosing which taxonomy or containment paths satisfy each condition, and does not propagate bindings.

**Describing anatomy directly** (S62, S106). A descriptor of a normal structure is a Measurement or DataElement `SCOPED_TO` the anatomy node; no FindingClass is needed, and no edge is written on the anatomy node itself (§9).

**Narrowing a binding** (S42, S64, S65). A class's use of a shared element may admit only some of its values: her `narrow` annotation on `HAS_DATA_ELEMENT`, with enforcement left to tooling. The proposed `narrow_strength` shades it from hint to absolute restriction (S64), and the proposed `added_values` and `value_wording` let a use add values or give class-specific wording (S65). The shared element keeps its full set of values for every other use. A narrowing never reduces an element to one value; one value is a subtype's defining condition (S56).

**Cardinality** (S63). Single- or multi-select is declared on the element. It is distinct from value ordering and from component counts, and no element is ever required (S9).

**General and specific descriptors** (S132; **the owner's working direction, provisional**). The links from finding classes to data elements and measurements are not meant to be restrictive. A class says by an attribute of its own what it can be described as (present, a size, and so on), and there may be several presence elements for the different ways of describing presence; edges are kept only for descriptors specific to one kind of lesion, so the general descriptors do not tie every class to every other through one shared node. A descriptor is general if its values mean the same on any finding that can have it. How this changes the edge table below is not yet worked out.

**Modality distinctions (S45):** preserve three different statements:

| Subject of the statement | Meaning |
|---|---|
| FindingClass | The modalities on which the finding can be seen. |
| FindingClass–descriptor binding | The modalities on which this DataElement or Measurement applies to this finding. |
| DataElement or Measurement | The modalities on which the descriptor can ever be evaluated. |

An intrinsic descriptor limitation is a hard limit, not an adjustable default. A binding-specific statement must not change the descriptor's meaning in other bindings. **S47 settles omission:** no modality constraint means no information, not applicability on all modalities. Omission alone is not a negative applicability assertion either, and does not erase other explicit constraints. Exact relationships, conflict handling, and encoding remain open; no reporting obligations or inherited definition relationships are introduced.

The catalog is [`graph/relationships.jsonl`](graph/README.md); the loader rejects an edge whose type, endpoints, or props it does not declare. Every edge is a line of its own with an id and a version block.

| Edge | From → To | Props | Source |
|---|---|---|---|
| `SUBTYPE_OF` | FindingClass, Diagnosis, Measurement, or Grouping → the same type or a Grouping | status | hers, widened to diagnoses (S57), measurements (S60), and groupings; strict monotonic inheritance (S55) |
| `HAS_DATA_ELEMENT` | FindingClass, Diagnosis, Grouping → DataElement | modality, narrow, note; proposed `narrow_strength`, `added_values`, `value_wording` | hers; the proposed props are S64 and S65 |
| `HAS_VALUE` | DataElement → Value | rank, exclusive | hers |
| `HAS_VALUE_CONSTRAINT` | FindingClass → Value | element, defining, note | hers; a subtype's defining value (S56) |
| `HAS_MEASUREMENT` | FindingClass → Measurement | proposed `recommended` | hers; `recommended` names the preferred specific measurement under a family top (S61) |
| `HAS_MEASUREMENT_COMPONENT` · `DERIVED_FROM_MEASUREMENT` | Measurement → Measurement | | hers |
| `HAS_COMPONENT` | FindingClass → FindingClass | proposed `min_count` | hers: the whole must have the part; the minimum count is S58 |
| `COMPONENT_OF` | FindingClass → FindingClass | | hers: the part occurs only in that whole |
| `SCOPED_TO` | FindingClass, Diagnosis, Grouping, DataElement, Measurement → AnatomicLocation | kind, strength | hers; checked by walking the overlay's relations (S53) |
| `HAS_ANATOMIC_REFINEMENT_RULE` · `REFINES_SCOPE` · `TARGET_TAXONOMY_ROOT` | FindingClass → rule → AnatomicLocation | include_root, include_descendants | hers |
| `MAY_MANIFEST_AS` | Diagnosis → FindingClass | typicality, specificity | hers |
| `MAY_CAUSE` | Diagnosis → Diagnosis or FindingClass | typicality, note | hers |
| `MAY_PROGRESS_TO` | Diagnosis → Diagnosis; FindingClass → FindingClass | note | hers between diagnoses; between findings it is the identity-preserving edge of S67, proposed |
| `OCCURS_WITH` | FindingClass ↔ FindingClass; Diagnosis ↔ Diagnosis | | hers; symmetric |
| `ASSESSED_BY` | FindingClass, Diagnosis → AssessmentScheme | | hers |
| `INTERPRETED_FROM` | FindingClass, Diagnosis → Measurement or a binding edge | note | ours; her build lists it as considered and not adopted |
| `SEEN_ON` · `IN_SUBSPECIALTY` · `HAS_ETIOLOGY` | class → Modality, Subspecialty, Etiology | | hers |
| `SEX` · `AGE_APPLICABILITY` · `TIME_COURSE` | FindingClass, Diagnosis → Concept | | ours; her build defers them (S31) |

Every edge type also takes `status` (`proposed-to-reviewer` or `pending-confirmation`, S73). Codes are her `bindings` list on the node, not edges, and region is derived from scope, not an edge (S66). Contact, invasion, compression, and mass effect are not definition edges: they are result-graph connections (S131).

Binding-local properties motivate the formalism question ([00 Issue D](./00-current-understanding.md)): the permitted-value subset belongs to the binding, not to either endpoint alone. The formal representation remains a separate decision.

### 2.1 Plain values versus formal relationships

The test, applied uniformly: **if the target has its own identity and governance — someone approves changes to it, more than one node points at it, it carries its own codes — it is a node behind a formal relationship. If it is intrinsic data about one node, it is a plain value.** Equivalently: needs its own approval → node; changes with the node → literal.

| Plain values (literal properties) | Formal relationships (edges to nodes) |
|---|---|
| name (`skos:prefLabel`), definition (`skos:definition`) | is-a (`rdfs:subClassOf`); element bindings (`HAS_DATA_ELEMENT`) |
| machine value string — the slugified name (11179 *representation*), numeric bounds | element → its values (`HAS_VALUE`; `rdfs:range` over an enumeration) |
| `entity_type` — closed schema enum, values carry no metadata of their own | anatomic scope; etiology, region, subspecialty, modality, sex, age, time course |
| units — UCUM literal codes | quantity type — a governed shared node that implies the units (her `quantity_kind` is a literal for now) |
| version, status (history in the event log) | index codes — each an entry in her `bindings` list with system, code, the source's own label, the SKOS match, and the release; mapping to an external concept is still a relationship, carried on the node |
| binding strength, rank, scope kind and strength — properties **on edges** | contributors (`dcterms:contributor`), references, exemplar images |

Two entries sit on the line and are expected to migrate: **typed synonyms** (a label carrying its own type is what SKOS-XL models as a label node) and **measurement method** (a literal until two elements share one, at which point it has become a reusable governed thing and gets promoted, as laterality is carried by the AnatomicLocation rather than by a DataElement).

**Every external code carries its source term, and no code is ever invented.** Codes are looked up (the mechanics are in [`tools/README.md`](tools/README.md)); an `exactMatch` is an exact-label hit, a `closeMatch` is a deliberately broader or narrower concept taken because the graph needs a mapping now, and a node with neither stays unmapped and says so in its note. When RadLex lacks a concept radiologists use, the node records it as a candidate for upstream proposal, the same treatment [04](./04-anatomy-gaps.md) gives anatomy. An anatomic location's only identifier is its RID; a RadLex code is never written beside it, because the RID is the RadLex code (10 S12). A mapping or index code is written as system + code + the term *as that ontology states it* (`SNOMEDCT 427359005 “Solitary nodule of lung (finding)”`, `RADLEX RID28472 “present”`), so a reader can see the right concept was bound without a lookup — the current schema's `display` field, made mandatory. RID28472, for example, is RadLex's *value* "present", not an element "presence".

**Relation names come from existing standards wherever one exists.** This is ontology: is-a is `rdfs:subClassOf`, synonyms are `skos:altLabel`, definitions `skos:definition`, the element-to-value-set relation is `rdfs:range` over an `owl:oneOf` enumeration (what FHIR calls a binding, what ISO 11179 calls an enumerated value domain of permissible values, what LOINC ships as answer lists). Invented names are reserved for genuinely domain-specific edges — `SCOPED_TO`, `MAY_MANIFEST_AS`, `ASSESSED_BY` — and even those should be checked against RadLex's relation set before minting (§[00 §2.4](./00-current-understanding.md)).

---

## 3. The object view: every hub is its gathered edges

A node is best read as **one object gathering its edges**, and the mat draws it that way ([09](./09-mat-and-tree.md)): the object in full, and everything one relationship away as a card in a container named for the relationship. The mat reads the effective definition, so a subtype shows what it inherits, marked with where it comes from (D36), and a defining value sits as a badge in the title:

![The part-solid pulmonary nodule: its composition (named attenuation in her graph; S88, S98) fixed as its defining value, elements and measurements inherited from pulmonary nodule, the solid component it must have](diagrams/mat-part-solid-pulmonary-nodule.svg)

Renal cyst is the same pattern with its composition element (renal cyst composition, S98; named composition in her graph) as the categorizing element; simple and complex renal cyst are its defined subtypes:

![The renal cyst mat](diagrams/mat-renal-cyst.svg)

### 3.1 Drilling into an element, a measurement, and an anatomic location

An element's mat shows its values in rank order and every class that binds it, with narrowing marked; a measurement's mat shows its family; an anatomic location's mat shows what is scoped to it, which is how one finds what can be said about a structure (S62).

`presence`, the shared element nearly every class binds (§4):

![The presence element mat](diagrams/mat-presence.svg)

`mean diameter`, her measurement, under the single-dimension family top (S60), and recommended by pulmonary nodule (S61). It is a diameter, and belongs under a diameter node within that family (S119), which the graph does not yet have:

![The mean diameter measurement mat](diagrams/mat-mean-diameter.svg)

`kidney`, with the findings, diagnoses, grouping, and measurement scoped to it and its neighbours in the anatomic locations overlay:

![The kidney anatomic location mat](diagrams/mat-kidney.svg)

## 4. Reuse is in-degree

![Five FindingClasses sharing one presence node](diagrams/element-reuse.svg)

`presence` is one node with one identity. Fix its definition and every class that binds it is fixed; nothing is copied into the classes that use it ([00 §2.7](./00-current-understanding.md)). Under the owner's working direction on general descriptors (S132), presence would be named by an attribute of each class rather than drawn as an edge from every one of them.

## 5. Two planes: reports point into the vocabulary

![Observations in one report pointing into the vocabulary graph](diagrams/two-planes.svg)

The report plane is the **Patient Context** and the definition plane the **Foundation Context**, the owner's terms (S68); the two-plane picture titles its bands that way (D35). The report line shapes below are the ones `tools/render_report.py` reads (its docstring specifies them). They predate the Observation's current shape, a single attributes table with a certainty flag on each attribute and a provenance record ([15](15-the-observation.md), S101, S104, S136); the three fixtures are [pyelonephritis](examples/pyelonephritis.report.jsonl), [pleural effusion](examples/pleural-effusion.report.jsonl), and [the part-solid nodule](examples/part-solid-nodule.report.jsonl). An Observation's `values` are keyed by DataElement id and its `measurements` by Measurement id with number and unit; each element named must be in the subject's effective definition, and a value fixed by a defining constraint may be stated only if it equals the fixed value (S56).

Observations (grammar, new nodes every report) are small stars of pointers into the vocabulary (shared, versioned, committee-governed). Each Observation records what it is (`subject`, pointing to a FindingClass, Diagnosis, or Grouping), where it is (`location`, pointing to an AnatomicLocation), a compact map of data-element pointers to values (`values`), the exact report text it came from (`quote` and its `[start, end)` `span`), and pointers to relevant other Observations through relation lines. A report begins with a `report` line carrying its id and full text.

The two planes carry different relationships between different objects. In definition space the committee states a standing potential once, such as `acute pyelonephritis MAY_MANIFEST_AS striated nephrogram`. In observation space the radiologist's “consistent with” puts these particular findings together as this particular diagnosis. The provisional report relationship name for that act is `SUPPORTS`; `ASSOCIATED_WITH` provisionally connects a related Observation without negating the edge itself. The report edge does not cite the vocabulary relationship. The structures correspond, and the reader is expected to see that correspondence.

```jsonl
{"report":"rep-1","text":"Left kidney demonstrated striated nephrogram … consistent with pyelonephritis."}
{"observation":"obs-1","subject":"FC-000026","location":"RID29663","values":{"DE-000001":"present"},"quote":"striated nephrogram","span":[25,44]}
{"observation":"obs-4","subject":"DX-900002","location":"RID29663","values":{"DE-000001":"present"},"confidence":"consistent with","quote":"consistent with pyelonephritis","span":[94,124]}
{"relation":"SUPPORTS","from":"obs-1","to":"obs-4","quote":"consistent with"}
```

The same mechanism carries **sub-findings**. In her graph the part-solid nodule `HAS_COMPONENT` its solid component (the whole must have the part), with the proposed minimum count of one (S58). A report then contains *two* Observations, the nodule and its solid component, each with its own size, joined by a report-level `HAS_COMPONENT` relation. The size in "14 mm" states no method, so it is recorded at the single-dimension family top, not at mean diameter (S61):

```jsonl
{"node":"Edge","id":"EDGE-000213","edge":"HAS_COMPONENT","from":"FC-000007","to":"FC-000009","props":{"min_count":1,"status":"proposed-to-reviewer"}}
{"observation":"obs-nodule","subject":"FC-000007","location":"RID1303","values":{"DE-000001":"present","DE-000002":"part-solid"},"measurements":{"MS-900001":{"value":14,"unit":"mm"}}}
{"observation":"obs-component","subject":"FC-000009","values":{"DE-000001":"present"},"measurements":{"MS-900001":{"value":6,"unit":"mm"}}}
{"relation":"HAS_COMPONENT","from":"obs-nodule","to":"obs-component"}
```

The first line is her edge as the loader presents it after our overlay adds the two props.

On the IHE side ([`notes/ihe-idr-extract.md` §4](../../notes/ihe-idr-extract.md)), IDR's Hierarchical Target Entity is exactly this case. Its worked example is a pulmonary nodule with solid and non-solid components, encoded with `.hasMember`, which is *untyped*; causation has **no FHIR mechanism yet**. The typed component and causal report edges are both things to raise with IHE as extensions, not things to assume.

A finding stated again in the Impression is a second Observation, a distinct assertion about the same thing (S133). The interpretation of a finding, a diagnosis it may indicate or a differential, is its own assertion, never an attribute of the finding (S135, S139). Contact, invasion, compression, and mass effect are connections in the result graph from an Observation to the structure it acts on (S131). The [Observation document](15-the-observation.md) describes each.

This separation leaves vocabulary relationships free to carry identity, provenance, approval status, and strength ([§2](#2-edges--the-actual-content-of-the-model)) without making a report-level assertion an instance of one of them.

---

## 6. Two flat serializations

The graph needs two text forms, doing different jobs:

### 6.1 Review form — for humans (and the agents applying their edits)

Structured Markdown, one file per FindingClass, generated from the graph. It is not built yet; the sample shows the shape, with her ids where she has the node and illustrative wording elsewhere. Committee members read and redline it; an LLM agent turns accepted redlines into graph mutations. It is lossy-friendly: prose order and formatting carry no meaning.

```markdown
# pulmonary nodule — FindingClass FC-000005 · finding · v1 (proposed)

**Definition.** A rounded or oval opacity within the lung measuring
less than 30 mm (larger is a mass).
**Synonyms.** lung nodule · SPN *(abbreviation)*

**Anatomic scope.** lung (RID1301)

## Elements and measurements
| descriptor | id | notes |
|---|---|---|
| presence | DE-000001 | |
| pulmonary lesion composition | DE-000002 | named attenuation in her graph (S88, S98); fixed by each named subtype (S56) |
| pulmonary margin | DE-000039 | spiculated is the discriminating value here |
| single spatial dimension, method not otherwise specified | MS-900001 | recommended: mean diameter, MS-000003 (S61) |

### pulmonary lesion composition — DE-000002 · categorical, unordered
| value | definition |
|---|---|
| solid | Homogeneous soft-tissue density that obscures the underlying lung. |
| part-solid | Both ground-glass and solid components. |
| non-solid | Hazy increased density that does not obscure vessels or bronchial walls. |

### pulmonary margin — DE-000039 · categorical
| value | definition |
|---|---|
| smooth | Well-defined, regular interface. |
| lobulated | Undulating contour from uneven growth. |
| irregular | Uneven, poorly organized interface. |
| spiculated | Linear strands radiating into the lung; suspicious. |

## Relationships
- subtype of **pulmonary lesion** (the parent's name is open, S110)
- subtypes **solid**, **part-solid**, and **non-solid pulmonary nodule**, each fixing its composition
- lung cancer **may manifest as** pulmonary nodule
- assessed by **Fleischner recommendation** (incidental) and **Lung-RADS category** (screening)

## Clinical context
Body region: chest (derived from the scope, S66) · Subspecialty: chest · Modalities: CT, XR

## Codes & evidence
RADLEX RID50149 “pulmonary nodule” · SNOMEDCT 427359005 “Solitary nodule of lung (finding)”
MacMahon H, et al. Radiology 2017;284(1). doi:10.1148/radiol.2017161659
[Radiopaedia — pulmonary nodule](https://radiopaedia.org/articles/pulmonary-nodule-1) ·
[Radiology Assistant — Fleischner 2017](https://radiologyassistant.nl/chest/plumonary-nodules/fleischner-2017-guideline) ·
[Wikipedia — lung nodule](https://en.wikipedia.org/wiki/Lung_nodule)
```

### 6.2 Canonical form — for machines and diffs

The canonical form is two files' worth of one shape (S69, S73; the full rules are in the [graph README](graph/README.md)). **The base** is the reviewer's definition graph, `alpha/graph/definition-graph.json`, read-only here. **Our additions** are JSON Lines in `graph/`, in her line shapes: a node is `{"node": "<Type>", "id", "name", ..., "version"}`; an edge is `{"node": "Edge", "id", "edge", "from", "to", "props", "version"}`. An addition may add a node, add an edge, or overlay props onto one of her edges by `(edge, from, to)` with `"overlay": true`; it never removes, renames, or shadows anything of hers. Our ids come from reserved blocks in her prefixes (`FC-9xxxxx` and so on, S72). Lines from `graph.py dump`, the merged graph:

```jsonl
{"edge":"HAS_COMPONENT","from":"FC-000007","node":"Edge","overlay":true,"props":{"min_count":1,"status":"proposed-to-reviewer"},"to":"FC-000009"}
{"edge":"MAY_PROGRESS_TO","from":"FC-000005","id":"EDGE-900201","node":"Edge","props":{"note":"Identity-preserving: the same lesion, re-reported as the sibling class when it crosses the size boundary (S67).","status":"proposed-to-reviewer"},"to":"FC-000017","version":{...}}
{"id":"MS-900001","method":"not otherwise specified","name":"single spatial dimension, method not otherwise specified","node":"Measurement","permitted_units":["mm","cm"],"quantity_kind":"length","status":"proposed-to-reviewer",...}
{"edge":"SUBTYPE_OF","from":"MS-000012","id":"EDGE-900105","node":"Edge","props":{"status":"proposed-to-reviewer"},"to":"MS-900001","version":{...}}
{"edge":"HAS_MEASUREMENT","from":"FC-000005","id":"EDGE-900108","node":"Edge","props":{"recommended":"MS-000003","status":"proposed-to-reviewer"},"to":"MS-900001","version":{...}}
```

(`{...}` and `...` elide the version block, bindings, and definition.) Our files are deterministic: nodes sorted by id, then edges by `(edge, from, to, id)`, keys sorted, compact separators; `graph.py normalize` writes exactly this and the checker fails on drift, so a diff is always a semantic diff ([00 §7.3](./00-current-understanding.md)). Her file is never rewritten. Where examples are authored in the longer term, her Python specification or our lines, is still open with her (S71); either can generate the other.

## 7. Shared descriptors

The shared descriptors in use are hers: `presence` (DE-000001), `interval change` (DE-000015), `amount` (DE-000016), `extent` (DE-000019), and `severity` (DE-000020, with the standard ordered values minimal, mild, moderate, severe; S23). Sizes are her Measurements under the family tops (S60). The committee's draft list of reusable descriptors ([committee notes](../../notes/committee-notes-extract.md)) maps onto them this way:

| Committee's descriptor | Now | Notes |
|---|---|---|
| presence | `presence`, DE-000001 | present or absent; a hedge is a flag on the value, not a value of its own (S134, S136). Her element also has the values indeterminate and unknown |
| change from prior | `interval change`, DE-000015 | new, unchanged, increased, decreased, no prior available |
| size (1D long axis, short axis) | Measurements under the single-dimension family top | long-axis, short-axis, and mean diameter are diameters (S119) |
| size (3D) | a Measurement with components | a quantity type with components, not a grouping ([00 §8](./00-current-understanding.md)) |
| size (volume), size (qualitative) | a Measurement; an ordinal element | |
| the "color" family: density (CT), signal intensity (MR), echogenicity (US), density (XR), uptake (NM) | elements per modality | attenuation in Hounsfield units is a measurement, not an element (S88) |

*Laterality is deliberately absent* — carried by the AnatomicLocation node. Location in general is likewise not a canonical element: it is the Observation's AnatomicLocation pointer ([00 §1.3](./00-current-understanding.md)). There may be data elements that express *more precise* location than the anatomic location codes permit — position within a structure, relation to a landmark — but those are ordinary elements defined where needed, not canonical ones. The committee's canonical **grading scales** (mild/moderate/severe and kin) are shared **elements** — one `severity` bound by every class that grades — since values belong to exactly one element.

**Surfaced by source review** (Radiopaedia, Radiology Assistant, Wikipedia, 2026-08-20; full findings in [`notes/source-review-2026-08-20.md`](../../notes/source-review-2026-08-20.md)), candidates for the canonical list:

| Element | Kind | Why |
|---|---|---|
| pulmonary lesion composition | categorical | solid · part-solid · non-solid; the primary branch point of Fleischner and Lung-RADS (S88, S98) |
| calcification pattern | categorical | benign patterns (diffuse, central, laminated, popcorn) vs. suspicious (eccentric, stippled) |
| shape (taller-than-wide) | categorical | the highest-weighted single ACR TI-RADS discriminator |
| echogenic foci | categorical, **multi-select** | TI-RADS values co-occur and score **additively** — evidence that `max_selected > 1` with per-value weights is a real requirement, not an edge case |
| significant interval growth | shared primitive | Lung-RADS (≥1.5 mm) and TI-RADS (≥20% in ≥2 dimensions, or ≥50% volume) both define it — one reusable definition, parameterized, rather than per-finding prose |

A vocabulary trap worth encoding from the TI-RADS margin descriptors: *ill-defined* scores as benign while *lobulated/irregular* scores as suspicious — value definitions must make such near-synonyms unconfusable.

One etiology-vocabulary gap: most thyroid nodules are **hyperplastic/colloid**, which the OIFM etiology code list cannot express (nearest is `idiopathic`). The list needs a value for hyperplastic/physiologic processes.

## 8. Deliberately left out

- **Status history / event log** — separate governance schema ([00 §4](./00-current-understanding.md), topic 6); nodes keep only `version` and `current_status`.
- **Recommendations** — out of scope for now; the owner's hypothesis is that a recommendation is a result-graph object (S87).
- **Cardinality/conditionality between elements** — template layer, deferred ([00 §4.1](./00-current-understanding.md)).
- **`question`** — the current schema's per-element prompt ([00 §3.2](./00-current-understanding.md)) is presentation, not semantics; it belongs to the template/grammar layer and is not carried into the vocabulary.
- **OIFM's embedded-attribute file shape** — attributes decoupled; the binding edge carries what OIFM puts on the attribute.

## 9. Normal structures: descriptors scoped to the anatomy, no FindingClass

In the reviewer's form (S62; [01 §3.1](./01-what-the-vocabulary-must-express.md)), a descriptor of a normal structure is a Measurement or DataElement created here and `SCOPED_TO` the RadLex anatomy node, with no owning finding and no edge written on the anatomy node. Discovery of what can be said about a structure is a query over what is scoped to it, which is what the anatomic location's mat draws (§3.1).

Her renal length (`MS-000012`) is scoped to the kidney; our common bile duct caliber, `MS-900004`, is scoped to `RID199` and placed under the single-dimension family top:

```jsonl
{"id":"MS-900004","method":"Maximal inner diameter, measured perpendicular to the long axis, distal to the cystic duct insertion.","name":"common bile duct caliber","node":"Measurement","permitted_units":["mm","cm"],"quantity_kind":"length","status":"pending-confirmation",...}
{"edge":"SCOPED_TO","from":"MS-900004","id":"EDGE-900109","node":"Edge","props":{"kind":"specific","status":"pending-confirmation","strength":"required"},"to":"RID199",...}
{"edge":"INTERPRETED_FROM","from":"FC-000032","id":"EDGE-900433","node":"Edge","props":{"status":"pending-confirmation"},"to":"MS-000012",...}
```

Renal enlargement is read from the kidney-length measurement (the last line). An Observation of the left kidney's length satisfies the measurement's kidney scope by walking the overlay's unsided relation from `RID29663` to `RID205` (S53); nothing is copied onto the sided node.

## 10. Examples: where they stand

**Context metadata.** Modality, subspecialty, and etiology point at her nodes; region is derived from the anatomic scope (S66); sex, age, and time course point at our `CN-9xxxxx` concepts, which her build defers (S31).

**Worked so far.**

1. **Pulmonary nodule** — the review-form sample in §6.1.
2. **Common bile duct** — a normal structure described directly, §9.
3. **Part-solid pulmonary nodule with its solid component** — her classes with the proposed minimum count (S58), and an entry in the [book of report patterns](13-book-of-report-patterns.md).
4. **Pyelonephritis** — a diagnosis supported by three findings, with an absent abscess and remainder negation; an entry in the book.
5. **Lung cancer staging** — the [lung staging demonstration](14-lung-staging-demonstration.md): the staging output stated in the result graph and linked to the Observations it rests on, with no staging rule in the definitions (S86, S97); the upper abdomen denied as a grouping (S100, S123).

**Still to do.**

1. **Thyroid nodule** — exercises scope and granularity ([01 §2.4](./01-what-the-vocabulary-must-express.md)).
2. **A kidney example** for laterality, and **an artery example** for a structure-type scope.

Candidate source material: the corresponding OIFM models, brought over as drafts ([00 §5.1](./00-current-understanding.md)).
