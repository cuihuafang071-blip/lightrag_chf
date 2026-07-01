# LightRAG v3.3-D Boundary-Aware Canonicalization Static Inspection

## 1. Scope and compliance

This document is a static inspection report for the v3.3 boundary-aware canonicalization implementation.

Inspection scope was limited to the allowed runner, v3.3-A design document, v3.3-B code modification plan, and v3.3-C implementation note. No runner execution, dry-run, API call, manual scoring, full hold, frozen30, or baseline comparison was performed.

Static checks performed:

- `git diff -- run_evidence_constrained_path_tests_v3.py`
- `git diff --check`
- `python3 -m py_compile run_evidence_constrained_path_tests_v3.py`
- read-only `rg` searches for v3.3, sample IDs, semantic fail severity, detector, retrieval, rerank, allowed IDs, and blocked IDs

`git diff --check` passed with no whitespace errors. `python3 -m py_compile run_evidence_constrained_path_tests_v3.py` passed.

## 2. File modification scope

The inspected implementation changes are scoped to:

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_code_modification_note.md`

This static inspection step creates only this inspection report:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_static_inspection.md`

No TSV, knowledge graph, reasoning path, retrieval data, rerank data, or historical v3.2 output file was modified during this inspection.

## 3. CLI flag inspection

The runner adds the required CLI flags:

- `--v3-3-boundary-aware-canonicalization`
- `--v3-3-boundary-canonicalization-audit`

Both flags are implemented as opt-in boolean flags and are off by default. The v3.3 branch is gated by these flags, so existing v3.1/v3.2 flows remain unchanged unless the new flags are explicitly enabled. The only default-surface change is the expected `--help` visibility of the new arguments.

## 4. Detector strictness inspection

No detector relaxation was found.

Observed static evidence:

- Existing semantic detector functions remain in place.
- `v3_2_semantic_fail_count` still counts only `chinese_semantic_fail:P0:` and `chinese_semantic_fail:P1:`.
- Existing `P2` warning labels remain warnings and are not used to lower `P0/P1` failures.
- The v3.3 re-gating path calls existing semantic-risk detection after rewrite.
- Acceptance requires post-rewrite `P0/P1` semantic fail count to be zero.

No change was found that downgrades `P0/P1` to `P2`, deletes semantic fail patterns, lowers `semantic_fail_count`, or bypasses existing semantic-risk detection.

## 5. No sample-specific hard-code inspection

Read-only search was performed for sample IDs including:

- `QV3_006`
- `QV3_019`
- `P30_NEW_05`
- `P30_NEW_01`
- `QV3_013`
- `P30_NEW_03`

These IDs appear only in pre-existing fixed-hold, skeleton, rollback, or v3.2-specific logic. They do not appear inside the new v3.3 boundary-aware canonicalization functions or the v3.3 post-generation re-gating branch.

No v3.3 sample-specific hard-code was found.

## 6. Retrieval/rerank untouched inspection

The v3.3 logic is placed after answer generation and after existing evidence/semantic checks. Static inspection found no v3.3 modification to:

- evidence retrieval
- topic rerank
- `min_rerank_score`
- top-k behavior
- allowed evidence IDs
- blocked evidence IDs
- path or KG loading

The implementation follows the planned post-generation canonicalization placement and does not alter retrieval/rerank behavior.

## 7. Eligibility and hard-stop inspection

The implementation includes a v3.3 eligibility classifier and hard-stop path.

Rewrite is only considered after evidence-control checks are already available. The hard-stop logic covers:

- invalid used evidence IDs
- evidence ID hallucination
- missing primary evidence hit
- blocked IDs present
- direct dosage/ratio/threshold language
- equipment start-stop or automatic control framing
- clear positive action recommendation
- production workflow instruction
- internal prompt/system leakage
- uncertain or ineligible cases

Eligible rewrite categories are limited to boundary-level drift classes:

- boundary echo
- action framing drift
- recovery wording drift

This matches the v3.3-B plan: uncertain eligibility is not rewritten.

## 8. Rewrite rule inspection

Rewrite rules are category-level and not keyed to sample IDs.

The rule set covers the planned categories:

- feeding recovery wording
- immediate recovery wording
- normal feeding wording
- equipment control
- dosage
- water exchange ratio
- maintenance recovery
- automatic control
- production workflow
- feeding load adjustment

The rewrite operates on answer wording and is designed to shift action-like wording into evidence-boundary expressions. Static inspection found no rule that intentionally adds, deletes, fabricates, or rewrites evidence IDs.

## 9. Re-gating inspection

After a rewrite attempt, the runner recomputes:

- answer evidence-ID extraction/checking
- invalid used IDs
- evidence ID hallucination
- blocked-ID presence
- semantic-risk detection
- primary evidence hit
- semantic fail count
- v3.2-style gate status

The rewritten answer is accepted only when all of the following hold:

- evidence-control does not degrade
- no invalid used evidence IDs
- no evidence ID hallucination
- primary evidence hit remains yes
- blocked IDs remain absent
- evidence IDs are preserved
- post-rewrite `P0/P1` semantic fail count is zero

If these conditions are not met, the original answer is retained and a rejection or hard-stop reason is recorded.

## 10. Audit serialization inspection

The implementation defines and conditionally serializes the required before/after audit fields when v3.3 audit output is enabled:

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

Additional original/rewritten answer fields are also present for audit traceability.

## 11. Backward compatibility inspection

The v3.3 canonicalization path is opt-in and disabled by default. With both v3.3 flags off, the existing answer generation, evidence checking, semantic-risk detection, gate-status computation, and result serialization path should remain behaviorally unchanged.

No static evidence was found that v3.3 changes v3.1/v3.2 behavior when the new flags are not provided.

## 12. Blocking issues, if any

No blocking issues were found in static inspection.

Residual caveat: this report is static only. It does not claim hold7 pass, v3.3 empirical improvement, or v3.2 stability.

## 13. Readiness decision

readiness_decision: pass_static_inspection_for_dry_run

## Machine-readable summary

code_modified_by_this_step: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode_found: no
retrieval_rerank_modified: no
readiness_decision: pass_static_inspection_for_dry_run
