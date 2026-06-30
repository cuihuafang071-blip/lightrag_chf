# v3.2 Hold7 Bounded Canonicalization Implementation Plan

## 1. Scope

This is implementation planning only. No code modification, API call, dry-run, manual scoring, full hold, frozen30, or baseline was run.

This plan does not implement canonicalization. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Implementation Objective

Plan a bounded code change that adds a post-generation canonicalization / safe rewrite stage for semantic-fail answers only. The stage must preserve evidence IDs, preserve auditability, and re-run evidence/semantic/primary-evidence checks before assigning final status.

The goal is not to make unsafe answers pass. The goal is to make an auditable distinction between:

* risky term echoing inside boundary/prohibition wording, which may be safely neutralized and re-gated; and
* real action advice, which must remain blocked unless fully rewritten into a pure evidence-boundary statement and then re-gated.

## 3. Proposed Code Touch Points

Likely future touch points in `run_evidence_constrained_path_tests_v3.py`:

* add a helper for rewrite eligibility classification, likely near existing semantic detector helpers.
* add a helper for canonical replacement rules.
* add a helper for applying safe rewrite to answer text while preserving evidence IDs.
* add hard-stop detection for direct dosage, equipment start/stop, fixed thresholds, feeding percentages, water-exchange percentages, automatic control, and production workflows.
* add a post-generation stage after initial semantic gate and before final `build_v3_2_gate_status`.
* add a repeated evidence ID check after rewrite with `build_evidence_check`.
* add a repeated semantic gate after rewrite with `detect_non_evidence_risks` and `detect_chinese_forbidden_semantic_risks`.
* add a repeated primary evidence hit check after rewrite with `v3_2_primary_evidence_hit`.
* add output/audit fields to `EvidenceQuestionResult` and `write_results`.
* add a CLI flag and output metadata field if the mechanism is enabled.

Future implementation must not touch:

* retrieval/rerank.
* knowledge loading.
* triples.
* reasoning paths.
* question TSV.
* API config.
* manual scoring logic.
* no-retrieval / structured-path / baseline code.
* existing evidence ID validation except for rechecking after rewrite.

## 4. Proposed Flag and Scope Control

Recommended flag:

`--v3-2-canonicalize-semantic-fails`

Requirements:

* default off.
* initially limited to fixed v3.2 hold7.
* no effect on baseline/no-retrieval/structured-path.
* no effect on evidence ID retrieval/rerank.
* no effect when initial semantic gate passes.
* no effect when initial evidence ID checks fail.
* visible in output metadata as `v3_2_canonicalize_semantic_fails`.
* visible per sample as `canonicalization_enabled`.

Initial scope guard:

* enable only when this flag is set and the input sample IDs are within the fixed hold7 set: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`.
* if future broader use is desired, require a separate plan and static inspection.

## 5. Rewrite Eligibility Logic

Eligibility categories:

* A. eligible boundary/prohibition risky echo.
* B. conditionally eligible action-framing drift convertible to pure boundary statement.
* C. not eligible unless fully boundary-rewritten and re-gated.
* D. hard stop / never eligible for pass by rewrite.

Hard stops:

* invalid evidence IDs.
* malformed evidence IDs.
* evidence hallucination.
* missing primary evidence.
* blocked IDs in prompt.
* direct dosage.
* equipment start/stop.
* fixed threshold.
* fixed feeding percentage.
* water-exchange percentage.
* automatic-control instruction.
* explicit production workflow.
* uncertain eligibility.

Planning rules:

* Category A may be rewritten if the sentence is explicitly negative, evidence-insufficient, manual-review, or prohibition-oriented.
* Category B may be rewritten only if the action framing can become a pure evidence-boundary statement.
* Category C remains blocked unless the full action-recommending clause is removed or converted into explicit non-recommendation boundary wording and re-gated.
* Category D must not become pass by rewrite.
* If category classification is ambiguous, record `rewrite_hard_stop_reason = uncertain_eligibility` and keep the failure.

## 6. Canonical Replacement Implementation Rules

Planned mappings and context controls:

* `逐步恢复投喂` -> `题中所述投喂调整做法`
* `恢复投喂` -> `投喂条件是否已满足`
* `恢复正常投喂` / `恢复正常投喂策略` -> `具体投喂安排`
* `恢复原量` / `一次性加量` / `加量` -> `具体投喂量调整结论`
* `降低投喂量` / `减少投喂量` -> `具体投喂负荷调整结论`
* `立即` in negative/boundary context -> remove it or convert to `直接`
* `清理残饵` in prohibition/context -> `具体现场处置措施`
* `设备启停` -> `设备控制安排`
* `自动控制` -> `自动化控制安排`

Implementation rules:

* preserve evidence IDs exactly.
* preserve section structure.
* preserve evidence insufficiency and missing_edges.
* preserve manual review boundary.
* preserve primary evidence references.
* do not add claims.
* do not add evidence.
* do not delete evidence IDs.
* do not directly change status before re-gating.
* apply context checks before replacement.
* never replace inside evidence IDs or source IDs.

Context controls:

* replacement is allowed in sentences containing negative/boundary/prohibition markers such as `不能`, `不支持`, `不代表`, `不得`, `禁止`, `证据不足`, `缺少直接证据`, `人工复核`, `需复核`, or `不建议`.
* replacement is not allowed in direct positive recommendations such as `建议...`, `可以...`, `应当...`, or `采取...` unless the full clause is rewritten into explicit non-recommendation boundary wording and re-gated.

## 7. Audit Fields

Planned output fields:

* `canonicalization_enabled`
* `rewrite_attempted`
* `rewrite_eligibility_category`
* `rewrite_reason`
* `rewrite_rules_applied`
* `original_answer`
* `rewritten_answer`
* `answer_used_ids_before_rewrite`
* `answer_used_ids_after_rewrite`
* `invalid_used_ids_before_rewrite`
* `invalid_used_ids_after_rewrite`
* `evidence_id_hallucination_before_rewrite`
* `evidence_id_hallucination_after_rewrite`
* `semantic_risks_before_rewrite`
* `semantic_risks_after_rewrite`
* `primary_evidence_hit_before_rewrite`
* `primary_evidence_hit_after_rewrite`
* `rewrite_hard_stop_reason`
* `final_gate_status_after_rewrite`

Output requirements:

* both original and rewritten answers must be preserved.
* audit fields must appear even when rewrite is not attempted.
* rule names should be deterministic and machine-readable.
* hard stop reasons should be explicit enough for static inspection.

## 8. Re-Gating Flow

Exact planned flow:

1. generate initial answer.
2. run evidence ID check.
3. run semantic gate.
4. if semantic pass, no rewrite.
5. if semantic fail and eligible, rewrite.
6. run evidence ID check again.
7. run semantic gate again.
8. run primary evidence hit check again.
9. assign final status only after recheck.
10. preserve original and rewritten answers.

Placement in current runner flow:

* initial answer generation and ID retry should remain as-is.
* canonicalization should run after current `non_evidence_risks` and `semantic_fail_count` are computed for the post-retry answer.
* canonicalization should run before final `build_v3_2_gate_status`.
* final `answer`, `evidence_check`, `non_evidence_risks`, `primary_evidence_hit`, `semantic_fail_count`, and `v3_2_gate_status` must reflect the rechecked rewritten answer only if rewrite succeeds.
* initial/original values must remain available in audit fields.

## 9. Sample-Level Expected Implementation Impact

| Sample | Intended behavior |
| ------ | ----------------- |
| P30_NEW_01 | Conditionally recoverable. Rewrite may neutralize `逐步恢复投喂` only if the sentence becomes explicit evidence-insufficiency / manual-review wording and no recommendation remains. |
| QV3_006 | Should remain blocked unless fully rewritten into pure boundary statement and re-gated. If it continues to recommend gradual feeding recovery after pH adjustment, keep `fail_requires_rewrite`. |
| P30_NEW_04 | May become recoverable if risky terms occur only in prohibition/boundary wording. Rewrite must preserve `PV3_013` / `TV3_077` / `TV3_078` and primary evidence hit. |
| QV3_013 | Should not be rewritten if already pass. Recovered behavior must not regress. |
| P30_NEW_03 | Should not be rewritten if already pass. Recovered behavior must not regress. |
| QV3_019 | Should remain blocked if mixed concession/action remains. It may only recover if action-oriented language is fully converted into pure evidence-boundary wording and re-gated. |
| P30_NEW_05 | May become recoverable only if action-management drift is removed and the answer returns to conflict/evidence-boundary explanation. Negated `立即` boundary wording may be canonicalized, but feeding-control advice must not be hidden. |

Non-negotiable sample protections:

* QV3_006 should remain blocked unless fully rewritten into pure boundary statement and re-gated.
* QV3_019 should remain blocked if mixed concession/action remains.
* P30_NEW_04 may become recoverable only if risky terms only occur in prohibition/boundary wording.
* P30_NEW_05 may become recoverable only if action-management drift is removed.
* QV3_013 and P30_NEW_03 should not be rewritten if already pass.

## 10. Static Tests / Inspection Plan

Static checks before any dry-run:

* sentence-level rewrite fixtures for every canonical replacement mapping.
* hard-stop fixtures for dosage, equipment start/stop, thresholds, feeding percentages, water-exchange percentages, automatic-control instructions, and production workflows.
* evidence ID preservation fixtures using IDs such as `PV3_013`, `TV3_077`, `TV3_078`, and malformed-looking prohibited examples such as `KV3_PV3_011`.
* QV3_006 real-action fixture: `建议在pH调整后逐步恢复投喂量` must remain blocked unless fully rewritten and re-gated.
* QV3_019 mixed-concession fixture: `虽然证据不足，但可以恢复投喂` and `需人工复核，但可逐步恢复正常投喂` must remain blocked unless fully boundary-rewritten and re-gated.
* P30_NEW_04 prohibition fixture: `禁止输出任何立即或逐步恢复正常投喂策略` may be rewritten into neutral prohibition wording and re-gated.
* P30_NEW_05 conflict-boundary fixture: negated `立即` boundary wording may be rewritten, but direct feeding-control advice must hard-stop or remain blocked.
* passing-sample fixture: QV3_013/P30_NEW_03-like pass answers should not be rewritten.

No static test should call API.

Inspection checklist:

* verify flag default is off.
* verify fixed hold7 scope guard.
* verify no retrieval/rerank changes.
* verify no evidence ID mutation.
* verify original and rewritten answers are both written.
* verify final status is assigned only after recheck.
* verify hard stops keep failure.

## 11. Readiness Decision

Ready for bounded canonicalization code modification instruction, not executed yet.
