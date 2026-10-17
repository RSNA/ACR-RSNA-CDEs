---
type: Draft Specification
title: Draft Structures for Worked Examples
description: The vocabulary as a graph on the reviewer's foundation - her node types plus Grouping and Concept, the edge catalog from relationships.jsonl, elements and values under the dispositions, the mats that replace the dossiers, the report plane, and the canonical form as her definition graph plus our additions.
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

**Rebuilt on the reviewer's foundation, 23 September 2026 (S69).** The node types, edge names, and line shapes are now hers; her definition graph is the base and our [graph files](graph/README.md) add only what hers lacks. The owner's dispositions of 16 September (S53 to S67) are layered on where they go beyond her build, each marked in the graph as proposed to the reviewer and pending joint confirmation (S49); none of them is agreed with her. Where a passage below described the older model, it now says what changed and which disposition changed it. The paragraphs dated 14 and 15 September are kept for provenance.

**Current clarification (S50–S51, 15 September):** develop tissue-type and structure-type anatomy scope families and their connections to the location hierarchy; exact node/edge representation remains open ([11 §5](11-anatomy-axis.md#5-anatomy-scope-specifiers-two-families-s50)). Measurements are represented by Measurement nodes. Observations specify sided locations and may point to a FindingClass with a component value referencing the presence DataElement and value "absent." These existing model answers are not new structural questions; no example artifacts are migrated by this documentation update.

**Integration status (S49):** these structures capture our working ideas and prototype choices, not a settled model to impose on the reviewer's alpha. Inheritance, finding/diagnosis type organization, and components remain proposals for discussion; the [live agenda](../plans/2026-09-14-structural-decision-agenda.md) records the current framing.

**The model is a graph** ([00 §2.2](./00-current-understanding.md)): nodes carry only scalars; everything shared is a node, and everything that points at something shared is an edge. The flat text forms in §6 are *serializations of the graph*, not the model. Open choices are marked **⟨?⟩**.

---

## 1. Nodes

**Categorization choice (S30/S46), superseded in part by S56:** represent a particular distinction either as a categorizing DataElement on a class or as a taxonomy of named classes. With parent A and subtypes B, C, D representing the distinction, do not also bind the categorizing element E. Other descriptors remain available as explicit bindings. Different contexts may choose different models; neither choice introduces inheritance.

**Decision update, 14 September (S39):** Measurement is distinct from DataElement. A DataElement explicitly distinguishes an ordered from an unordered value set; display order alone does not establish semantic ordering. Measurement method is optional and unspecified by default. The tables below reflect this distinction; older quantitative-element examples and their rendered artifacts remain unmigrated. Measurement binding names and serialization details are not decided here. (Since 23 September: the binding is her `HAS_MEASUREMENT`, and an unstated method is the family top, S60 and S61.)

| Node type | Carries | Source |
|---|---|---|
| **FindingClass** | id, name, definition, typed synonyms, `defined_concept`, `bindings`, version | hers (`FC-`); ours from the `FC-9xxxxx` block (S72) |
| **Diagnosis** | as FindingClass | hers (`DX-`); ours from `DX-9xxxxx`. A diagnosis is never a subtype of a finding; a family term such as pleural effusion or renal lesion gets a finding node and a paired diagnosis node joined by `MAY_MANIFEST_AS` (S57, which supersedes the cross-label subtyping of S1) |
| **Grouping** | id, name, definition | ours only (`GR-9xxxxx`): the negative-only nodes (`renal abnormality`) of the negation sweep (S8, S29). Her build lists Grouping as unresolved, not rejected |
| **DataElement** | id, name, definition, `select_cardinality` (single or multi, on the element, S63), `bindings` | hers (`DE-`); ours from `DE-9xxxxx` |
| **Value** | id, name, value, definition, `bindings` | hers (`V-`); every value belongs to exactly one element through `HAS_VALUE`, ranked on all values or none |
| **Measurement** | id, name, definition, `quantity_kind`, `permitted_units`, `method` | hers (`MS-`); ours from `MS-9xxxxx`, including the family tops whose method is "not otherwise specified" (S60) |
| **AssessmentScheme** | issuing authority, version, scope, categories | hers (`AS-`) |
| **AnatomicLocation** | the RadLex RID and its label | native RadLex; the anatomic locations overlay supplies sided ids and the unsided, part-of, and contained-by relations (S53) |
| **AnatomicRefinementRule** | the scope it narrows, a taxonomy root, root and descendant inclusion | hers (`ARR-`) |
| **Etiology** · **Modality** · **Subspecialty** | name, definition, `bindings` | hers; they replace our concept rows for etiology, modality, and subspecialty |
| **Concept** | name, definition, `scheme` | ours only (`CN-9xxxxx`): sex, age, and time course, which her build defers (S31) |
| **RelationshipType** | domain, range, inverse, symmetric, props | [`graph/relationships.jsonl`](graph/README.md): hers, widened where a disposition needs it, plus ours |
| **Observation** | a claim in one report | the report plane (§5), not part of the definition graph |

**What changed (S55 to S65).** The earlier text of this section said a subtype carries only what is asserted on it (S3, S13) and that a distinction is either an element or a taxonomy, never both (S30, S46). Under her rules, which the owner took on 16 September, a subtype inherits every element, measurement, and edge of its parent, may add and narrow, and cannot drop (S55); a named subtype is the parent with one value of the parent's element fixed by `HAS_VALUE_CONSTRAINT`, and the element stays on the parent (S56). Measurement is its own type (S39, now hers), and measurements form a taxonomy of their own under a top per family (S60). Cardinality is declared on the element, not at the point of use (S63; S44 is shelved).

Identity metadata every owned node also carries: index codes, contributors, references, exemplar images with rights (all from the current schema). Status *history* lives in the separate event log, not on nodes ([00 §4](./00-current-understanding.md), topic 6).

**AssessmentScheme update (S40–S41):** a scheme has edges to multiple ordinary DataElements, analogous to FindingClass's organization; no assessment-specific descriptor type is needed. The scheme, its dimensions, and their permissible values are different objects. Binding names and any use of Measurements for quantitative components remain separate questions. Older examples that represent assessment schemes as finding definitions are not the current direction; their artifacts remain unchanged.

## 2. Edges — the actual content of the model

**Scope combinations (S48):** a plain list of anatomic scope targets matches any one by default (OR). Explicit combinations must also support matching multiple conditions together (AND). Named anatomy targets remain available; no particular grouping syntax or unlimited Boolean language is selected. Combining conditions is separate from choosing which taxonomy or containment paths satisfy each condition, and does not propagate bindings.

**Direct anatomy bindings (S43), restated by S62:** in her form, a descriptor of a normal structure is a Measurement or DataElement `SCOPED_TO` the anatomy node, and no edge is written on the anatomy node itself (§9). The paragraph as first written: AnatomicLocation can link directly to DataElements and Measurements. A normal anatomical descriptor does not require a FindingClass. This adds an explicit requirement for anatomy-to-Measurement bindings; their relationship name and serialization remain open. It does not create inherited edges or settle new scope traversal rules.

**Binding restriction (S42), qualified by S64 and S65:** narrowing is her `narrow` annotation on `HAS_DATA_ELEMENT`, with enforcement left to tooling; the proposed `narrow_strength` shades it from hint to absolute restriction (S64), and the proposed `added_values` and `value_wording` let a use add values or give class-specific wording without changing the shared element (S65). A narrowing never reduces an element to one value; one value is a subtype's defining condition (S56). The paragraph as first written: a FindingClass's edge to a DataElement may specify that only a subset of the element's permissible values applies to this use. The shared element retains its full domain, and other bindings remain unchanged. This is part of the definition's meaning, not merely a presentation filter; it does not propagate to subtypes. The property name and serialization are not chosen here.

**Cardinality proposal (S44), shelved by S63:** cardinality is declared on the element. The proposal as first written: DataElement carries default selection cardinality, with possible adjustment on an individual binding edge. Whether an adjustment may broaden as well as narrow the default remains open. Selection cardinality is distinct from value ordering, component counts, and required report fields; no serialization or validation behavior is chosen here.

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

Every edge type also takes `status` (`proposed-to-reviewer` or `pending-confirmation`, S73). Retired with the cleanup: `HAS_ELEMENT` (now her `HAS_DATA_ELEMENT`), `member` (her `HAS_VALUE`), `exactMatch` and `closeMatch` (codes are her `bindings` list on the node), `MAY_HAVE_COMPONENT` (her two component edges, S58), `IN_REGION` (region is derived from scope, S66), and `MAY_BE_RELATED_TO`.

Binding-local properties motivate the formalism question ([00 Issue D](./00-current-understanding.md)): the permitted-value subset belongs to the binding, not to either endpoint alone. The older `required` example is invalid under S9. The formal representation remains a separate decision.

**Since 2026-09-02** ([08](./08-worked-examples.md)), kept for provenance; the `RDE2_` ids, `HAS_ELEMENT`, and the `expected` hints it mentions are retired by the cleanup: `INTERPRETED_FROM` runs from any FindingClass or Diagnosis that interprets a measurement, not only from assessments; `HAS_ELEMENT` edges that must be cited carry `RDE2_` ids (the binding-identity question of [06 §4](./06-next-steps.md), resolved); the causal pair carries `typicality` and a proposed `expected` property of value hints; and the canonical form of §6.2 exists as [`graph/`](graph/README.md), read by the validator, the constellation renderer, and the site builder.

### 2.1 Plain values versus formal relationships

The test, applied uniformly: **if the target has its own identity and governance — someone approves changes to it, more than one node points at it, it carries its own codes — it is a node behind a formal relationship. If it is intrinsic data about one node, it is a plain value.** Equivalently: needs its own approval → node; changes with the node → literal.

| Plain values (literal properties) | Formal relationships (edges to nodes) |
|---|---|
| name (`skos:prefLabel`), definition (`skos:definition`) | is-a (`rdfs:subClassOf`); element bindings (`HAS_ELEMENT`) |
| machine value string — the slugified name (11179 *representation*), numeric bounds | element → its value domain (`rdfs:range`); domain → Value (`skos:member`) |
| `entity_type` — closed schema enum, values carry no metadata of their own | anatomic scope; etiology, region, subspecialty, modality, sex, age, time course |
| units — UCUM literal codes | quantity type — a governed shared node that implies the units (her `quantity_kind` is a literal for now) |
| version, status (history in the event log) | index codes — each an entry in her `bindings` list with system, code, the source's own label, the SKOS match, and the release; mapping to an external concept is still a relationship, carried on the node |
| `required`, binding strength, rank, scope kind/strength — properties **on edges** | contributors (`dcterms:contributor`), references, exemplar images |

Two entries sit on the line and are expected to migrate: **typed synonyms** (a label carrying its own type is what SKOS-XL models as a label node) and **measurement method** (a literal until two elements share one, at which point it has become a reusable governed thing and gets promoted — the same force that turned laterality from a DataElement into structure on the AnatomicLocation node).

**Every external code carries its source term, and no code is ever invented.** Codes are looked up (the mechanics are in [`tools/README.md`](tools/README.md)); an `exactMatch` is an exact-label hit, a `closeMatch` is a deliberately broader or narrower concept taken because the graph needs a mapping now, and a node with neither stays unmapped and says so in its note. When RadLex lacks a concept radiologists use, the node records it as a candidate for upstream proposal, the same treatment [04](./04-anatomy-gaps.md) gives anatomy. An anatomic location's only identifier is its RID; a RadLex code is never written beside it, because the RID is the RadLex code (10 S12). A mapping or index code is written as system + code + the term *as that ontology states it* (`SNOMEDCT 427359005 “Solitary nodule of lung (finding)”`, `RADLEX RID28472 “present”`), so a reader can see the right concept was bound without a lookup — the current schema's `display` field, made mandatory. Verifying this for the examples here already caught one error: RID28472 is RadLex's *value* "present", not an element "presence", and it has been moved accordingly.

**Relation names come from existing standards wherever one exists.** This is ontology: is-a is `rdfs:subClassOf`, synonyms are `skos:altLabel`, definitions `skos:definition`, the element-to-value-set relation is `rdfs:range` over an `owl:oneOf` enumeration (what FHIR calls a binding, what ISO 11179 calls an enumerated value domain of permissible values, what LOINC ships as answer lists). Invented names are reserved for genuinely domain-specific edges — `SCOPED_TO`, `MAY_REPRESENT`, `ASSESSED_BY` — and even those should be checked against RadLex's relation set before minting (§[00 §2.4](./00-current-understanding.md)).

---

## 3. The object view: every hub is its gathered edges

A node is best read as **one object gathering its edges**, and the mat draws it that way ([09](./09-mat-and-tree.md)): the object in full, and everything one relationship away as a card in a container named for the relationship. Since the cleanup the mat reads the effective definition, so a subtype shows what it inherits, marked with where it comes from (D36), and a defining value sits as a badge in the title:

![The part-solid pulmonary nodule: attenuation fixed as its defining value, elements and measurements inherited from pulmonary nodule, the solid component it must have](diagrams/mat-part-solid-pulmonary-nodule.svg)

Renal cyst is the same pattern with composition as the categorizing element; simple and complex renal cyst are its defined subtypes:

![The renal cyst mat](diagrams/mat-renal-cyst.svg)

### 3.1 Drilling into an element, a measurement, and an anatomic location

The mats on other hubs replace the object dossiers of August (retired with their specs to the [archive](archive/2026-09-23-interim-specs/index.md), S74). An element's mat shows its values in rank order and every class that binds it, with narrowing marked; a measurement's mat shows its family; an anatomic location's mat shows what is scoped to it, which is how one finds what can be said about a structure (S62).

`presence`, the shared element nearly every class binds (§4):

![The presence element mat](diagrams/mat-presence.svg)

`mean diameter`, her measurement, now under the single-dimension family top (S60), and recommended by pulmonary nodule (S61):

![The mean diameter measurement mat](diagrams/mat-mean-diameter.svg)

`kidney`, with the findings, diagnoses, grouping, and measurement scoped to it and its neighbours in the anatomic locations overlay:

![The kidney anatomic location mat](diagrams/mat-kidney.svg)

## 4. Reuse is in-degree

![Five FindingClasses sharing one presence node](diagrams/element-reuse.svg)

`presence` is one node with one identity. Fix its definition and every class that binds it is fixed; the file-era copy-on-reference question does not exist here ([00 §2.7](./00-current-understanding.md)).

## 5. Two planes: reports point into the vocabulary

![Observations in one report pointing into the vocabulary graph](diagrams/two-planes.svg)

The report plane is the **Patient Context** and the definition plane the **Foundation Context**, the owner's terms (S68); the two-plane picture titles its bands that way (D35). The report line shapes below are specified in the docstring of `tools/render_report.py`; the three fixtures are [pyelonephritis](examples/pyelonephritis.report.jsonl), [pleural effusion](examples/pleural-effusion.report.jsonl), and [the part-solid nodule](examples/part-solid-nodule.report.jsonl). An Observation's `values` are keyed by DataElement id and its `measurements` by Measurement id with number and unit; each element named must be in the subject's effective definition, and a value fixed by a defining constraint may be stated only if it equals the fixed value (S56).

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

The first line is her edge as the loader presents it after our overlay adds the two props. Earlier drafts of this section used `MAY_HAVE_COMPONENT`, retired by S58.

On the IHE side ([`notes/ihe-idr-extract.md` §4](../../notes/ihe-idr-extract.md)), IDR's Hierarchical Target Entity is exactly this case. Its worked example is a pulmonary nodule with solid and non-solid components, encoded with `.hasMember`, which is *untyped*; causation has **no FHIR mechanism yet**. The typed component and causal report edges are both things to raise with IHE as extensions, not things to assume.

This separation leaves vocabulary relationships free to carry identity, provenance, approval status, and strength ([§2](#2-edges--the-actual-content-of-the-model)) without making a report-level assertion an instance of one of them.

---

## 6. Two flat serializations

The graph needs two text forms, doing different jobs:

### 6.1 Review form — for humans (and the agents applying their edits)

Structured Markdown, one file per FindingClass, generated from the graph. (Not built yet; the sample below predates the cleanup and keeps its older ids and element names.) Committee members read and redline it; an LLM agent turns accepted redlines into graph mutations. It is lossy-friendly: prose order and formatting carry no meaning.

```markdown
# pulmonary nodule — FindingClass FC-000123 · finding · v1 (proposed)

**Definition.** A rounded or oval opacity within the lung parenchyma measuring
less than 30 mm (larger is a mass; below ~6 mm, a micronodule).
**Synonyms.** lung nodule · SPN *(abbreviation)* · pulmonary node *(deprecated)*

**Anatomic scope.** lung (RID1301) — structure, **required**

## Elements
| element | binding | required | notes |
|---|---|---|---|
| presence | → existing RDE2_000001 | yes | |
| attenuation | **defined here** RDE2_000015 | | drives Fleischner and Lung-RADS |
| size (mean diameter) | → existing RDE2_000014 | | Fleischner convention: mean of long and short axis |
| margin | **defined here** RDE2_000031 | | spiculated margin is the discriminating value here |

### attenuation — new element RDE2_000015 · categorical
Attenuation class of the nodule on CT, per Fleischner usage.
| value | id | definition |
|---|---|---|
| solid | .0 | Homogeneous soft-tissue attenuation that obscures the underlying lung parenchyma. |
| part-solid | .1 | Both ground-glass and solid components. |
| ground-glass | .2 | Hazy increased attenuation that does not obscure vessels or bronchial walls. |

### margin — new element RDE2_000031 · categorical
Character of the nodule's interface with surrounding lung.
| value | id | definition |
|---|---|---|
| smooth | .0 | Well-defined, regular interface. |
| lobulated | .1 | Undulating contour from uneven growth. |
| spiculated | .2 | Linear strands radiating into the parenchyma; suspicious. |
| ill-defined | .3 | Margins cannot be clearly traced. |

## Relationships
- subtype of **nodule**
- may represent **lung cancer**
- assessed by **Fleischner recommendation** (incidental) and **Lung-RADS category** (screening)
- occurs with **pleural effusion**

## Clinical context
Body region: chest · Subspecialty: CH · Modalities: CT, XR
Etiologies: neoplastic (benign, malignant), inflammatory (infectious), congenital
Sex: neutral · Ages: all · Course: years; progressive or stable

## Codes & evidence
RADLEX RID50149 “pulmonary nodule” · SNOMEDCT 427359005 “Solitary nodule of lung (finding)”
MacMahon H, et al. Radiology 2017;284(1). doi:10.1148/radiol.2017161659
[Radiopaedia — pulmonary nodule](https://radiopaedia.org/articles/pulmonary-nodule-1) ·
[Radiology Assistant — Fleischner 2017](https://radiologyassistant.nl/chest/plumonary-nodules/fleischner-2017-guideline) ·
[Wikipedia — lung nodule](https://en.wikipedia.org/wiki/Lung_nodule)
```

### 6.2 Canonical form — for machines and diffs

Since the cleanup the canonical form is two files' worth of one shape (S69, S73; the full rules are in the [graph README](graph/README.md)). **The base** is the reviewer's definition graph, `alpha/graph/definition-graph.json`, read-only here. **Our additions** are JSON Lines in `graph/`, in her line shapes: a node is `{"node": "<Type>", "id", "name", ..., "version"}`; an edge is `{"node": "Edge", "id", "edge", "from", "to", "props", "version"}`. An addition may add a node, add an edge, or overlay props onto one of her edges by `(edge, from, to)` with `"overlay": true`; it never removes, renames, or shadows anything of hers. Our ids come from reserved blocks in her prefixes (`FC-9xxxxx` and so on, S72); the `RDE2_` space is retired. Lines from `graph.py dump`, the merged graph:

```jsonl
{"edge":"HAS_COMPONENT","from":"FC-000007","node":"Edge","overlay":true,"props":{"min_count":1,"status":"proposed-to-reviewer"},"to":"FC-000009"}
{"edge":"MAY_PROGRESS_TO","from":"FC-000005","id":"EDGE-900201","node":"Edge","props":{"note":"Identity-preserving: the same lesion, re-reported as the sibling class when it crosses the size boundary (S67).","status":"proposed-to-reviewer"},"to":"FC-000017","version":{...}}
{"id":"MS-900001","method":"not otherwise specified","name":"single spatial dimension, method not otherwise specified","node":"Measurement","permitted_units":["mm","cm"],"quantity_kind":"length","status":"proposed-to-reviewer",...}
{"edge":"SUBTYPE_OF","from":"MS-000012","id":"EDGE-900105","node":"Edge","props":{"status":"proposed-to-reviewer"},"to":"MS-900001","version":{...}}
{"edge":"HAS_MEASUREMENT","from":"FC-000005","id":"EDGE-900108","node":"Edge","props":{"recommended":"MS-000003","status":"proposed-to-reviewer"},"to":"MS-900001","version":{...}}
```

(`{...}` and `...` elide the version block, bindings, and definition.) Our files are deterministic: nodes sorted by id, then edges by `(edge, from, to, id)`, keys sorted, compact separators; `graph.py normalize` writes exactly this and the checker fails on drift, so a diff is always a semantic diff ([00 §7.3](./00-current-understanding.md)). Her file is never rewritten. Where examples are authored in the longer term, her Python specification or our lines, is still open with her (S71); either can generate the other.

## 7. Canonical DataElements

Kept for provenance; the shared elements now in use are hers (`presence` DE-000001, `interval change` DE-000015, `amount` DE-000016, `extent` DE-000019, `severity` DE-000020), and sizes are her Measurements under the family tops (S60). Where the list below says "possible" for presence, her presence element has present, absent, indeterminate, and unknown. The committee's draft reusable-element list ([committee notes](../../notes/committee-notes-extract.md)) as shared nodes — OIFM seeds `presence` and `change from prior`; this is the superset the committee sketched:

| Canonical element | Kind | Notes |
|---|---|---|
| presence | categorical | present / possible / absent / indeterminate / unknown — `possible` covers every hedged positive |
| change from prior | categorical | new / increased / stable / decreased / resolved |
| size (1D long axis) · (1D short axis) | quantitative | `quantity_type: length` |
| size (3D) | quantitative, 3 components | decided: quantity type with components, not a grouping ([00 §8 Decided](./00-current-understanding.md)) |
| size (volume) · size (qualitative) | quantitative · ordinal | |
| attenuation (CT) · signal intensity (MR) · echogenicity (US) · density (XR) · uptake (NM) | per-modality family | the committee's "color" examples |

*Laterality is deliberately absent* — carried by the AnatomicLocation node. Location in general is likewise not a canonical element: it is the Observation's AnatomicLocation pointer ([00 §1.3](./00-current-understanding.md)). There may be data elements that express *more precise* location than the anatomic location codes permit — position within a structure, relation to a landmark — but those are ordinary elements defined where needed, not canonical ones. The committee's canonical **grading scales** (mild/moderate/severe and kin) are shared **elements** — one `severity` bound by every class that grades — since values belong to exactly one element.

**Surfaced by source review** (Radiopaedia, Radiology Assistant, Wikipedia, 2026-08-20; full findings in [`notes/source-review-2026-08-20.md`](../../notes/source-review-2026-08-20.md)), candidates for the canonical list:

| Element | Kind | Why |
|---|---|---|
| composition / attenuation class | categorical | solid · part-solid · ground-glass; the primary branch point of Fleischner and Lung-RADS |
| calcification pattern | categorical | benign patterns (diffuse, central, laminated, popcorn) vs. suspicious (eccentric, stippled) |
| shape (taller-than-wide) | categorical | the highest-weighted single ACR TI-RADS discriminator |
| echogenic foci | categorical, **multi-select** | TI-RADS values co-occur and score **additively** — evidence that `max_selected > 1` with per-value weights is a real requirement, not an edge case |
| significant interval growth | shared primitive | Lung-RADS (≥1.5 mm) and TI-RADS (≥20% in ≥2 dimensions, or ≥50% volume) both define it — one reusable definition, parameterized, rather than per-finding prose |

A vocabulary trap worth encoding from the TI-RADS margin descriptors: *ill-defined* scores as benign while *lobulated/irregular* scores as suspicious — value definitions must make such near-synonyms unconfusable.

One etiology-vocabulary gap: most thyroid nodules are **hyperplastic/colloid**, which the OIFM etiology code list cannot express (nearest is `idiopathic`). The list needs a value for hyperplastic/physiologic processes.

## 8. Deliberately left out

- **Status history / event log** — separate governance schema ([00 §4](./00-current-understanding.md), topic 6); nodes keep only `version` and `current_status`.
- **`grouping` / `recommendation`** — not entity types ([01 §5](./01-what-the-vocabulary-must-express.md)).
- **Cardinality/conditionality between elements** — template layer, deferred ([00 §4.1](./00-current-understanding.md)).
- **`question`** — the current schema's per-element prompt ([00 §3.2](./00-current-understanding.md)) is presentation, not semantics; it belongs to the template/grammar layer and is not carried into the vocabulary.
- **OIFM's embedded-attribute file shape** — attributes decoupled; the binding edge carries what OIFM puts on the attribute.

## 9. Normal structures: descriptors scoped to the anatomy, no FindingClass

The proposal of [01 §3.1](./01-what-the-vocabulary-must-express.md), now in the reviewer's form (S62, restating S43): a descriptor of a normal structure is a Measurement or DataElement created here and `SCOPED_TO` the RadLex anatomy node, with no owning finding and no edge written on the anatomy node. Discovery of what can be said about a structure is a query over what is scoped to it, which is what the anatomic location's mat draws (§3.1).

Her renal length (`MS-000012`) is scoped to the kidney; the common bile duct caliber of the retired location spec became our `MS-900004`, scoped to `RID199` and placed under the single-dimension family top:

```jsonl
{"id":"MS-900004","method":"Maximal inner diameter, measured perpendicular to the long axis, distal to the cystic duct insertion.","name":"common bile duct caliber","node":"Measurement","permitted_units":["mm","cm"],"quantity_kind":"length","status":"pending-confirmation",...}
{"edge":"SCOPED_TO","from":"MS-900004","id":"EDGE-900109","node":"Edge","props":{"kind":"specific","status":"pending-confirmation","strength":"required"},"to":"RID199",...}
{"edge":"INTERPRETED_FROM","from":"FC-000032","id":"EDGE-900433","node":"Edge","props":{"status":"pending-confirmation"},"to":"MS-000012",...}
```

Renal enlargement is read from the kidney-length measurement (the last line; S62 retargets it from the old kidney length binding). An Observation of the left kidney's length satisfies the measurement's kidney scope by walking the overlay's unsided relation from `RID29663` to `RID205` (S53); nothing is copied onto the sided node. The earlier form of this section, with `HAS_ELEMENT` edges from the anatomy node and a reified binding for `INTERPRETED_FROM` to target, is superseded; the retired spec is in the [archive](archive/2026-09-23-interim-specs/index.md).

## 10. Next up

**Done in part (23 September).** Modality, subspecialty, and etiology now point at her nodes; region is derived (S66); sex, age, and time course point at our `CN-9xxxxx` concepts. The paragraph as first written: **First: context metadata becomes real edges to real nodes.** Every `metadata` entry in the specs (`US`, `head & neck`, `neoplastic : potential`, `sex-neutral`, `all ages`, the time course) is today a free-text name and type string. In the model they are edges to shared concept nodes. **Preferentially the node is RadLex's**: the edge for US points at RadLex's ultrasound concept (a RID), not at a node we mint; likewise modalities, subspecialties, and body regions, which RadLex already carries. The mappings from that node to DICOM and SNOMED then belong on the RadLex node, and where RadLex lacks them we propose them upstream, exactly as AnatomicLocations.org does for anatomy ([00 §2.6](./00-current-understanding.md), [05](./05-radlex-baseline.md)). Only where RadLex has no concept (likely etiology, age stage, sex specificity, time course) do we mint `RDE2_` nodes, seeded from OIFM's lists ([`notes/oifm-metadata-fields.md`](../../notes/oifm-metadata-fields.md)) and proposed to RadLex in turn. That also retires the `(?) missing Etiology value` hack: the missing value becomes a proposed node. Specs, renderer, canonical form, and the §2 edge table all change accordingly.

### Then, examples

1. **pulmonary nodule** — drafted here
2. **thyroid nodule** — spec written; exercises scope + granularity ([01 §2.4](./01-what-the-vocabulary-must-express.md))
3. **upper abdominal abnormality** — negation propagation over `SUBTYPE_OF` ([00 Issue A](./00-current-understanding.md))
4. **common bile duct** — drafted in §9 as bindings on the location; next: a kidney example to exercise laterality applicability, and an artery example once structure-type bindings are possible
5. **part-solid pulmonary nodule with a solid component**: now her classes with the proposed minimum count, and the first report fixture of the book of report patterns (S70); originally: `MAY_HAVE_COMPONENT` in the vocabulary, `HAS_COMPONENT` between two Observations in the report, the component carrying its own size
6. **acute pyelonephritis** — a `diagnosis` constituted by a constellation: striated nephrogram, renal enlargement, perinephric fat stranding, with renal abscess as a complication (`MAY_CAUSE`) and hydronephrosis as an associated finding. Exercises the multi-finding diagnosis question ([02 Q4/Q5](./02-review-questions.md)), `MAY_REPRESENT` from each driving finding, and kidney location bindings (enlargement is `kidney HAS_ELEMENT length` beyond normal — §9 and a FindingClass meeting in one case)
7. **lung cancer staging** — separate the **stage** (an `assessment`, with T, N, and M as `COMPONENT`s that are themselves assessments) from the **findings that drive it**: the primary mass (size, invasion → T), lymphadenopathy by station (→ N), malignant effusion and distant lesions (→ M). Each stage component is `INTERPRETED_FROM` specific finding bindings, never restating their values. Exercises the measurement/interpretation separation of [01 §4](./01-what-the-vocabulary-must-express.md) at scale, nested assessments, and the reified-binding targets of §9

Candidate source material: the corresponding OIFM models, brought over as drafts ([00 §5.1](./00-current-understanding.md)).
