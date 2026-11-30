---
type: Analysis
title: Structural Comparison of the Alpha and the Working Discussions
description: Structural proposals to discuss within the reviewer's alpha foundation, with historical implementation evidence, explicit decision provenance, incremental export suggestions, and separate presentation and clinical-content backlogs.
tags: [next-gen-schema, structure, comparison, anatomy, semantics]
status: draft
generated: { by: ["codex/gpt-6", "codex/gpt-5.6-sol", "codex/gpt-5.6-luna"], at: 2026-09-15 }
sources:
  - id: structural-decisions
    resource: /docs/plans/2026-09-14-structural-decision-agenda.md
    title: Owner working positions through S51, including scope families and corrected agenda scope, 15 September 2026
  - id: direction
    resource: /docs/plans/2026-09-14-alpha-structural-analysis.md
    title: Owner-directed structural analysis plan, 14 September 2026
  - id: alpha
    resource: https://github.com/RSNA/ACR-RSNA-CDEs/tree/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha
    title: The reviewer's alpha at the exact reviewed commit
  - id: decisions
    resource: /docs/next-gen-schema/10-decision-record-2026-09-02.md
    title: Working decision record, including subsequent decisions S31–S37
  - id: libraries
    resource: /docs/plans/2026-09-13-definition-libraries.md
    title: Proposed definition-library plan, 13 September 2026
  - id: anatomy-axis
    resource: /docs/next-gen-schema/11-anatomy-axis.md
    title: Current anatomy substrate, decisions, and requests
  - id: anatomy-exchange
    resource: /notes/review-exchange-2026-09-13-extract.md
    title: 13 September exchange reporting the anatomy refactor and agreeing the overlay approach
  - id: owl-primer
    resource: https://www.w3.org/TR/owl2-primer/
    title: W3C OWL 2 Primer, class hierarchies and property restrictions
  - id: owl-syntax
    resource: https://www.w3.org/TR/owl2-syntax/
    title: W3C OWL 2 Structural Specification, annotations and entity types
  - id: skos
    resource: https://www.w3.org/TR/skos-reference/
    title: W3C SKOS Reference, mapping properties
---

# Structural Comparison of the Alpha and the Working Discussions

**Written 15 September 2026** against the reviewer's alpha at commit `ae08188534fd59f1f38ed49e327355782c14bd9b`, whose four commits only add `alpha/`; each comparison's **Our position** states the owner's position as it now stands in the [decision record](10-decision-record-2026-09-02.md). The alpha evidence describes that snapshot.

The reviewer's implementation approach is the foundation going forward (S38). This analysis identifies the structural contracts we need to agree on within that foundation. It does not propose returning to a separate prototype, select clinical definitions, or implement a presentation redesign.

The owner set three tracks on 14 September: **structure first**, clinical content in a separate thread, and later adaptation of the reviewer's presentation layers toward the preferred **mat-based definition view**. Anatomic Locations is a priority within structure. Adoption of the implementation approach does not silently settle each semantic choice inside it.

## 1. Reading the evidence

**Where things stand.** The [reviewer's reply](../../notes/reviewer-reconciliation-response-2026-09-16.md) reports native RadLex consumption, unvetted generated JSON, and open rather than rejected designs for several mechanisms. The owner's dispositions go with her approach on inheritance (S55), named subtypes fixing a value of the parent's element (S56), separate finding and diagnosis taxonomies with paired nodes (S57), and two component edges (S58), each with qualifications; the [reconciliation process](../plans/2026-09-15-reconciliation-process.md#3-current-status-and-historical-claim-level-diff) tracks them. None of the owner's positions is agreed with her until she says so (S49): this is a discussion of how to improve her foundation, not a compliance audit, and an alpha omission is an opportunity to discuss, not proof of an incorrect implementation. The alpha's absence of a later requirement is often a chronological gap, not evidence that she rejected it. Measurement nodes, sided locations on Observations, and absence as a presence value are existing answers, not open structural questions (S51); OWL mapping, export metadata, and verification details are later implementation work.

**Anatomy.** The [13 September exchange](../../notes/review-exchange-2026-09-13-extract.md) reported an anatomy refactor that was not on the upstream branch when this was written, so the anatomy findings below describe the snapshot. The current anatomy position is in [The Anatomy Axis](11-anatomy-axis.md): RadLex ids only, with no anatomy defined by the CDE project (S120, S121).

Evidence is classified as:

| Status | How to read it |
|---|---|
| Owner decision | Historical instruction or owner–assistant acceptance; cite its number and scope. Not automatically a shared integration agreement (S49). |
| Shared agreement | Explicit agreement with the relevant collaborators; do not infer this from a prototype choice or owner preference. |
| Working direction | A documented requirement or proposed model without equally strong owner provenance. |
| Open decision | Alternatives remain unresolved; neither implementation settles the question. |
| Alpha behavior | What code or the reviewed artifact does, even when prose says otherwise. |
| Internal mismatch | Alpha paths disagree, or an artifact does not express the documented contract. |

The following source keys identify exact files in the reviewed commit. Line numbers in the dossiers refer to those files; local discussion links refer to the current working documents.

| Key | Source |
|---|---|
| **S** | [Authored specification, `scripts/spec.py`][spec] |
| **J** | [Graph and consumer JSON generator, `scripts/build_json.py`][json] |
| **O** | [OWL generator, `scripts/build_owl.py`][owl] |
| **A** | [Anatomy extractor, `scripts/build_anatomy.py`][anatomy] |
| **G** | [Committed definition graph][graph] |
| **C** | [Committed aggregate consumer shapes][compiled] |
| **E** | [Graph evaluator, `scripts/evaluate_graph.py`][evaluator] |
| **V** | [Terminology verifier, `scripts/verify_codes.py`][verifier] |
| **P** | [Reasoner probes, `scripts/build_probes.py`][probes] |

## 2. What the implementation already gives us

The foundation is substantial: a Python specification, imported anatomy, a cross-referenced definition graph, flat consumer shapes, OWL serializations, generated documentation, and explicit probes. The reviewed graph contains 45 FindingClasses, 25 Diagnoses, 37 DataElements, 16 Measurements, 226 AnatomicLocations, and other vocabulary nodes: 553 nodes and 1,126 edges overall. Forty-five per-finding shapes are emitted.

Several principles align well with the discussions: shared elements have identity; their values belong to that element; patterns are authoring guidance; measurements carry methods; relationships have direction and properties; imported terminology is distinguished from local content; consumers receive generated representations. These should inform the analysis without assuming every current field or transformation is settled.

The implementation is **not yet one lossless path from a canonical graph to every output**. The JSON and OWL builders independently interpret the Python specification. The flat JSON compiler receives the graph but also reads element, measurement, and assessment information from specification structures. The visualization/documentation paths consume additional Turtle snapshots. This architecture can be developed further; its semantic parity needs an explicit contract.

```mermaid
flowchart LR
  S[Python specification] --> J[Definition JSON graph]
  S --> O[OWL generator]
  A[Imported anatomy] --> J
  A --> O
  J --> C[Flat JSON compiler]
  S --> C
  O --> T[OWL artifacts and probes]
  C --> F[45 finding shapes]
```

The extra specification input to the flat compiler is consequential: generating JSON does not yet prove that a consumer possessing only that JSON can recover the same definition. The diagram describes the core generation paths, not a proposed replacement architecture.

## 3. Structural decision map

| ID | Decision area | Principal difference or gap | Prior authority |
|---|---|---|---|
| ST01 | Taxonomy and definition bindings | Alpha compiles inherited definition relationships. | S55: go with her inheritance; authoring must show what a parent change reaches |
| ST02 | Applicability, existence, and reporting | Alpha uses existential OWL restrictions for applied elements; catalog applicability and report completeness need separate meanings. | Owner S9; formal mapping open |
| ST03 | Finding/diagnosis/grouping types | Alpha makes finding and diagnosis classes disjoint. | S57: her rule, with paired finding and diagnosis nodes; Grouping ours (S8, S124) |
| ST04 | Potential relationships and inference | “Non-inference-bearing” flags do not neutralize OWL restrictions. | Standing-potential framing in 07; S21–S22 |
| ST05 | Components | Alpha's qualitative component structure. | S58: her two edges, with a proposed minimum count; S84 shared components |
| ST06 | Anatomy source and identity | Alpha extracts a RadLex subset with local wrappers. | S12, S53, S120, S121: RadLex ids; the overlay as her configured source; no CDE-defined anatomy |
| ST07 | Anatomy relations and scope | Scope kinds, containment, partonomy, taxonomic applicability, and refinement differ across code paths. | S20, S31, S48, S99, S127; detailed rules open |
| ST08 | Laterality and normal-anatomy attributes | Alpha offers a laterality element and measurement-owned scope. | S20, S51 sided locations; S62 her measurement-owned scope; S106 |
| ST09 | Elements, measurements, and assessments | Alpha has separate node families. | S39 to S41, S60, S61, S86, S97, S119 |
| ST10 | Value sets and restrictions | Alpha narrows consumer choices, uses OWL value classes, and treats some restrictions as advisory. | S39, S42, S45, S47, S56, S63 to S65 |
| ST11 | Standard clinical metadata | Alpha has selected dedicated types but omits several of the seven agreed dimensions and diagnosis export fields. | Owner S10–S11, S31 |
| ST12 | Canonical and published contracts | Alpha describes OWL as internal only; JSON and OWL are now intended deliverables consumed directly. | Owner/constraint S36 |
| ST13 | Identity and lifecycle | Sequential generated edge IDs and build-time version metadata are not a durable identity/version contract. | S72 her prefixes with reserved blocks; lifecycle open |
| ST14 | Terminology bindings | Rich anchoring machinery exists; release identity, match semantics, post-coordination, and artifact parity need tightening. | Code-lookup policy; source ownership direction |
| ST15 | Definition/observation boundary | Alpha tests definition logic but does not establish the report-consumption contract. | S19 to S22, S29, S82, S101, S104, S136 |
| ST16 | Authoring guidance and evidence of correctness | Some lints encode stronger rules than agreed; passing checks cover less than their names suggest. | Owner S7, S35; S36 parity constraint |

## 4. Detailed comparisons

### ST01. Taxonomy and definition-binding propagation

**Our position.** Go with the reviewer's inheritance (S55): a subtype carries every element, measurement, and edge of its parent, may add and narrow, and cannot drop. The owner's one concern is a requirement on tooling: a change to a parent class reaches every subtype, so authoring must show what a parent change reaches. Applicability checks over the taxonomy (S20) are the same operation.

**Alpha.** S:2199–2207 returns only directly authored content, but J:264–266 marks subtype edges `inheritance: "strict"`, and J:429–488 walks the ancestor chain when compiling shapes, including incoming diagnostic and causal relationships targeting ancestors. O:732 and O:759–834 express class inheritance and restrictions. The committed shapes contain **39 inherited element entries and 25 inherited measurement entries across 10 shapes**. This is executable behavior, not merely the label `inherited_from`.

**Decision to resolve.** How inherited bindings map to OWL: the current mappings of element applicability, scope, and potential relationships to OWL restrictions need an explicit semantic justification.

**Acceptance probe.** Give parent A one element, scope, modality, and potential relationship; give subtype B none of its own. B's effective definition carries all four, marked as inherited; B may narrow A's values but cannot drop the element; and a change to A lists B among what it reaches. Run against JSON, OWL-facing queries, and the future access libraries.

### ST02. Separate applicable attributes, logical existence, and stated values

**Status:** OWL-mapping work for later (S51).

**Discussion.** S9 says there is no required element. S4 says node types impose no reporting obligations. The definition tells consumers what can characterize a finding; a report says which values were stated.

**Alpha.** O:759–776 and O:910–912 translate applied elements and measurements into existential restrictions. If a clinical entity belongs to that class, some filler exists for each restricted property in every satisfying OWL interpretation. Missing explicit RDF values do **not** by themselves violate the ontology: OWL can satisfy an existential with an unnamed filler. The [OWL primer][owl-primer] distinguishes logical existence from syntactic completeness.

**Why it matters.** A property that applies to a definition, a property an entity necessarily has, and a property recorded in a report answer different questions. If the ontology models report assertions, inferred fillers are especially liable to be mistaken for recorded data. If it models clinical entities, the same axiom has a different reading. Neither reading is made safe merely by hiding an “inherited” label.

**Decision to resolve.** Define `HAS_DATA_ELEMENT` and `HAS_MEASUREMENT` as catalog applicability, clinical necessity, or another explicit relation. Identify the OWL representation appropriate to that meaning. Report completeness must remain a separately named concern.

**Acceptance probe.** A report that states an entity but supplies no optional attribute remains a valid partial report. Querying recorded values returns none. A reasoner must not cause an unstated value or observation to appear in the consumer output. Test explicit absence, missing data, and an unknown value separately.

### ST03. Treat node labels and taxonomic membership deliberately

**Our position.** The reviewer's rule (S57): a diagnosis is never a subtype of a finding. A family term used both as an observation and as a conclusion gets a FindingClass and a paired Diagnosis joined by `MAY_MANIFEST_AS` at obligate typicality. Node types carry no reporting obligations (S4). Grouping is ours, a narrow node type for the negative-only nodes (S8); a grouping covers its subtypes and may have two parents (S123, S124); its use is to be stated absent (S29, S82).

**Alpha.** O:445–446 declares FindingClass and Diagnosis disjoint, and the probe set expects a finding that is also a diagnosis to be unsatisfiable, which matches S57. `OCCURS_WITH` has a same-type lint, which matches her rule that co-occurrence relates two findings or two diagnoses.

**Decision to resolve.** Where Grouping participates in her types and serializations, without assuming a closed-world negation sweep.

**Acceptance probe.** A grouping stated absent at a location is queryable as denying each of its subtypes there, and an `EXCEPT` relation removes one Observation from the denial, across every serializer and query interface.

### ST04. Make “may” and “non-inference-bearing” mean what consumers expect

**Status:** export-mapping work for later (S51).

**Discussion.** 07 describes class-level potentials, not assertions that particular findings or diagnoses must occur. S21 separates a radiologist's report-level interpretation from those standing potentials. S22 declines an obligatory pointer from a report relationship to its definition counterpart.

**Alpha.** O:887–902 emits existential restrictions for manifestation, causation, progression, and co-occurrence. `inferenceBearing: false` and `epistemic` are custom annotations. They document an intention but do not disable the semantics of the surrounding OWL axioms. The [OWL structural specification][owl-syntax] explicitly separates annotations from logical meaning.

The precise issue is not that `mayCause` necessarily means an actual cause: a domain-specific potential relation could have that name. It is that an existential then entails a related target individual in each interpretation, and the inverse/symmetric/property restrictions retain their ordinary logical consequences. This differs from an independently governed statement connecting two definition records. Typicality and specificity annotations do not modify those quantifiers.

**Decision to resolve.** Choose a representation for potential relationships and their properties; say which parts are logical axioms and which are definition data. Write separate contracts for inverse lookup, subtype applicability, causal direction, and actual report relationships. Keep progression open where temporal identity is unresolved.

**Acceptance probe.** Record “A may manifest as B” with a strength annotation, then state an A observation. No B observation should be fabricated. A definition query from B can find A with the original relationship ID, direction, and strength. Repeat for causation and symmetric association.

### ST05. Proposed component counts and container scope

**Our position.** The reviewer's two edges (S58): `HAS_COMPONENT`, the whole must have the part, and `COMPONENT_OF`, the part occurs only in that whole. Proposed to her: a minimum count on `HAS_COMPONENT`, with no maximum until a use appears, and the question whether `COMPONENT_OF` is satisfied by subtypes of its target. Some components are shared across wholes: one solid component serves both the part-solid nodule and the part-solid mass (S84).

**Alpha.** S uses a `components` list with qualitative strength, a singular `component_of`, and a separate `component` flag. J:296–308 exports `strength` and `direction`; J:493–519 compiles a single container reference. O declares `componentOf` functional and inverse to `hasComponent`, and represents components with existential restrictions (O:799–804). An existential whole-to-part link supplies a minimum of one, not a general min/max count. Functionality in the inverse direction supplies at most one whole per component; it neither defines a family scope nor says how many components a whole can have.

**Decision to resolve.** The minimum count's field and its meaning; whether `COMPONENT_OF` is satisfied by subtypes of its target; how one component class serves more than one whole (S84). Keep ontological counts separate from how many components a partial report happens to mention.

**Acceptance probes.** A whole with a minimum count of one is valid with no component mentioned in a report: omitting a description does not assert nonexistence. A component whose `COMPONENT_OF` target is a parent class is accepted on a subtype of that parent if, and only if, the agreed rule says so.

### ST06. Build anatomy on the agreed substrate and preserve ownership

**Our position.** Anatomic locations are RadLex ids (S12). The anatomic locations data behind the `anatomic-locations` package is the reviewer's configured source, an overlay on RadLex whose compound sided ids are used as they are until RadLex has real ones (S37, S53); RadLex 4.4 has taken in its classes. The CDE project defines no anatomic structures or relations of its own: what RadLex lacks is a RadLex change request, never a local node (S111, S120, S121). S20 requires sided and unsided anatomy to relate taxonomically.

**Alpha.** A extracts selected RadLex seeds, their hierarchy, relation targets, and local additions. It reads a machine-local OWL file/cache (A:33–34, 73–80), while S declares release `4.3`; a release label is present, but this path does not establish a content-pinned input. J creates local `AL-` identifiers alongside RID bindings; O uses local anatomy IRIs. This is an implemented imported-anatomy module, but it does not yet implement the selected Anatomic Locations dependency and its richer relation/variant structure.

**Decision to resolve.** Separate the external anatomy resource from the referencing layer; there are no local extensions (S121). Agree which identifier is canonical in stored definitions, exports, and library queries, and how an unresolved/temporary anatomy identifier is reconciled when RadLex supplies one. Specify the pinned releases needed to reproduce a definition's anatomical meaning.

**Acceptance probe.** Resolve the same anatomy reference through an authored definition, JSON, OWL, and the access library. It returns one source identity and its provenance. Upgrading an anatomy release must not silently turn an identifier into another location or alter previously pinned definition semantics.

### ST07. Keep taxonomy, partonomy, containment, and applicability distinct

**Our position.** Plain scope lists match any one target by default (OR), with explicit combinations supporting multiple conditions together (AND) (S48); a finding may have more than one scope, all of which hold (S99). To be brought to the reviewer (S49).

**Discussion.** S31 names anatomic scope as either a place or a kind of structure. S20's sided-to-unsided example is taxonomic applicability. A structure-type scope admits any instance of the type and any part of one, a bone lesion in the cortex or the marrow, which is what it adds over a class scope (S127). A combined `SUBTYPE_OF`/`PART_OF` closure is not an agreed rule for every scope kind.

**Alpha.** `specific`, `region`, and `class` are different scope kinds. The anatomy extractor distinguishes imported partonomy senses and spatial containment; O keeps `containedIn` outside the `scopedToRegion o partOf` chain. However, J's refinement walk combines is-a, part-of, and local edges without distinguishing relation semantics (J:57–81), and S's scope lint also combines those paths (S:2235–2261). JSON has no literal `CONTAINED_IN` edge: it encodes containment as `PART_OF` plus `props.sense: "containedIn"` (16 observed edges; J:124–129), whereas OWL uses a separate property. O:300–306's comment says containment is not imported, yet O:312–322 and O:375–377 declare and emit it. These are internal representation/documentation mismatches, not evidence that containment was entirely lost.

**Questions for discussion.** Consider a relation-by-relation applicability table covering paths, direction, identity, and incomplete anatomy. Bring forward the owner's preference for default any-match lists and explicit all-match conditions, keeping combination logic distinct from traversal rules. Distinguish derived body-region facets from source assertions and evidence of scope satisfaction. Discuss refinement by both structure kind and containing anatomy.

**Acceptance probes.** A sided organ satisfies its unsided class scope; a part is not automatically a subtype of its whole; a structure contained in a region is not automatically part of it; a refinement of the right kind but in the wrong organ fails applicability; missing taxonomy yields an explicit unresolved result rather than assumed success. Compare containment predicate, direction, provenance, and exclusion from partonomy closure across JSON and OWL. These are proposed semantic tests for agreement, not newly adopted rules.

**Scope-combination acceptance probe (S48, for ST07).** A candidate satisfying A but not B matches a plain list [A, B] and does not satisfy an explicit requirement to match both A and B. A candidate satisfying both matches either form. Preserve this distinction across every promised representation; this is a future check, not a claimed current test result.

### ST08. Locate laterality and normal-structure descriptors consistently

**Our position.** Laterality is carried by the location: an Observation names a sided anatomic location (S20, S51), and there is no laterality element. A descriptor of a normal structure takes the reviewer's form, a Measurement or DataElement `SCOPED_TO` the anatomy node with no edge written on the anatomy node (S62); in a report the structure itself is the Observation's subject (S106). No abnormal finding is needed to report a normal measurement (S43).

**Alpha.** S:746–760 defines a laterality DataElement, including bilateral. Anatomical scope may also point to pre-coordinated sided anatomy. O:676–683 explicitly presents measurement-owned scope as an alternative to anatomy-originating measurement bindings; the committed graph has one scoped Measurement, renal length. Its scope survives in the graph but is omitted from compiled measurement entries (J:545–552). The alpha acknowledges that a bilateral value does not resolve whether the report describes one entity or two.

**Implementation probes.** A normal-anatomy measurement is representable without a FindingClass. An unsided measurement definition applies to a sided location through an agreed taxonomic path. Check side/landmark handling against the existing Observation model when implementation work resumes.

### ST09. Decide what separates DataElement, Measurement, and AssessmentScheme

**Our position.** Measurement and DataElement are distinct definition types (S39). Measurements form families, each under a top that states no method; specific measurements below it fix a method, and a report value whose method is not stated is recorded at the top (S60, S61); mean diameter is a diameter (S119). AssessmentScheme is a definition type of its own whose axes are ordinary DataElements, as a FindingClass's are (S40, S41): AJCC lung cancer staging is one scheme with T, N, M, and stage group as elements of the scheme (S97). The rule that computes a stage is never in the definitions (S86). Multi-component measurements are an idea the owner puts forward for discussion, not a proposal.

**Alpha.** Categorical DataElements, quantitative Measurements, and AssessmentSchemes are independent types. Measurements have quantity kind, units, method, optional component measurements, and derivation links (J:175–190; O:652–683). The current Measurement node shape does not declare a numeric datatype or bounds; OWL carries units and method as annotations. This describes the measurement definition but does not yet specify a typed numeric consumer contract. Assessment schemes have their own authority, version, scheme scope (`observation` or `exam`), and categories (J:192–204; O:685–713). Their separate authored `applies_to` field is not exported. Category records are embedded in JSON and separate classes in OWL. `INTERPRETED_FROM` has no counterpart; `DERIVED_FROM_MEASUREMENT` connects quantitative definitions, not an interpretation to its input binding.

The assessment mapping also repeats ST02's distinction: an applicable scheme becomes `assessedBy some Scheme` on each finding instance (O:777–778), and every scheme instance must have some category filler for **each** category (O:685–713). This is a logical existence model, not merely a list of available schemes and permissible categories. The contract must explain whether a scheme individual denotes a catalog object, an assessment event, or something else; 07 places selection of the applicable scheme in study/exam context.

**Acceptance probes.** A Measurement with no specified method remains valid and round-trips without acquiring a default method. Explicitly supplied methods remain distinguishable even when units match, as distinct measurements within one family (S60). A numeric fixture preserves its declared datatype, bounds, units, missingness, and special-value policy through each promised consumer interface. A raw numeric report does not acquire an ordinal interpretation. Two assessment versions can coexist and an observation can identify which it used without acquiring assessments under every available scheme. A category has a stable machine reference across all deliverables. Scheme scope and `applies_to` survive export or have a documented intentional omission. A reference to an input binding can be resolved without copying its value.

### ST10. Give value domains and binding restrictions one contract

**Our position.** A DataElement's value set is explicitly ordered or unordered; display order does not establish semantic ordering (S39). A class's binding may narrow a shared element to some of its values, as her `narrow` annotation with enforcement left to tooling, with proposed `narrow_strength`, `added_values`, and `value_wording` (S42, S64, S65); the shared element and its other uses are unchanged. Single- or multi-select is declared on the element (S63). Three modality statements are kept apart: the finding's visibility, a descriptor's applicability in one binding, and the descriptor's intrinsic limits, which are not an overridable default; a missing modality statement means no information (S45, S47).

**Discussion.** Value ownership and element reuse align between the approaches. Ordering and multi-select are meaningful structural features. The enforcement boundary between vocabulary semantics, authoring guidance, and report-template validation remains important.

**Alpha.** JSON has Value nodes, one owner per value, ranks on `HAS_VALUE`, and `single`/`multi` cardinality. OWL turns each value into a class, closes the value domain with a union, declares sibling value classes disjoint, and uses functional element properties for single-select (O:569–650). J:525–545 filters allowed choices by a binding's `narrow` list; OWL records narrowing as an annotation (O:764–772). Global element modality becomes an OWL property domain restriction; per-use modality is an annotation on the shared property (O:587–603, 805–808).

**Class identity versus descriptive attributes** (S56). The alpha supports `defined` classes whose `differentia` are necessary-and-sufficient property conditions (O:824–837), so supplying a value can cause classification into a named subtype. That is the reviewer's binding rule, which the owner takes: a named subtype is its parent with one value of the parent's categorizing element fixed by `HAS_VALUE_CONSTRAINT`, and the element stays on the parent. Individual clinical definitions remain in the content workstream.

**Decisions to resolve.** Specify value identity separately from its display label and chosen report representation. Define how each delivery format preserves a binding's narrowing. Represent the three modality statements separately, including a resolvable binding-specific constraint; preserve missing information without expanding it to all modalities, and decide how inconsistent combinations are surfaced.

**Acceptance probes.** Renaming a value preserves stored answers. Two bindings to one shared element can have different permitted modalities/value subsets without changing each other. Test single-select, multi-select, exclusive “none,” unknown values, and ordering independently. Distinguish an OWL class of value realizations from the concrete permissible-value code returned to a report consumer. For a categorization modeled as named subtypes, each subtype fixes one value of the categorizing element its parent binds, and a report value on a subtype may only be that value; unrelated descriptor bindings remain intact.

### ST11. Preserve all seven dimensions of standard clinical metadata

**Status:** export metadata coverage is later implementation work (S51). Region is derived from the anatomic scope wherever that scope is a place (S66).

**Modality acceptance probe (S47, for ST10 and ST11).** Round-trip a definition with unspecified modality applicability: it remains unspecified, not "all" or "none." A missing statement at one level does not erase an explicit limitation at another. This does not decide a UI filtering policy or how empty collections are encoded.

**Discussion.** S10–S11 establish shared concept nodes, and S31 names the seven dimensions: modality, body region, subspecialty, sex, age, time course, and etiology. This is structural coverage; choosing the correct values for an individual definition is content work.

S45 further distinguishes the finding's modality metadata from descriptor-intrinsic modality limits and binding-specific modality applicability. One finding-level list cannot stand in for all three.

**Alpha.** Dedicated Modality, Subspecialty, and Etiology types cover part of the requirement. Age, sex, and time-course applicability are deferred; body region is described as derived from anatomy. Finding and diagnosis builders expose different subsets of relations (J:283–294 versus J:362–387). The shape compiler emits findings only, so it cannot yet supply an equivalent diagnosis definition contract.

**Decision to resolve.** Specify available metadata for each relevant definition type, the identity/source of its concepts, and how absent/unknown/not-applicable are represented. Decide whether region is authored, derived, or both with provenance; do not let changing anatomy silently masquerade as an authored change to clinical metadata.

**Acceptance probe.** A nonclinical fixture populated with all seven dimensions can be queried from either delivery format, with direct and derived facts distinguishable. A missing dimension remains missing rather than inheriting a parent default.

### ST12. Establish what is canonical and what each deliverable promises

**Discussion.** S36 expects JSON and a directly consumable graph form, probably OWL, plus Python and TypeScript access. The graph cannot leave meaning resolvable only in authoring code. The library plan proposes a database copy and typed access but its storage, package, and detailed API choices remain proposals.

**Alpha.** SHAPE labels the graph internal, flat finding shapes vendor-facing, and OWL design-time only. J:408–563 uses both graph data and specification structures; O independently builds from S. Flat shapes omit some relationship identity/properties and reference diagnoses that have no corresponding compiled diagnosis object. Some source fields only survive in one output.

**Decision to resolve.** Choose the canonical authored representation and a normalized semantic contract, then classify each output as a full representation or a documented projection. Every publicly promised datum must be retrievable without private Python structures. A compact consumer view may be intentionally lossy if it declares its limits and preserves references to the full representation.

**Acceptance probe.** Starting with a published graph alone, answer the same definition, binding, scope, and relationship questions as the Python authoring layer. Rebuild the compact view from that public input. Compare semantics with stable IDs, not formatting or triple counts alone. Publication of OWL does not imply requiring every vendor to run a reasoner.

**Incremental export suggestions for discussion (S49).** These build on the alpha's existing export paths. They are not an instruction to replace its generators or a claim about the held refactor's current behavior.

1. **Preserve relationship detail.** Retain source, target, relationship identity, and authored properties in the full export. Let compact views link back to the relationship rather than losing its meaning when flattening. Include binding-local value subsets, modality limits, and component counts if those structural proposals are adopted.
2. **Make references usable across definition types.** Supply a lookup/index or full-graph reference for every referenced definition, including diagnoses and descriptors. A finding-only convenience view can remain finding-only; it need not duplicate every type into the same shape.
3. **Carry authored information without inventing defaults.** Identify fields presently omitted by each exporter and either carry them through or document the omission. If our proposed omission semantics are adopted, an unspecified method stays unspecified and missing modality information does not become "all modalities." New fields depend on agreement about their meanings.
4. **Describe what each file promises.** Add a short export guide identifying full representations versus compact views, how IDs/references resolve, which information is intentionally omitted, and how a consumer retrieves it. This need not introduce a new canonical architecture, access library, or versioning framework; versioning remains deferred.
5. **Check a few shared examples across formats.** Start with the same definition and relationship queried from JSON and RDF/OWL. Add one shared element with two different binding subsets, a missing method/modality, and a multi-element AssessmentScheme as those meanings are agreed. Compare the answers, not textual identity. These small checks can expose loss or semantic drift without making every consumer run a reasoner.

**The OWL question in ordinary language.** "This descriptor is available for this finding," "every instance has a related value/entity," and "this report records a value" are different statements. The reviewed snapshot uses existential restrictions, which assert that a related entity exists; this does not require a report to explicitly supply it ([OWL primer][owl-primer]). Similarly, a potential relationship between definitions needs an agreed meaning before choosing logical axioms. A custom "non-inference-bearing" annotation does not switch off the axiom's OWL consequences ([OWL syntax][owl-syntax]). Suggestion: write the intended sentence for each relationship and check a tiny example together before deciding its export mapping. This is a clarification topic, not a rejection of OWL or a demonstrated defect in the current refactor.

### ST13. Make identity and lifecycle survive ordinary edits

**Our position.** Our additions use her type prefixes, from reserved blocks, as an interim registry to be renumbered when they merge into her specification (S72); type is represented as data, and each value belongs to one element. The published id scheme, URI authority, migration rules, and version-node model are open ([00 Issue E](00-current-understanding.md)). Important edges have their own identity; lifecycle history is intended to be distinct from domain semantics.

**Alpha.** Namespaces are type-prefixed. J:43–54 assigns edge IDs by traversal sequence. Inserting an earlier edge shifts later IDs; an ID's presence does not make it durable. J:20–23 stamps current build dates, version 1, and a common contributor on records. OWL IRIs are derived from specification symbols and, for some entities, labels. These are adequate prototype identifiers but do not yet establish edit-stable references or historical reproducibility.

**Decision to resolve.** Define persistent IDs, version IDs, source-release identity, and build identity separately. Specify what changes when a definition is relabeled, retyped, split, retired, or replaced, and what an old report continues to reference. Decide whether imported edges require stable identity as well as source-release provenance.

**Acceptance probes.** Insert an unrelated early definition/edge; every untouched relationship keeps its identity. Rename a label; stored references still resolve. Rebuild unchanged source on another day without claiming all definitions were edited. Load two releases and resolve a report against the release it used.

### ST14. Keep rich terminology anchoring while making its semantics exact

**Discussion.** The code-lookup policy requires genuine source concepts and their preferred terms. Broader source ownership and versioning are part of the graph's governance. Same wording is evidence to inspect, not proof of semantic equivalence.

**Alpha.** Bindings include system, code, source label/version, match strength, and sometimes a primary flag. Anchor verdicts are `anchored`, `post_coordinated`, `structurally_expressed`, `unanchored_requestable`, and `out_of_primary_scope`: they distinguish direct anchoring, composition, structural expression, potential terminology requests, and material outside the primary terminology's scope. This gives the implementation a useful basis. However, J:26–36 and O's binding helper use different source-version conventions; some source metadata is dropped or shortened in compact exports. Post-coordination records a head plus modifier list without fully typed roles. The verifier accepts loose mappings and uses word-stem similarity for some label differences (V:90–116).

**Decision to resolve.** Specify the meaning/direction of mapping strengths, the primary-binding rule, release identifiers for each terminology, and the machine-readable semantics of a compositional anchor. Make “verified” distinguish code existence, label agreement, declared approximate mapping, heuristic relatedness, and expert semantic validation. SKOS mapping properties describe semantic relationships, not string-comparison results ([SKOS reference][skos]).

**Acceptance probes.** An approximate mapping and its exact anchor verdict survive every export. A SNOMED binding retains its own release rather than RadLex's version. Two modifiers in different roles do not become interchangeable. A code may pass lexical checks without being promoted to expert-confirmed equivalence.

### ST15. Define the consumer boundary without building a new report system

**Our position.** The report's assertions are Observations in the result graph, the Patient Context, which point into the definitions and never add to them ([15](15-the-observation.md)). An Observation carries what it is (a finding class, diagnosis, grouping, or a structure itself), where it is, a quote, a provenance record, and a table of attributes keyed by DataElement or Measurement; a flat statement is unmarked, and a qualified part carries a near-certain or possible flag (S101, S104, S106, S136). An absent finding is an Observation with presence absent (S51). Relations between Observations of one report (support, association, component, exception) are not instances of definition edges (S21, S22, S82). The [book of report patterns](13-book-of-report-patterns.md) and the [lung staging demonstration](14-lung-staging-demonstration.md) work these through on real reports.

**Alpha.** The implementation intentionally contains no worked report instances; class-level probes are its evidence. `UnresolvedMention` and `ScopeResolution` begin to describe extraction/statement state, while the stated domain remains definitions. Absence of report instances is not itself a structural disagreement: a definition library need not become a reporting system. It does mean some claimed representational capabilities have not been demonstrated at the intended consumption boundary.

There is also a dormant instance-generation path: O:963–1016 types the example individual directly as its FindingClass. S19 instead describes an Observation that **points to** a FindingClass. These are not interchangeable if the class denotes clinical entities: an assertion that a finding is absent must not itself become an instance of that finding. This is a latent mapping issue, not a claim that current artifacts contain erroneous report observations.

**Decision to resolve.** Agree the minimal contract the definitions expose to a report consumer: what IDs can be report subjects, how normal anatomy and diagnosis assertions are referenced, how a component refers to its container, and how category negation differs from an absent named finding. Keep certainty in the Observations, and an extraction tool's confidence, extraction failure, and unresolved mention state in the provenance record or a clearly identified module (S101). Do not infer diagnoses or negative descendants from incomplete reports.

**Acceptance probes.** A report can refer to a finding, diagnosis, grouping, or normal anatomy through an agreed subject contract. An absent-finding Observation refers to its subject concept without asserting a clinical instance of that class, unless class extensions have explicitly been defined as observation assertions. Definition queries never fabricate observed entities. Category negation and remainder negation remain distinct; a vocabulary hierarchy alone does not prove what a radiologist assessed. Conjunction of observations supporting a diagnosis is not silently substituted for independent definition relationships.

### ST16. Align authoring guidance and tests with the agreed semantics

**Status:** verification details are later implementation work (S51).

**Discussion.** S7 keeps patterns in authoring guidance and lint. S35 calls a binary presence-shaped element a **potential** smell; it may be legitimate when it describes an attribute rather than a separate describable entity.

**Alpha.** Topic-only patterns align well. S:2277–2283 flags every noncanonical element whose labels are only present/absent/yes/no. S:2215–2221 treats identical labels as duplicate value sets, without considering differing meanings. These are useful review prompts, but neither establishes a universally invalid structure. S:2232–2235 skips anatomy scope checking when `anatomy.json` is absent; it is absent in the parked checkout. A clean lint result there therefore does not establish that all scope checks passed. E:242–267's OWL-agreement check detects certain misplaced scope/modality restrictions, not full graph/OWL semantic equivalence.

Some reasoning probes also test less than their descriptions claim. P:98–131 includes the expected superclass directly in A1, A2, A4, and A5, so finding that ancestor cannot establish that the advertised scope chain worked. [`test_probes.py`:13–19][probe-tests] accepts any nontrivial ancestor for group A, rather than requiring each intended inferred target; A6 can therefore pass without establishing its advertised more-specific classification. Other tests, such as E9, do check an exact target. This is a coverage distinction, not a dismissal of the probe approach.

**Decision to resolve.** For each rule, say whether it is a hard invariant, advisory authoring prompt, or experiment. Record skipped prerequisites separately from passed checks. Add small discriminating probes for the contracts agreed above; do not use a reasoner-consistent ontology as proof that it matches the intended model.

**Acceptance probe.** A justified binary attribute can receive a documented review disposition. Missing anatomy prevents a complete scope-verification claim. An intentional JSON/OWL mismatch in binding applicability, relation identity, or a value restriction is caught by the relevant parity check even when both files parse successfully. A reasoning test requires the exact intended entailment and fails when the mechanism being tested is removed; its target must not already be asserted by the fixture.

## 5. Anatomy discussion agenda

The anatomy work should establish these contracts before selecting or adding clinical examples:

1. **Authority and releases:** the RadLex release (4.4) and the anatomic locations overlay; gaps filed as RadLex change requests, never local nodes (S121).
2. **Identity:** source RID, the overlay's compound sided ids until RadLex has real ones (S53), and OWL IRI roles; preservation across releases.
3. **Relationship algebra:** taxonomy, whole/part, spatial containment, laterality variant links, region membership; explicitly permitted path combinations.
4. **Scope:** place versus structure type; scope strength; alternatives versus conjunctions; application of a subtype; incomplete knowledge behavior.
5. **Refinement:** allowed kind plus allowed location; sided/unsided variants; source expansion without accidental broadening.
6. **Normal anatomy:** discoverable descriptors; measurement scope versus measured subject; landmarks and methods that reference more than one place.
7. **Public representation:** equivalent answers from JSON, OWL, and access libraries; any derived closure identified as derived with its source release.

Anatomical taxonomy coverage and clinical taxonomy semantics are related but separate. Extending an anatomy is-a overlay must not become a back door for inheriting definition bindings.

## 6. Presentation and content tracks, parked separately

### Presentation: mat-based definition views

The owner's preferred direction is already established. A later plan should adapt the reviewer's presentation layers to a mat centered on one definition with linked cards grouped by relationship, a separate taxonomic tree, and consistent compact metadata/hover behavior, using [09](09-mat-and-tree.md) as evidence of the preferred interaction.

The structural prerequisite is an adequate public query contract: center definition identity/type, directly asserted bindings, typed and directed incident relationships, relationship properties, anatomy references, standard clinical metadata, and source mappings. A mat must be able to distinguish direct facts from an explicitly requested applicability/derived view. Whether cards use a particular layout, color, or wire treatment is a presentation decision. No presentation code is changed in this analysis.

### Clinical content: a separate review thread

Park individual disease-family classifications, the pleural examples, nodule composition choices, clinical definitions, modality assignments, measurement conventions, severity scales, and code selection here. A structural fixture may use an existing example to expose a count or type issue, but this report does not decide what that example should clinically say. S56's general rule, that a named subtype fixes one value of its parent's element, informs structure; the specific pulmonary taxonomy remains content work.

### Implementation operations

Dependency packaging, machine-specific paths, Taskfile commands, large source-file storage, and deployment are implementation tasks after the structural contracts are understood. Their absence is not a semantic defect. This analysis does not make a build-system rewrite the prerequisite to discussing the model.

## 7. Recommended order of agreement

The order is **anatomy first**, then specific apparent active conflicts, explicit improvement proposals, and the unresolved anatomy connections. The definition/Observation distinction already supplies the working-model answer; OWL mapping, export metadata, and verification are later implementation work (S51).

Discuss the minimum component count and shared components, descriptor reuse and the general descriptors (S132, provisional), and multi-element assessment structure as proposals for improving the foundation. Preserve the reasons for unresolved conflicts without treating a prototype choice as a jointly adopted rule. Versioning remains deferred; delivery parity can be checked when the relevant implementation work resumes.

For each decision, record the intended meaning, permitted inference, counterexample that must fail, handling of unknown/missing data, and representation in each deliverable. Retain the reviewer's implementation architecture and use these agreements to guide its evolution. A suggestion in this report is not an approved semantic change.

## 8. Verification and limits

This is a source/artifact analysis with read-only probes. An inspection of the snapshot ran graph structural checks and terminology verification; this analysis qualifies their coverage and compares implementation behavior with the owner's decisions. No complete rebuild or new reasoner run is claimed. Syntax validation and reasoning consistency are different from agreement with the intended structural contract.

The report records checked behavior and proposed acceptance probes separately. Clinical accuracy remains outside this review. The dated decision record establishes whether a requirement was explicitly chosen.

[spec]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/spec.py
[json]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/build_json.py
[owl]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/build_owl.py
[anatomy]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/build_anatomy.py
[graph]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/graph/definition-graph.json
[compiled]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/compiled/_all-findings.json
[evaluator]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/evaluate_graph.py
[verifier]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/verify_codes.py
[probes]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/build_probes.py
[probe-tests]: https://github.com/RSNA/ACR-RSNA-CDEs/blob/ae08188534fd59f1f38ed49e327355782c14bd9b/docs/next-gen-schema/alpha/scripts/test_probes.py
[owl-primer]: https://www.w3.org/TR/owl2-primer/#Property_Restrictions
[owl-syntax]: https://www.w3.org/TR/owl2-syntax/#Annotations
[skos]: https://www.w3.org/TR/skos-reference/#mapping
