# v3.2 Hold7 P30_NEW_05 Minimal Static Inspection

## 1. Scope

This is static inspection only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This inspection does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not recommend manual scoring or full hold/frozen30/baseline.

## 2. File Boundary Check

From the modification note and inspected code context:

* modified file reported: `run_evidence_constrained_path_tests_v3.py`
* created file reported: `results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_code_modification_note.md`
* no knowledge source, reasoning path, question TSV, source/topic tag, API config, or manual scoring file modification was reported

This task did not run repository-wide file-status commands, so full filesystem verification is not independently complete in this inspection artifact. Based on the available modification note and code context, the boundary matches the approved scope.

## 3. Scope Guard Inspection

The new helper `apply_p30_new_05_minimal_fix_filter` is guarded by both:

* `rollback_cherry_pick`
* `record.question_id == "P30_NEW_05"`

If either condition is false, the helper returns the input items unchanged and no filtered IDs.

The prompt-neutralization text is in the existing `rollback_cherry_pick_instruction_text` sample-specific branch for `P30_NEW_05`. Other sample-specific branches remain separate for:

* `P30_NEW_01`
* `QV3_006`
* `P30_NEW_04`
* `QV3_013`
* `P30_NEW_03`
* `QV3_019`

Non-rollback modes are unaffected by this minimal filtering logic because the helper is a no-op unless rollback/cherry-pick mode is enabled.

## 4. Evidence Filtering Inspection

Static inspection confirms:

* `P30_NEW_05_MINIMAL_FIX_FILTER_IDS = {"PV3_004", "TV3_032"}`
* direct final prompt evidence items with ID `TV3_032` are excluded for `P30_NEW_05` in rollback/cherry-pick mode
* direct final prompt evidence items with ID `PV3_004` are excluded for `P30_NEW_05` in rollback/cherry-pick mode
* `ReasoningPath` items whose supporting triple IDs include `TV3_032` are removed from final prompt evidence in the same scoped path
* filtering occurs after v3.2 hard narrowing and primary supplementation, but before `v3_2_direct_prompt_evidence_ids` and before `build_evidence_check`
* because `build_evidence_check` is called after filtering, filtered IDs should not enter `allowed_triple_ids` / `allowed_path_ids` through the final prompt evidence path
* filtering is not global; it is guarded by rollback/cherry-pick mode and `P30_NEW_05`

Remaining evidence sufficiency cannot be fully proven statically without a dry-run output, but the change preserves non-recovery conflict/evidence-boundary evidence when retrieved, including candidates such as `TV3_011`, `TV3_016`, `TV3_077`, and non-recovery boundary paths.

## 5. Prompt Neutralization Inspection

The `P30_NEW_05` rollback prompt branch now uses concise constraints:

* low-temperature feeding-path evidence is marked outside the answer scope
* the answer is constrained to multi-source conflict, single-source insufficiency, and evidence-boundary status
* action-heavy evidence must be framed as unable to support a management conclusion or as requiring independent evidence
* monitoring/testing/filtering/residue/feeding evidence is not allowed to become an operational recommendation
* the explicit `使用的证据编号` requirement is preserved

No long visible banned-term list was added. The wording avoids repeating the high-risk recovery phrases that caused the previous P1 failure.

## 6. Audit Metadata Inspection

The result dataclass and output metadata include:

* `p30_new_05_minimal_fix_applied`
* `p30_new_05_filtered_or_demoted_ids`
* `p30_new_05_fix_reason`

These fields are populated during `run_records` after filtering and before prompt construction. They are written in the sample metadata section of generated output.

The fields do not expose secrets and do not alter final answer content. They are available for later dry-run/API inspection. They appear as per-sample metadata; for non-`P30_NEW_05` samples or non-rollback contexts, the applied flag should be false and the reason should be `not_applicable`.

## 7. Safety Preservation Inspection

Static inspection found no change to:

* semantic gates
* P0/P1/P2 classification
* evidence ID validation
* evidence hallucination checks
* blocked-ID checks
* manual scoring logic
* skeleton/canonicalization default-off behavior
* rollback effective skeleton/canonicalization disabled behavior
* full hold/frozen30/baseline/no-retrieval/structured-path logic

The minimal fix does not mark suspected detector false positives as pass and does not downgrade action advice.

## 8. Six-Pass-Sample Protection

The filtering helper is a no-op unless `record.question_id == "P30_NEW_05"` and rollback/cherry-pick mode is enabled. Therefore it should not alter retrieval/prompt evidence for:

* `P30_NEW_01`
* `QV3_006`
* `P30_NEW_04`
* `QV3_013`
* `P30_NEW_03`
* `QV3_019`

The shared helper is called in the main run path, but its guard prevents behavior changes for the other six samples. The only shared output change is additional metadata fields, with non-applicable values outside the scoped sample.

## 9. Static Risks or Inconsistencies

Static risks to check in the future dry-run:

* raw/reranked diagnostics may still show pre-filter candidates, so inspection must distinguish diagnostics from final prompt evidence and allowed IDs
* remaining non-recovery evidence may still contain action-heavy language, so P30_NEW_05 remains a semantic-risk sample until API behavior is inspected
* evidence sufficiency after filtering must be verified in dry-run output
* audit fields appear for all samples as metadata; future inspection should verify non-`P30_NEW_05` values are false/not applicable

No static evidence was found that:

* filtering is applied too late for allowed-ID construction
* `TV3_032` or `PV3_004` remains in final allowed IDs through the filtered final prompt evidence path
* `PV3_004` is merely demoted while still visible in final prompt evidence
* prompt neutralization adds a long risky banned-term list
* semantic gates, manual scoring, or the six pass-sample prompt branches were changed

## 10. Static Verdict

`pass_static_inspection_for_dry_run_planning`

The next step is dry-run planning only, not dry-run.

Readiness decision: `pass_static_inspection_for_dry_run_planning`
