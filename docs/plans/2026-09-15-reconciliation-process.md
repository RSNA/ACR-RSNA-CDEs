# The reconciliation process

**Written:** 2026-09-15, by Claude and the Codex agent in two rounds of exchange (their replies are kept under the ignored `.preview/briefs/`), at the owner's request. **Status:** proposed for the owner's review; nothing here is a model decision. **Inputs:** the decision record (S1 to S52), the structural comparison (12), the merge path (Part 2), the example punch list, and the reviewer's ten "draft boundaries" files of 14 September, in the bundle under `docs/next-gen-schema/draft-boundaries/` as her directory.

**Updated 16 September:** the [reviewer reply](../../notes/reviewer-reconciliation-response-2026-09-16.md) and owner dispositions through S58 qualify the original inventory below. The current-status table in §3 takes precedence over the historical diff. Reported implementation has not been independently rechecked in this documentation pass; no joint assent is inferred.

## 1. Standing of the two sides

- The reviewer's implementation approach is the foundation (S38). Nothing in the comparison is settled by our own discussion alone (S49).
- An **OWNER** row in the decision record is the owner's current position. It is not a veto and not a leftover: only he can move it, and the joint session is where he may.
- A claim marked **Applied** in the reviewer's draft is hers: it says the mechanism is in her model, and she says herself that it is not agreement from anyone outside her work. **Recommended** and **Undecided** are hers likewise.
- Neither side's position is adopted until both assent. Agreement between assistants establishes nothing.
- **The owner's rule for his side (S54).** The list that drives the work is the places where a clear position of his is contravened by her foundation, taken one at a time. For each he chooses one of four dispositions: go with her approach (the likeliest); raise concerns, with the assistant's help wording them; propose a modification, or rarely a replacement, of hers from what he has already said; or develop a third way from both. He pushes only where his longer time in this domain and his clinician's perspective apply.

## 2. The unit of work: one claim

Work proceeds claim by claim. A claim is one stated proposition about the model, with its boundary file (hers) for context and the smallest example on which the two positions give different answers. Each claim gets a record with these fields:

| Field | Content |
|---|---|
| Claim | One sentence |
| Boundary | Which of her boundary tables or node-type files it sits in |
| Reviewer position | With source and her status marker |
| Owner position | With decision-record rows and provenance |
| Classification | Agrees; conflicts; one side has an answer and the other leaves it open; neither has it |
| Smallest example | Abstract if possible; a punch-list example when a real case is needed |
| Discriminating question | What differs in the answer |
| Check on her side | What her build or an OWL probe would show |
| Check on our side | What our graph, mat, or two-plane picture would show |
| Missing information | What neither check can tell |
| Owner's disposition | One of: go with hers; raise concerns; modify hers; third way (S54) |
| Agreed meaning | Filled in the session |
| Joint decision, assent, date, source | Filled in the session |
| Rows superseded or qualified | Decision-record rows this changes |
| Implementation and verification | Separate from agreement; filled afterwards |

### Worked record: does a subtype acquire its parent's definition relationships?

**Boundary:** Subtype and component, specifically FindingClass-to-FindingClass in the latest reply. **Reviewer:** strict inheritance of parent bindings; a subtype may add or constrain elements but cannot drop one (`01-finding-class.md`, Carries; `09-boundary-tables.md`, Subtype and component; Applied; latest reply §2.1). **Owner:** S55 accepts her approach, superseding his no-propagation position in S3/S13. **Classification:** direction aligned; precise edge coverage and tooling requirement await confirmation.

**Smallest example.** Abstract classes A, B, C. B is a subtype of A. A binds element E, has anatomic scope L, is seen on modality M, and occurs with C. B has nothing authored but its subtype link.

**Discriminating question.** Does B's effective definition include E, L, M, and the association with C? Looking only at authored edges cannot tell the positions apart, since both may store the four edges on A alone.

**Checks after agreement.** Confirm which of E, L, M, and the association with C belong to the inherited contract, then query the alpha's effective definition and render the same fixture. The older no-inheritance prototype is historical evidence, not the owner's desired result. Change a parent binding and verify that authoring exposes the affected descendants and any incompatible local restrictions. **Missing information.** An absent direct binding need not mean an absent effective binding; neither an authored nor an inherited definition binding supplies a recorded report value. Do not extend this fixture to Diagnosis or cross-label relationships without a separate agreement.

**Owner's disposition (16 September, S55):** go with hers, with one concern to carry into tooling: the blast radius of a parent change must be visible to its author. **Agreed meaning, joint decision, assent, implementation:** blank until confirmed with the reviewer.

## 3. Current status and historical claim-level diff

### Current qualifications, 16 September

The [reply summary §5](../../notes/reviewer-reconciliation-response-2026-09-16.md#5-integration-assessment) gives the reasoning and examples. Apply later decision-record rows before presenting an owner question.

| Claim | Current disposition and next step |
|---|---|
| Inheritance | S55 accepts her direction; confirm FindingClass scope, inherited edges, and parent-change impact visibility. |
| Named subtype and defining value | S56 accepts her binding rule; S46 and the no-composition-element part of S30 are superseded on the owner's side. Confirm named-class/explicit-value equivalence, not merely display suppression. |
| Finding/Diagnosis taxonomy | S57 accepts separate taxonomies and proposes paired parent/grouping nodes connected by manifestation. Confirm with an effusion or renal-lesion example; do not keep arguing for direct cross-label subtyping. |
| Components | S58 accepts two edges and proposes minimum count on the whole-requires-part edge. Confirm the proposal and subtype satisfaction of component-of scope; the old one-edge alternative is withdrawn on the owner's side. |
| Presence-only elements | S59, recorded during this pass, accepts the reviewer's rule and broadens it to association/component findings and group counts. The S35 soft-smell alternative in the historical inventory is no longer the owner's position. |
| Configured anatomy | Reviewer reports native-only RadLex; S53 requests interim overlay consumption. The remaining issue is agreement on that requirement and its design, not discovering whether it is already consumed. |
| Native anatomy relationships | She reports consuming is-a and structure types with native predicates unchanged. Check needed coverage against the refactor/overlay, keeping content gaps separate from application relationship expectations. |
| Direct anatomy descriptors | Descriptor-to-anatomy scope is reported; anatomy-to-descriptor use without a FindingClass still needs an example. Do not label scope support absent, or declare S43 satisfied from it alone. |
| Narrowing | Which uses are enforced remains open; she describes an unbuilt enforcement path, not a firm blanket advisory-only position. Work a permitted-value subset separately from an anatomical landmark exception. |
| Modality omission | Explicit reviewer acceptance of S47: omission means no information. Confirm an edge-only design preserves all three S45 levels. |
| Measurements/cardinality/assessments | Measurements are underspecified; per-use cardinality needs evidence; AssessmentScheme is a stub with unresolved modifier subjects. Distinguish open design from opposition; test an unstated diameter method against S39. |
| Generated exports | Reviewer says JSON was automatically generated without vetting. Treat artifacts as implementation evidence, not an intentional consumer contract; keep source choice and later parity work open. |

### Historical inventory, 15 September

Both assistants produced this diff independently. Citations are in the two round files. It records the starting comparison, not a current queue of unresolved owner decisions; the table above and later owner dispositions qualify it.

**Agrees (written positions align; not joint adoption):** general finding patterns are optional authoring guidance and insert no ontology content (S5 to S7); a separately describable thing with its own attributes is a finding, not an element (S35); DataElement and Measurement are separate types and numbered categories are not quantities (S39); values belong to one element (03 §1); value sets may be ordered or unordered and the ordering is explicit (S39); a binding may narrow a shared element's values (S42); finding visibility, descriptor modality, and binding modality are distinct statements (S45); AssessmentScheme is separate with several descriptive dimensions (S40, S41); anatomy keeps its RadLex id, sidedness lives in anatomy, missing anatomy goes upstream (S12, S20, S37, S51); predicates, targets, and traversal need distinct meanings (12 ST07); manifestation and causation are distinct and a diagnosis's scope need not contain its manifestations (07 §2); typicality and specificity read in different directions (07 §3); external bindings keep source codes and labels, and relationships have identity (S16, D11); an unspecified-composition nodule is still a nodule (S30); prose alone puts nothing in the model (S36 in spirit, S7 in part).

**Conflicts:** subtypes inherit elements and edges (hers) versus no propagation (S3, S13 rejected); a named subtype is computed from an element value kept on the parent (hers, Applied) versus either a categorizing element or a taxonomy, not both (S30, S46); a diagnosis is never a subtype of a finding (hers) versus one taxonomy across the labels (S1); co-occurrence cannot join a diagnosis and a finding (hers) versus either endpoint (07 §1); progression asserts continuing identity (07 §2) versus leaves it undecided (hers); two component mechanisms (hers) versus one relationship with counts and a component-of scope (S33, S34); presence-only elements categorically inadmissible (hers) versus a potential smell with a legitimate-attribute exception (S35); a measurement must state a method (hers) versus method optional (S39); anatomy cannot bind descriptors directly (hers) versus direct bindings (S43); selection cardinality intrinsic to the element (hers) versus a default adjustable on the binding (S44, proposal); value narrowing advisory (hers) versus a restriction on meaning (S42); only the configured native RadLex is eligible anatomy (hers) versus the pinned overlay (S37); no authored body-region edge (hers) versus region as one of the seven standard clinical metadata (S11, S31).

**One side has an answer, the other leaves it open:** the report plane and instance identity (ours: S19 to S22, S51; hers: undecided); negative Grouping nodes (ours: S8, S29; hers: unresolved); the one-axis subtype rule and "size never distinguishes a class" (hers; ours: S30's broader grounds, punch list 13 open); two nodes when a term passes both admission tests (hers, Recommended in one file and Applied in another); identical value sets imply one element, and narrowing never leaves one value (hers); assessment subjects, modifiers, publisher-controlled values (hers, Recommended; ours: S40, S41, punch list 11 and 16); the remaining standard clinical metadata and modality omission (ours: S31, S47; hers silent); lifecycle, terminology composition, discouraged synonyms (hers; ours open).

**Neither side has a complete answer:** identifying members of a group, exemplars, and remainder negation; a general bilateral rule; formal temporal identity across reports; a conjunction of findings supporting a diagnosis; assessment inputs, the exam, and nested assessments; a measurement landmark in a second anatomical role.

## 4. Eight groups, two to four claims each

Her seven boundary tables plus anatomy. This is the original grouping, not an instruction to reopen superseded alternatives. Use §3's current status and S54's one-claim-at-a-time rule. One starting example per group, with small variants where a group's claims are independent.

1. **FindingClass and Diagnosis:** taxonomy across the two labels; two nodes when both admission tests pass; which endpoints manifestation, causation, and co-occurrence permit; whether progression asserts identity.
2. **Subtype and component:** inheritance of definition relationships; one component relationship with counts or two mechanisms; component-of scope within a lesion family; group members and exemplars.
3. **FindingClass and DataElement:** independent negation and attribute-bearing as guidance or absolute rules; whether identical answer sets alone make one element; where named absence, category absence, remainder negation, and confidence belong; whether a measurement must state a method.
4. **Class and value:** whether named subtypes keep the categorizing element on the parent; the one-axis rule; whether size may distinguish a class.
5. **FindingClass and AssessmentScheme:** scheme dimensions as ordinary elements; the unit of application and modifier subjects; scheme inputs and nested assessments; recorded definition versus interpretation.
6. **AnatomicLocation and element:** direct anatomy bindings; descriptor applicability versus the report's sided location; bilateral as one instance or several; measurement landmarks.
7. **Classifier and DataElement:** coverage of all seven standard clinical metadata, including authored versus derived body region; finding, descriptor, and binding modality limits and omission; selection cardinality on a binding; binding-local narrowing.
8. **Anatomy:** how the configured source incorporates the overlay and its compound sided ids; native predicates versus overlay containment and part-of in scope refinement; tissue-type and structure-type targets (S50); alternative and combined scope conditions (S48).

## 5. Sequence

0. **Confirm the interim anatomy requirement in writing.** The reply answers the old source question: she reports native-only RadLex consumption and offers to investigate an overlay if required. Convey S53's current requirement: use the corrected overlay now, including compound sided ids and the relations implied by its fields, then back-patch when native identifiers become available. Agree how to distinguish native predicates from overlay relationships and compare needed tissue/structure coverage. Her expectation of a future release does not establish agreement to wait for it. Gap tracking can remain outside the ontology; no request-node type is required.
1. **Written exchange on undecided items.** Each side answers the other's undecided items in writing. What both accept in writing needs no session time.
2. **Owner dispositions one claim at a time (S54), then targeted sessions.** Anatomy remains a priority. Groups 2, 4, and 1 now primarily need confirmation of S55–S58 and their concrete qualifications, not repetition of the old binary conflicts. Use sessions only for differences or unresolved examples not handled in writing.
3. **Recording.** A joint decision goes into the decision record with a new mark, **AGREED WITH REVIEWER**, which requires the date, the source, explicit assent from both the owner and the reviewer, and the rows it supersedes or qualifies. Disagreement and deferral are recorded as such. Implementation status is a separate field from agreement.
4. **Tests after meaning.** A definition claim gets a small check in the alpha; an inference claim gets a discriminating OWL probe; a report-consumption claim gets report text and a two-plane picture. A picture shows the intended reading and does not replace an inference test; a satisfiable ontology does not show the report says what was meant.
5. **Examples as evidence.** The punch list supplies the real cases. S56 supplies the owner's disposition for the first nodule example; confirm it jointly before reauthoring that example and its plan. Keep existing examples labeled historical until adapted.

## 6. Where the agreed definitions live (open)

Two forms exist today: her Python specification, which generates her JSON and OWL, and our JSON Lines graph, which generates the mats, trees, and report pictures. The process needs one authored source with the other generated; parallel manual maintenance is ruled out. Two options, not chosen:

The latest reply disclaims the generated JSON as a vetted design. Decide definition meaning and consumer requirements before using those artifacts to select a source or prescribe fixes. Her intended model, observed output, and the agreed export contract are separate evidence categories; verification follows agreement (S51).

- (a) Author agreed examples in her Python specification and generate the graph input our renderers need. Cost: translating our two families and three report examples, and an adapter that preserves relationship details.
- (b) Author in the canonical JSON Lines and feed that graph into her build. Cost: moving any specification-only meaning into the graph and adapting her builders.

The shared boundary prose, in her six-section format, states agreed meaning in either case; the decision record keeps provenance; the book of report patterns keeps demonstrations; generated inventories stay generated.

## 7. Roles

The owner and the reviewer decide together. She explains intended and implemented behavior; he confirms clinical meaning and any change to his recorded positions. The assistants prepare claim records, examples, checks, and the written exchanges, and never mark anything agreed.

## 8. Owner dispositions so far (16 September)

Taken one at a time under S54; each is recorded in the decision record with the owner's words and is pending joint confirmation with the reviewer (S49).

| # | Contravention | Disposition | Row |
|---|---|---|---|
| 1 | Inheritance of definition relationships down subtypes | Go with hers; tooling must show a parent change's reach | S55 |
| 2 | Named subtype computed from an element value kept on the parent | Go with hers ("a discriminator field in an ORM") | S56 |
| 3 | A diagnosis as a subtype of a finding | Go with hers, plus paired finding and diagnosis nodes for parent and grouping terms | S57 |
| 4 | One component relationship with counts, or two edges | Go with her two edges; propose a minimum count; no maximum | S58 |
| 5 | Present-or-absent elements | Go with hers, broadened: presence is the special case of "how many" | S59 |
| 6 | Measurement must state its method | Third way: measurements as a taxonomy, family top with method not otherwise specified; the class's convention is never assumed for an unstated value | S60, S61 |
| 7 | Describing anatomy directly | Go with her form: descriptors point at the anatomy node | S62 |
| 8 | Selection cardinality at the point of use | Go with hers until a case appears; an edge addendum if one does | S63 |
| 9 | Narrowing as annotation or restriction | Go with her annotation; propose a strength from hint to absolute | S64 |
| + | Binding edges may add values and give context-specific wording | Proposal to her; identity of an added value is the open question | S65 |
| 10 | Body region authored or derived | Provisionally derive from anatomic scope; conditional on combined scopes ("abdominal arteries") and region-bearing structure types | S66 |
| 11 | Size never distinguishes a class | Modify hers: nodule and mass as siblings with size boundaries and a "may progress to" edge | S67 |

**To propose to the reviewer in writing:** S58 (minimum count; subtype reading of "part only in that whole"), S60 and S61 (measurement taxonomy; no assumed method), S64 (narrowing strength), S65 (added values, contextual wording), S66 (region derivation and its two conditions), S67 (siblings with boundaries and the progression edge). **Added 23 September, for the next note:** S82, remainder negation ("Right kidney is otherwise unremarkable") as a grouping Observation with presence absent plus an exception edge to each Observation it does not cover. The exception edge is observation-space, ours to define with the report-plane relation list (S24, S25), and out of scope of her semantic definitions; the ask on her side is only the Grouping node type the sweep anchors on, which her build lists as unresolved rather than rejected. Her coverage list marks the pattern as not representable, and the owner wants it called out as a very common report pattern. The example to send is the right-kidney figure of the pyelonephritis report (C20). **To confirm with her:** S55, S56, S57, S59, S62, S63, and the interim overlay requirement S53. **Questions carried:** whether her "part only in that whole" edge is satisfied by subtypes of its target; her rule that a descriptor's scope must fall within its finding's scope, with the carotid remote-segment case.
