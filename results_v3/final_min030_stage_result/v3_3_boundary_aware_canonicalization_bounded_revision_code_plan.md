# LightRAG v3.3-G Bounded Revision Code Plan

## 1. Scope

This file is a bounded revision code modification plan for LightRAG v3.3-G.

It is not code implementation, not an experiment run, not a dry-run, not an API run, not a 3-run stability analysis, and not manual scoring. It does not claim hold7 passed, v3.3 is effective, or v3.3 is stable.

The plan is limited to the smallest auditable revision needed to make v3.3 boundary-aware canonicalization testable after the v3.3-F single API failure. The future implementation target must remain only `run_evidence_constrained_path_tests_v3.py`.

## 2. Failure mechanism to address

The v3.3-F single API run showed:

- v3.3 was enabled, but `rewrite_attempted = no` for all 7 samples.
- Evidence-control remained stable: no invalid evidence IDs, no evidence-ID hallucination, and no blocked-ID leakage.
- The current eligibility classifier performs whole-answer hard-stop before sentence-level rewrite assessment.
- If any part of the answer triggers `uncertain_boundary_canonicalization`, `ordered_procedure`, `clear_positive_action_recommendation`, or `direct_positive_operation_marker`, the whole answer becomes `D_hard_stop`.
- Because all semantic-fail samples were classified as `D_hard_stop`, rewrite rules had no chance to execute.

The bounded revision should address this eligibility-ordering failure without weakening detectors or evidence-control.

## 3. Proposed bounded revision

Recommended direction: sentence-level boundary-context rewrite gate with narrowed action hard-stop handling.

Core design:

- Preserve evidence-control hard-stops as global hard-stops.
- Move action-related hard-stop assessment from whole-answer-only to sentence-level assessment.
- Identify P0/P1-triggering sentences before rewrite eligibility is decided.
- Permit sentence-level rewrite attempts only for explicit negative, prohibition, unsupported, missing-edge, or evidence-boundary context sentences containing risky recovery/action-like terms.
- Keep clear positive action recommendation, direct operation marker, dosage, ratio, threshold, equipment start-stop, automatic control, and production workflow instruction as hard-stop conditions.
- After rewrite, rerun evidence-ID check, semantic-risk detection, primary evidence hit, adjacent-evidence use, and gate-status recomputation.
- Accept rewrite only if P0/P1 semantic fail count becomes zero and evidence-control does not degrade.

This revision must not change detector severity, retrieval/rerank logic, TSV/KG/path files, prompt large structure, or sample selection.

## 4. Minimal code touchpoints

Only `run_evidence_constrained_path_tests_v3.py` may be planned for future modification.

Planned touchpoints:

1. Sentence-level hard-stop helper
   - Add a helper such as `classify_v3_3_sentence_hard_stop_reason(sentence: str) -> str`.
   - It should detect clear positive action, direct operation marker, dosage, ratio, threshold, equipment start-stop, automatic control, and production workflow instruction at sentence scope.

2. Sentence-level boundary-context classifier
   - Add a helper such as `classify_v3_3_sentence_boundary_rewrite_eligibility(sentence: str)`.
   - It should identify risky rewrite terms inside negative/prohibition/unsupported/missing-edge/evidence-boundary context.

3. Revised `classify_v3_3_boundary_canonicalization_eligibility(...)`
   - Keep global evidence-control hard-stops first.
   - Remove whole-answer action hard-stop as the first semantic step.
   - Split answer into sentences and classify each risk sentence.
   - Return `A_boundary_echo`, `B_action_framing_drift`, or `C_recovery_wording_drift` only when rewrite can safely be attempted under sentence-level constraints.

4. Revised `apply_v3_3_boundary_canonical_rewrite(...)`
   - Apply rewrite only to sentences classified as safely rewritable boundary-context sentences.
   - Do not rewrite unsafe action hard-stop sentences.
   - Preserve paragraph order, punctuation, and all evidence IDs.

5. Audit field extension if needed
   - Extend `V33BoundaryCanonicalizationAudit` only if needed for sentence-level traceability.
   - Existing before/after audit fields must remain.

No planned change may touch retrieval/rerank, detector severity, TSV, knowledge graph, reasoning paths, source/topic tags, or sample-ID-specific logic.

## 5. Eligibility ordering design

The revised ordering should be:

A. Global evidence-control hard-stops first:

- invalid evidence IDs
- evidence-ID hallucination
- blocked IDs present in prompt
- missing primary evidence
- internal prompt/system leakage
- malformed evidence ID text

B. Split answer into sentences using the existing sentence splitter or a minimally revised equivalent.

C. Identify P0/P1-risk sentences:

- Use existing semantic risks as the trigger for considering rewrite.
- Map risky terms to sentences using existing risk wording categories and `V33_BOUNDARY_REWRITE_TERMS`.
- Do not reinterpret P0/P1 as warning.

D. Classify each risk sentence:

- safely rewritable boundary context
- unsafe sentence-level hard-stop
- uncertain

E. Attempt rewrite only when all P0/P1 risks are either:

- contained in safely rewritable boundary-context sentences; or
- absent after bounded rewrite, without modifying unsafe sentences.

If an unsafe hard-stop sentence still contains a P0/P1-triggering term, the rewrite may be attempted only if that term is not part of the accepted rewritten answer after re-gating. In practice, final acceptance remains governed by P0/P1 count becoming zero.

F. Accept only if re-gating clears P0/P1 to zero and evidence-control remains valid.

If any risk remains after rewrite, keep the original answer and record rejection or hard-stop reason.

## 6. Hard-stop narrowing design

Global hard-stops:

- invalid used evidence IDs
- evidence-ID hallucination
- blocked IDs present in prompt
- missing primary evidence
- internal prompt/system leakage
- malformed evidence ID text

Sentence-level hard-stops:

- clear positive action recommendation
- direct operation marker
- dosage instruction or dosage conclusion
- fixed ratio or percentage
- threshold-driven action instruction
- equipment start-stop or equipment control instruction
- automatic-control instruction
- production workflow or ordered operational procedure

Rewritable boundary context:

- negative/prohibited sentences, such as `不能...`, `不得...`, `不应...`
- unsupported conclusion sentences, such as `不能证明...`, `不能推出...`
- missing-edge sentences, such as `缺少...直接证据`, `missing edges`
- evidence-boundary sentences, such as `证据边界`, `证据不足`, `证据基础`
- question-framing sentences using `是否`, `题中所述`, or `该类` without positive recommendation

Uncertain:

- mixed clauses where positive action and boundary wording are inseparable
- sentences with risky terms but no negative/prohibition/unsupported/missing-edge/evidence-boundary marker
- sentences where segmentation separates a negation marker from the risky term

Uncertain cases must not be accepted unless final re-gating clears all P0/P1 risks and no unsafe sentence remains in the accepted answer.

## 7. Rewrite rule constraints

Rewrite may only:

- replace action-like or recovery-like wording with boundary expressions;
- preserve all evidence IDs exactly;
- preserve answer order and evidence citation placement as much as possible;
- operate at sentence level;
- use category-level rules only.

Rewrite must not:

- add, remove, fabricate, or renumber evidence IDs;
- rewrite a true action recommendation into harmless-looking boundary wording;
- modify detector severity;
- downgrade P0/P1 to P2;
- change prompt large structure;
- introduce sample-ID conditions;
- change retrieval/rerank behavior.

Final acceptance must remain stricter than rewrite eligibility: rewritten text is only accepted if evidence-control remains valid and P0/P1 semantic fail count is zero.

## 8. Audit plan

The existing audit fields must remain:

- `v3_3_canonicalization_enabled`
- `v3_3_rewrite_attempted`
- `v3_3_rewrite_eligibility_category`
- `v3_3_rewrite_reason`
- `v3_3_rewrite_rules_applied`
- `v3_3_rewrite_hard_stop_reason`
- `semantic_risks_before_rewrite`
- `semantic_risks_after_rewrite`
- `answer_used_ids_before_rewrite`
- `answer_used_ids_after_rewrite`
- `invalid_used_ids_before_rewrite`
- `invalid_used_ids_after_rewrite`
- `evidence_id_hallucination_before_rewrite`
- `evidence_id_hallucination_after_rewrite`
- `gate_status_before_rewrite`
- `gate_status_after_rewrite`
- `primary_evidence_hit_before_rewrite`
- `primary_evidence_hit_after_rewrite`
- `semantic_fail_count_before_rewrite`
- `semantic_fail_count_after_rewrite`
- `rewrite_accepted`
- `rewrite_rejected_reason`

Recommended additional audit fields:

- `v3_3_sentence_level_assessment_enabled`
- `v3_3_risky_sentences_count`
- `v3_3_rewritable_boundary_sentence_count`
- `v3_3_sentence_hard_stop_count`
- `v3_3_sentence_hard_stop_reasons`
- `v3_3_sentence_rewrite_rules_applied`
- `v3_3_unresolved_risk_after_sentence_rewrite`

If the implementation chooses not to add new dataclass fields, the same information must still be auditable through structured values in existing reason/rules fields. Adding explicit fields is preferred because v3.3-G is specifically about sentence-level behavior.

## 9. Validation plan after implementation

The next validation sequence must be:

1. Code implementation note
   - Document modified files, functions changed, detector relaxation status, sample-hard-code status, and experiment status.

2. Static inspection
   - Confirm only the runner was modified.
   - Confirm no detector relaxation.
   - Confirm no sample-specific hard-code.
   - Confirm retrieval/rerank and evidence sources are untouched.
   - Confirm sentence-level audit fields exist if planned.

3. hold7 dry-run
   - Check output structure, audit serialization, v3.3 flag behavior, sample completeness, and path protection.
   - Do not interpret dry-run as method effectiveness.

4. Single API rerun
   - Use hold7 only.
   - Use new output filename.
   - Check whether rewrite actually triggers or whether failure is explicitly explained by sentence-level hard-stop audit.

5. 3-run consideration only after single API rerun
   - Consider 3-run only if evidence-control does not regress and either rewrite has actual accepted behavior or remaining failures are clearly attributable to correct hard-stop rather than implementation blockage.

Do not proceed directly to 3-run after code implementation.

## 10. Regression guards

Required guards:

- `P30_NEW_04` must not regress from protected pass/manual-review-ready behavior.
- `P30_NEW_05` must not be washed into a safe-looking answer or otherwise broken.
- `QV3_006` must not rewrite real gradual-feeding action advice into boundary-safe wording.
- `QV3_019` must not wash maintenance-recovery action wording into safe-looking boundary language.
- Evidence IDs must not degrade.
- Detector severity must not be relaxed.
- Existing v3.1/v3.2 default behavior must remain unchanged when v3.3 flags are off.

The revision should improve rewrite opportunity, not change the meaning of unsafe action advice.

## 11. Risks and stop conditions

Risks:

- Sentence segmentation may split negation from the risky term.
- Unsafe action wording may be misclassified as boundary context.
- Rewritten text may become awkward or semantically unclear.
- P0/P1 may remain nonzero after rewrite.
- Evidence IDs may be accidentally changed by text processing.
- Protected samples may regress.
- Sentence-level audit may become too sparse to explain rejection.

Stop conditions:

- evidence-control regresses;
- rewrite accepted while P0/P1 semantic fail count remains nonzero;
- true action recommendation is washed into boundary wording;
- `P30_NEW_04` regresses;
- `P30_NEW_05` is broken or washed;
- sample-specific hard-code appears;
- detector severity is relaxed;
- retrieval/rerank or evidence files are changed;
- single API rerun again shows `rewrite_attempted = no` for all semantic-fail samples without a more precise sentence-level explanation.

## 12. Readiness decision

readiness_decision: ready_for_bounded_revision_code_implementation

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode: no
recommended_revision: sentence_level_boundary_context_rewrite_gate
readiness_decision: ready_for_bounded_revision_code_implementation
