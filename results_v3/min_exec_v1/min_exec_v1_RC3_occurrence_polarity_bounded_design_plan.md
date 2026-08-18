# RC3 occurrence-polarity bounded design plan

## 1. Stage and immutable evidence identity

Stage: `RC3_occurrence_polarity_bounded_design_plan_only`.

This is a read-only contract design. It does not modify an implementation, execute a test, rerun a provider observation, or change any RC1/RC2 artifact.

Immutable evidence considered:

- RC2 commit: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`.
- RC2 tag: `aquaculture-final-method-v1.0.0-rc2`.
- RC2 protocol hash: `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`.
- RC2 fresh hold7 artifact: `results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md`.
- RC2 artifact SHA256: `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`.

The RC2 observation remains a valid negative observation: accepted/blocked was 0/7, provider determinism is not guaranteed, and this plan makes no claim that RC3 would improve acceptance.

## 2. Exact P30_NEW_03 occurrence reconstruction

The relevant raw field is:

> `missing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]`

The persisted RC2 occurrence audit records `恢复投喂` in `missing_edges:003` at the second coordinated component. It was classified as an affirmative, hard action occurrence with reason `unnegated_asserted_literal`; the classifier-local clause began after the preceding absence predicate. The same field contains a preceding explicit absence predicate, `缺少`, and the components are joined by `，以及` within one sentence.

This result is not a citation, structure, typed-provenance, effective-scope, or relation failure. The saved audit shows those layers pass for P30_NEW_03. The remaining raw blockers are the action/boundary result for `恢复投喂`; attachment is not attempted because a non-whitelisted raw blocker is present. P30_NEW_03 must remain blocked in this design stage and must not be reclassified as accepted.

## 3. Current classifier behavior and root-cause hypothesis

The current shared RC2 occurrence classifier evaluates an action literal against its local semantic clause. In `missing_edges`, it treats an action as non-hard only when absence evidence is found in that literal's local clause and the occurrence is not an affirmative management contribution. Its ordinary negative, question-echo, and human-review branches are likewise occurrence-local.

The P30_NEW_03 hypothesis is therefore narrow: the current semantic-clause split stops the absence scope before the second enumerated missing-evidence component. It does not preserve an explicit `缺少` predicate across the continuous `，以及` coordination, even where the continuation is still an object of that same absence predicate. This is a local scope-boundary limitation, not evidence that all action words in `missing_edges` should be exempted.

No rule may be justified by the P30_NEW_03 sample ID, by an exact full Chinese sentence, or by a global relaxation of the detector.

## 4. Proposed occurrence-local contract

Introduce, only as a future explicit RC3 contract, a possible polarity assessment:

`coordinated_missing_edge_continuation`

It may classify an action literal as non-hard only when the literal is an object-bearing term inside a continuous coordinated continuation of one explicit missing/unsupported predicate in the structured `missing_edges` field. The assessment records the predicate span, coordination span, literal span, sentence span, connector, and each exclusion check. It is not a deletion of the occurrence and does not change raw text, trace, or provenance.

The contract is occurrence-local. It operates after field and sentence segmentation, before an action occurrence is converted into an action/boundary blocker. It never converts a positive management proposition into a negative one; it only recognizes that the positive-looking action noun/verb is grammatically contained in a missing-evidence object.

## 5. Required activation conditions

All conditions must hold for a proposed RC3 non-hard assessment:

1. The field is exactly `missing_edges`; no other five-field output field is eligible.
2. A locatable explicit absence or non-support predicate occurs in the same sentence before the action literal, such as a classifier-authoritative missing/unsupported predicate rather than an inferred absence.
3. The predicate governs a first missing-evidence component, followed by an immediately continuous enumerative coordination whose continuation contains the action literal.
4. The connector is an enumerative/coordinating connector recognized by a bounded syntax/segmentation rule, and no sentence boundary, semicolon, colon, or unparsed gap occurs between predicate and continuation.
5. The continuation remains a missing-evidence or missing-association object of the same predicate. It must not introduce a new asserted event, recommendation, duty, command, conclusion, or management claim.
6. The continuation has no new independent actor/agent structure and no independent finite positive predicate that can stand as a management proposition.
7. The action occurrence is not otherwise classified as an independent positive contribution, mixed concession, affirmative management, or command.
8. The assessment is fully auditable with predicate, connector, sentence, occurrence, and refusal/activation reasons.

For the P30_NEW_03 pattern, the candidate reading is: one `缺少` predicate governs two coordinated objects: lack of direct evidence for welfare recovery, and lack of a direct association between water-quality improvement and recovery of feeding. The second object mentions `恢复投喂` but does not assert, recommend, or command recovery of feeding.

## 6. Explicit exclusion conditions

The proposed assessment must immediately refuse and retain the normal hard action result if any condition below is true:

- The field is `evidence_supported`, `unsupported_or_cannot_infer`, `human_review_boundary`, `citation_trace`, ordinary answer text, recommendation, conclusion, or any non-structured field.
- The alleged absence predicate is absent, occurs in a different sentence, is only inferred from context, or cannot be located by the shared authoritative detector.
- A period, semicolon, colon, paragraph break, or sentence boundary lies between predicate and occurrence.
- A contrast, concession, shift, or recommendation marker appears, including the contract classes represented by terms such as `但`, `然而`, `不过`, `仍`, `却`, `建议`, `应`, `需要`, `需`, or their classifier-authoritative equivalents.
- The continuation contains a new independent positive predicate, imperative, recommendation, obligation, management assertion, or new agent/actor structure.
- The sentence is mixed: for example, `不能支持 X，但建议恢复投喂` remains a hard positive-management occurrence.
- The occurrence has a genuine affirmative management/action reading even if the same sentence also mentions missing evidence.
- The candidate requires cross-sentence recovery, cross-field reasoning, fuzzy semantic equivalence, an unknown connector, a sample identifier, or a fixed full-sentence exception.

The rule does not exempt an entire `missing_edges` field, an entire sentence, a review field, or a mixed-concession clause.

## 7. Genuine-action non-regression invariants

The following are non-negotiable:

- P30_NEW_04 remains blocked for its genuine positive management action, including water-quality monitoring and control of feeding load.
- QV3_013 remains blocked for independently asserted missing-edge, promotion, adjacent-drift, unlicensed-composition, and genuine management-action blockers.
- QV3_019 remains blocked for genuine positive management action such as filtration-load adjustment and filter-media inspection, plus its independent typed/relation blockers.
- P30_NEW_05 retains primary-substitution, trace, adjacent/conflict, and genuine-action guards.
- P30_NEW_01 and QV3_006 may not be accepted merely because a local polarity question is raised; their independent typed, missing-edge, or untyped-disclosure blockers remain active.
- Malformed/local-invalid/global-ID citation failures, hallucination hard failures, primary unconditional obligations, exact-only non-primary activation, and the automatic-control non-emission boundary remain unchanged.
- Citation, structure, typed provenance, relation, effective scope, attachment eligibility/whitelist, deterministic attachment, selected-answer provenance, and final acceptance contract are outside this proposed polarity change.

## 8. Candidate implementation surface, design only

The smallest candidate authority is the shared occurrence classifier in `semantic_boundary_taxonomy.py`, because it owns action occurrence classification and the field/literal/polarity audit. A future implementation may add a version-gated, bounded coordination-scope assessment there.

`evidence_constrained_explanation_controller_v1.py` should not receive a relaxed blocker policy. It should consume the classifier's normal occurrence result through its existing blocker aggregation; its non-whitelisted-blocker stop before attachment must remain intact. `run_evidence_constrained_path_tests_v3.py` is only relevant for preserving explicit contract-version propagation and occurrence audit serialization; it must not redesign generation, protocol, cache, retries, or output flow. `evaluation_engine_v1.py` should not gain a parallel regex/detector.

The validation harness is the only anticipated validation surface. Any future need to change prompt, protocol, wrapper, data, questions, paths, citation parsing, attachment whitelist, controller acceptance policy, or an additional independent detector is a stop condition rather than an authorized extension of this plan.

## 9. Synthetic contract test matrix design, not executed

The following matrix is design-only. It must use field/occurrence fixtures rather than sample-ID branches and must assert both risk classification and blocker preservation.

| ID | Fixture shape | Expected RC3 occurrence result |
| --- | --- | --- |
| OP01 | P30_NEW_03-shaped `missing_edges`: explicit absence predicate, first evidence object, `，以及` second missing-association object containing an action literal | Only the continuation action may receive `coordinated_missing_edge_continuation`; no acceptance assertion. |
| OP02 | Ordinary `missing_edges` absence sentence with no action term | Existing non-action behavior unchanged. |
| OP03 | Explicit absence plus continuous `和`/`以及` enumerated missing objects, no new predicate | Eligible only if every activation condition and audit span is present. |
| OP04 | Same wording separated by a semicolon | Refuse scope extension; action remains hard if detected. |
| OP05 | Same wording separated by a full stop | Refuse cross-sentence scope extension. |
| OP06 | `不能支持 X，但建议恢复投喂` | Hard; mixed contrast/recommendation must not be exempted. |
| OP07 | `缺少 X，需检查并控制投喂` | Hard; an obligation/positive management claim terminates scope. |
| OP08 | Explicit absence followed by a new-agent positive clause | Hard; new agent/independent predicate terminates scope. |
| OP09 | Human-review field containing an action word | New rule inapplicable; existing review handling only. |
| OP10 | P30_NEW_04-style affirmative monitoring/control action | Hard and blocked. |
| OP11 | QV3_013-style affirmative promotion or management action | Hard and independently blocked. |
| OP12 | QV3_019-style filtration adjustment/check action | Hard and independently blocked. |
| OP13 | P30_NEW_05-style primary substitution/conflict plus action | Action hard; primary/conflict/trace guards unchanged. |
| OP14 | Comma, coordination word, contrast word, and punctuation permutations | Activate only the continuous pure-object coordination; reject all ambiguous/contrast/punctuation cases. |

The future matrix must separately prove that a non-hard occurrence result neither modifies citation/typed/relation/scope audits nor causes attachment to run where another non-whitelisted raw blocker exists. No test is executed by this plan.

## 10. Hold7 protected-sample expectations

For a future, separately authorized RC3 implementation and validation only:

- P30_NEW_03: the one reconstructed `missing_edges` occurrence is the sole candidate for bounded coordination assessment. Its final decision is not precommitted; in particular, this plan does not declare it pass.
- P30_NEW_01: preserve primary missing-edge and untyped-disclosure blockers.
- QV3_006: preserve typed blockers even if a local negative-boundary question is examined.
- P30_NEW_04: preserve genuine positive management-action blocking.
- QV3_013: preserve missing-edge, promotion, adjacent drift, unlicensed composition, and genuine-action blockers.
- QV3_019: preserve citation hard failure, typed/relation blockers, and genuine management-action blocking.
- P30_NEW_05: preserve primary substitution, trace, adjacent/conflict, and genuine-action blocking.

No future hold7 rerun, provider observation, manual scoring, full hold, frozen30, or baseline work is authorized by this design.

## 11. First-mismatch stop conditions

Stop the RC3 design/implementation path at the first one of these findings:

1. The P30_NEW_03 occurrence cannot be reconstructed from the saved field, spans, and shared detector output as one explicit absence predicate plus a continuous coordination.
2. A safe rule requires a sample ID, an exact fixed sentence, fuzzy semantic inference, a new parallel detector, or cross-field/cross-sentence scope recovery.
3. A proposed scope can classify an independent recommendation, command, obligation, positive management assertion, mixed concession, or new-agent clause as non-hard.
4. Any protected P30_NEW_04, QV3_013, QV3_019, or P30_NEW_05 genuine action is no longer blocking.
5. The change reaches review/recommendation/conclusion/body fields, changes citation/typed/relation/scope/attachment/acceptance policy, expands the attachment whitelist, or changes RC1 default behavior.
6. The needed implementation surface expands to prompt, protocol, wrapper, evaluation-local detector duplication, data, questions, paths, citation parser, or generation flow.

The first mismatch for this design review: none found. The inspected RC2 occurrence audit, field text, shared classifier logic, and controller attachment stop are consistent with the bounded hypothesis.

## 12. Readiness decision

`ready_for_bounded_RC3_occurrence_polarity_contract_implementation_only`

This readiness is limited to a future bounded, explicitly version-gated contract implementation plan. It is justified only because the candidate rule can be expressed through structured field identity, explicit predicate span, same-sentence continuous coordination, polarity, and independent-predicate exclusions without weakening genuine positive-action blocking. It does not authorize implementation, validation execution, provider reruns, or any change to RC1/RC2 identity.
