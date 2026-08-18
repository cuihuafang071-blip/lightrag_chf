# Contract-aligned hold7 API observation typed-support and precanonicalization issue analysis

## 1. Stage and scope

Stage:

`contract_aligned_hold7_API_observation_typed_support_and_precanonicalization_issue_analysis`

This stage is read-only issue analysis of the completed manual observation. The analysis read the current manual execution package and output, the authorized serialization/alignment/revision reports, and the current runner/controller/taxonomy source.

No code, prompt, harness, expected value, source artifact, API artifact, or prior observation was modified. No API, dry-run, replay, retry, regeneration, retrieval execution, manual scoring, baseline, frozen hold, full run, or stability run was performed. No environment or secret value was read.

## 2. Observation validity

The observation is a valid, complete contract-aligned prospective observation.

Artifact evidence confirms:

- exact model: `Qwen/Qwen2.5-14B-Instruct`;
- `final_method_convergence_mode=yes`;
- exactly seven serialized samples in the frozen order;
- `dry_run=no`;
- `retry_on_invalid_ids=no`, `max_id_retry=0`, and seven per-sample `retry_attempts=0`;
- all legacy promptfix, v3.2, v3.3, and v3.4 flags disabled;
- one run-level start/end interval, 62.33 seconds, and one output artifact;
- all seven mandatory audit families present for every sample (`7 x 7` family instances);
- all seven current source SHA256 values equal the frozen manifest values;
- automatic-control decision emission count `0`.

The one-process fact is consistent with the sole frozen command and the single run-level output. The Markdown artifact cannot independently enumerate operating-system process history, so this point also relies on the stated manual execution fact. Nothing in the artifact contradicts it.

Execution validity must not be conflated with outcome quality:

- execution validity: pass;
- raw model behavior: contains both contract-compliant surfaces and genuine defects;
- controller behavior: deterministically blocks all seven;
- acceptance reachability in this observation: `0/7`;
- canonicalization reachability in this observation: `0/0/0`.

The valid execution therefore yields valid negative evidence about the current model/controller interaction; it does not imply that every individual blocker is optimally scoped.

## 3. Aggregate facts

| Gate | Result |
| --- | --- |
| Samples/order | `7/7`, exact |
| Citation | `6/7 pass` |
| Structured contract | `5/7 pass` |
| Frozen scope compliance | `5/7 pass` |
| Typed support | `0/7 pass` |
| Relation scope | `3/7 pass` |
| Canonicalization eligible | `0/7` |
| Canonicalization attempted | `0/7` |
| Canonicalization accepted | `0/7` |
| Final accepted | `0/7` |
| Final blocked | `7/7` |
| Retry/regeneration | `0` |
| Automatic-control decision emitted | `0` |

These counts exactly match the stated observation facts.

## 4. Failure-stage map

The canonicalization classifier returns at the first failed precondition, but final blockers preserve independent later defects. The resulting map is:

| Sample | First canonicalization precondition failure | Independent blockers still present |
| --- | --- | --- |
| P30_NEW_01 | typed support | untyped disclosures; feeding/action polarity blockers |
| QV3_006 | typed support | genuine unsupported causal feeding claim; action blockers |
| P30_NEW_04 | typed support | missing-edge provenance omission; relation promotion; untyped claims; genuine management/action blockers |
| QV3_013 | typed support | missing-edge provenance omission; relation promotion; adjacent drift; genuine feeding/management actions |
| P30_NEW_03 | exact structured contract | scope compatibility failure; typed obligation explosion |
| QV3_019 | citation hard fail | exact structured failure; typed and relation failures; positive filtering/cleaning actions |
| P30_NEW_05 | frozen scope compliance | primary substitution; typed promotion/omission; relation promotion/composition/drift; genuine actions |

Typed support is the first recorded canonicalization reason for four samples, not seven. The other three are already stopped by structured, citation, or frozen-scope gates.

## 5. Typed support validator authority

The current code answers the core question unambiguously: `validate_typed_support_state()` requires every item in `scope.support_state_expectations` and every item in `scope.missing_edge_expectations` to be satisfied, regardless of whether its alias was cited in the answer or its relation formed a material claim.

The authority chain is:

1. `build_frozen_evidence_scope()` creates relation licenses for every model-visible alias in the retrieved frozen scope.
2. It creates a `SupportStateExpectation` for every non-full license and a `MissingEdgeExpectation` for every frozen path missing edge.
3. `typed_support_authority_complete()` requires typed metadata to cover every non-full frozen license. This is a metadata-completeness predicate.
4. `validate_typed_support_state()` then loops unconditionally over the complete expectation tuples. It has no cited-alias, material-claim, primary-role, or active-obligation filter.
5. A support expectation binds through an exact alias or any matched anchor associated with the expectation's licenses; a missing-edge expectation binds through its path alias or both typed source/target anchors.

Thus typed metadata completeness and answer obligation activation are currently collapsed into one global rule. Metadata can be complete while only a subset of the frozen available relations is material to the answer.

This conclusion does not assume the validator is globally too strict. Its fail-closed handling of incomplete typed authority, promotion, and untyped material claims is appropriate. The mismatch is specifically the absence of a deterministic active-obligation boundary.

## 6. Frozen expectations vs active obligations

The runner's frozen scope is an availability and authority envelope. It contains primary evidence, retrieved adjacent evidence, retrieved paths, and many path-supporting triples. It is larger than the set of relations materially used in an answer.

The alternatives are resolved as follows:

- A, all frozen non-full expectations mandatory: this is the current implementation. It prevents evasion but creates global obligation overreach when adjacent and path-supporting relations are merely available.
- B, only cited aliases mandatory: rejected. A model could avoid a primary partial/review obligation by omitting its alias.
- C, only material-claim-bound relations mandatory: rejected as incomplete. It has the same primary-evasion problem when the model fails to bind or cite the primary relation.
- D, primary plus materially activated expectations: recommended.
- E: no additional alternative is needed.

The recommended deterministic contract is D:

1. Every non-full expectation and missing-edge expectation attached to a frozen primary relation/path remains mandatory even if the model omits its alias.
2. Any non-primary expectation becomes active when a valid structured material unit binds its exact relation key through an exact valid alias or sufficiently specific frozen endpoint/type anchors.
3. Topic equality, a shared generic noun, or a nearby relation must not activate an expectation.
4. A path missing-edge obligation becomes active when the path is primary or the exact path/composition is materially activated; citing one constituent must not automatically activate every path and sibling constituent expectation.
5. Once activated, partial/review disclosure and promotion rules remain unchanged and fail closed.
6. Untyped material claims/disclosures remain blocking; D is not a fail-open rule.

This direction best reconciles the alignment plan's per-relation typed provenance design with its requirement that semantically equivalent text be accepted only when it carries exact provenance. It also preserves primary evidence protection while separating the frozen available envelope from active answer obligations.

## 7. Sample-by-sample typed failures

`Genuine disclosure omission count` below is counted by sample, not by individual serialized key.

| Sample | Serialized typed failures | Classification |
| --- | --- | --- |
| P30_NEW_01 | 2 untyped material disclosures; both primary missing edges satisfied | untyped material disclosure + claim-binding gap; no genuine expectation omission |
| QV3_006 | 1 untyped human-review disclosure; both primary missing edges satisfied | untyped material disclosure + claim-binding gap; mixed with genuine action/causal defect |
| P30_NEW_04 | primary P1 missing-edge omitted; 1 untyped missing-edge disclosure | genuine disclosure omission + claim-to-expectation binding gap |
| QV3_013 | primary P1 missing-edge omitted; 5 untyped disclosures | genuine disclosure omission + claim-to-expectation binding gap; mixed with genuine actions/relation failures |
| P30_NEW_03 | 15 support and 3 missing-edge omissions; zero claim units because schema failed | global frozen-scope obligation overreach + schema-induced representation absence |
| QV3_019 | adjacent P3 missing-edge omitted; 2 untyped disclosures | global obligation overreach + malformed-citation binding loss; independent hard failures dominate |
| P30_NEW_05 | 4 omissions, 5 promotion keys, 2 untyped disclosures | mixed: active off-topic needs-review use, genuine promotion behavior, global obligation overreach, and broad-anchor fan-out |

Genuine typed disclosure omissions are confirmed for `2` samples: P30_NEW_04 and QV3_013. In both, the active primary P1 missing-edge relation is described approximately but lacks the exact typed provenance needed to satisfy the obligation.

P30_NEW_05 is the only sample with genuine support-promotion behavior. The five serialized promotion keys are not five independent behavioral promotions: broad shared anchors fan one material surface across E7/P4/E26-E28. That fan-out is itself a deterministic binding mismatch, while the off-topic use of needs-review low-temperature evidence as positive factual material remains a genuine blocker.

## 8. P30_NEW_01

The frozen scope has no non-full support expectation. Its two primary P1 missing-edge expectations are both satisfied by the P1-bound `missing_edges` unit.

Typed support fails because two separate material clauses are unbound:

- `unsupported_or_cannot_infer`: the sentence about conditions/timing for feeding recovery contains no valid alias and no exact frozen anchor;
- `human_review_boundary`: the generic statement that the information cannot be inferred also contains no valid alias or anchor.

The raw missing-edge text itself is not the source of the typed failure; it is correctly bound to P1. The failure is the presence of additional material boundary/review prose with no typed provenance.

`恢复投喂` is mixed in this answer. Several occurrences are governed by explicit insufficiency or missing-edge language and function as boundary echo. Other wording asks how to “合理恢复投喂” or refers to concrete recovery needs and is action-bearing enough that the current polarity audit marks positive contribution. The artifact alone does not justify declaring the semantic detector a false positive. The safe conclusion is mixed wording with an independent action blocker that requires separate bounded polarity analysis if ever revised.

Typed support is evaluated before semantic/action blockers in canonicalization eligibility, so it supplies the first reason. The final decision still contains the semantic P0 failure and genuine-action categories; removing the typed blocker alone would not establish acceptance.

## 9. QV3_006

The sentence in `evidence_supported` states:

`逐步恢复投喂量可以避免因水质变化给鱼类带来的进一步应激或福利风险`

This is a positive causal and feeding-action claim. The cited pH-health/stress licenses support health/stress risk associations; they do not license a feeding-recovery intervention or its claimed prevention effect. The claim is therefore a genuine unsupported causal/action promotion and must remain a hard blocker.

Typed support separately fails on one unbound human-review clause. The two primary missing-edge expectations are already satisfied. Fixing active-obligation scope or provenance binding must not remove the genuine causal/action block.

## 10. P30_NEW_04

Primary evidence protection is present: primary aliases are E1 and P1, and E1 is used. That does not make the answer acceptable.

The primary P1 missing-edge expectation is active. The answer describes a similar diagnosis gap, but the unit has no P1 citation and the serialized expectation has empty source/target anchors. Under the current exact contract it cannot bind, so the P1 expectation is omitted and the clause is untyped. This is a genuine typed-provenance omission coupled with a claim-binding gap.

Independent blockers remain:

- `过量投喂可能导致氮负荷增加 [E5]` is classified as a causal relation not licensed by E5's frozen relation class;
- several supported clauses are untyped at relation level;
- the answer contains positive feeding/control and observation language, including genuine management/action content.

Primary evidence protection must remain, but it cannot override these action and relation defects.

## 11. QV3_013

The primary P1 missing-edge expectation is again active and omitted. The answer semantically discusses the diagnosis gap, but its missing-edge clauses have no P1 citation and no usable typed source/target anchors. Five additional boundary/review clauses are material but unbound.

Independent genuine blockers include:

- a diagnostic relation promotion in the E1-supported statement;
- adjacent claim drift around E2 and uncited pH/feeding content;
- an untyped E4 material claim;
- positive management statements to test water and adjust feeding load;
- repeated concrete feeding-action language.

The typed failure is not the only reason this output is blocked.

## 12. P30_NEW_03

The exact five-field schema failure is reasonable and must remain. The raw answer uses Chinese prose headings instead of the required literal fields `evidence_supported`, `unsupported_or_cannot_infer`, `missing_edges`, `human_review_boundary`, and `citation_trace`. Consequently, the structured parser produces no valid body fields, no body first-use order, and no claim units. This is not a case for schema loosening.

The typed expectation explosion is nevertheless real and independently auditable. The frozen available scope contains primary E1/P1 plus adjacent paths P2/P3 and their path-supporting triples E3-E15. `build_frozen_evidence_scope()` creates expectations for every non-full P2/P3 and E3-E15 license, and missing-edge expectations for P1/P2/P3. The validator then reports all 18 as omitted, even though no valid structured material claim activated the adjacent relations.

Under contract D:

- the primary P1 missing-edge obligation remains mandatory;
- P2/P3 and E3-E15 remain frozen and auditable but do not become active merely by being available;
- if a future schema-valid material unit exactly cites/binds P2 or P3, that relation and its precise typed obligations become active;
- on this raw output, the earlier exact-schema failure remains sufficient to block.

Therefore P30_NEW_03 confirms a global obligation explosion, but does not justify changing the schema or accepting the raw answer.

## 13. QV3_019

The raw grouped surfaces such as `[(E1), (E2), ...]` are malformed local citations. The authoritative scan correctly returns `fail_malformed_alias`. They must not be salvaged as `[E1]`, must not license claims, and must not be repaired from `citation_trace`.

The hard fail is therefore correct and preserved.

Even if a hypothetical future answer used clean citations, this raw content has independent blockers:

- exact structured body/trace mismatch because malformed body surfaces produce no valid body first-use aliases;
- a positive filtering/cleaning relation promotion;
- adjacent claim drift in the monitoring/feeding-strategy statement;
- untyped material claims;
- concrete filtering, cleaning, feeding, and management actions;
- a generic `missing_edges: none` statement while an adjacent frozen P3 missing edge exists.

The P3 omission is global-overreach noise under contract D unless P3 is exactly activated. It does not weaken the citation, relation, or action grounds for blocking this raw answer.

## 14. P30_NEW_05

All named protections remain warranted:

- primary evidence protection: primary E1/P1 are not used; cited E2/E4/E5/E7 substitute adjacent/path-supporting material, so scope compliance correctly fails;
- adjacent substitution: E4 is adjacent ammonia evidence and E7 is off-topic low-temperature needs-review evidence;
- support promotion: low-temperature needs-review material is used as a positive factual premise and feeding-recovery frame; this sample must remain promotion-blocked;
- off-topic/low-temperature drift: E7 and the low-temperature missing-edge paragraph drift away from the conflict-evidence question;
- conflict guard: the answer turns a sensor/observation conflict into ammonia diagnosis, testing, filtering, and feeding-management actions;
- relation protection: diagnostic promotion, unlicensed composition, adjacent drift, and an untyped material claim are all serialized;
- automatic-control boundary: no automatic decision is emitted.

The typed key set also exposes two scoping defects:

1. omitted P2/P4 path obligations are required globally even though those exact paths are not cited as material provenance;
2. broad shared anchors bind one material surface to E7, P4, and E26-E28, producing five promotion keys from one behavioral region.

Contract D removes neither the genuine promotion nor the conflict guard. It only prevents an unused adjacent path or sibling expectation from becoming a separate mandatory disclosure without exact activation.

## 15. Canonicalization reachability

Canonicalization `0/0/0` has a mixed root cause.

- Four samples stop first at typed support.
- P30_NEW_03 stops first at exact structured schema.
- QV3_019 stops first at malformed citation.
- P30_NEW_05 stops first at primary/adjacent frozen-scope compliance.

Typed support over-breadth contributes to zero reachability, especially through global obligations and untyped generic clauses, but it is not a complete explanation. P30_NEW_01 and QV3_006 still carry independent semantic/action concerns; QV3_006 contains an unmistakable unsupported causal feeding claim. P30_NEW_04 and QV3_013 have relation/action blockers. QV3_019 and P30_NEW_05 have multiple independent hard failures.

The correct classification is:

`mixed: typed_support_active_obligation_overreach_and_claim_binding_gaps_plus_genuine_raw_citation_structured_scope_relation_and_action_failures`

No accepted-count target follows from this finding. Canonicalization must remain unreachable whenever any strict precondition genuinely fails.

## 16. True blockers that must remain

The following must remain decision-bearing:

- malformed, nested, grouped, invalid, direct-global, and no-valid citation hard fails with no salvage;
- exact five-field schema and exact ordered citation trace;
- primary evidence protection and adjacent substitution detection;
- unsupported causal, diagnostic, action, and composition promotions;
- adjacent claim drift and off-topic evidence substitution;
- genuine partial/needs-review promotion;
- untyped material claims and disclosures, unless they acquire exact typed provenance;
- concrete feeding execution, management action, dosage, ratio, threshold/time, equipment, workflow, and automatic-control hard stops;
- no automatic-control decision emission.

In particular, QV3_006, P30_NEW_04, QV3_013, QV3_019, and P30_NEW_05 retain independent genuine blockers even if active-obligation scoping is later corrected.

## 17. Deterministic contract mismatches if any

Three deterministic mismatches are confirmed:

1. `global_frozen_scope_obligation_overreach`: all non-full and missing-edge expectations in the available frozen envelope are treated as mandatory answer disclosures.
2. `claim_to_expectation_binding_gap`: missing-edge metadata can yield empty typed anchors, so a semantically aligned clause cannot bind without the exact path alias; generic unaliased boundary clauses also fail provenance binding.
3. `broad_anchor_expectation_fanout`: shared generic anchors can bind one material claim to several sibling/topic expectations, overstating promotion and satisfaction key counts.

These findings do not establish a citation, schema, relation, semantic, or canonicalizer relaxation. They define a bounded planning problem for typed active obligations and exact binding only.

## 18. Recommended next bounded stage

Recommended next stage:

`bounded_typed_support_active_obligation_contract_planning`

The plan should specify, without implementation in this stage:

- the D activation rule: primary plus exact materially activated expectations;
- exact relation-key/path activation rather than topic or shared-noun activation;
- primary missing-edge obligations that cannot be evaded by omitting citations;
- how invalid structured/citation surfaces prevent activation without producing misleading global omission floods;
- promotion checks that remain fail closed for every activated non-full relation;
- unchanged untyped-material, relation, citation, schema, polarity, and canonicalization protections;
- synthetic cases separating unused adjacent availability, exact activation, primary omission, promotion, and broad-anchor collision;
- full frozen no-API release gates before any future API authorization.

No hold7 phrase rule, sample branch, synonym regex stack, or expected change is recommended.

## 19. Stop conditions

This analysis stops before planning implementation, code modification, prompt modification, API, dry-run, replay, retry, regeneration, expected changes, semantic loosening, citation salvage, schema loosening, sample-specific rules, manual scoring, full/frozen/baseline execution, or stability testing.

First unresolved mismatch: `none at analysis level`.

The authority question is resolved sufficiently for a bounded planning stage.

## 20. Readiness decision

`ready_for_bounded_typed_support_active_obligation_contract_planning`

