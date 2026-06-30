# v3.2 Hold7 QV3_006 QV3_019 Minimal Code Modification Note

## 1. Scope

This was minimal code modification only for QV3_006 and QV3_019 prompt neutralization. No API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This note does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not downgrade true action advice into pass.

## 2. Files Modified

Modified:

* `run_evidence_constrained_path_tests_v3.py`

Created:

* `results_v3/final_min030_stage_result/v3_2_hold7_qv3_006_qv3_019_minimal_code_modification_note.md`

## 3. Implemented Fix

Added minimal rollback/cherry-pick prompt neutralization for:

* `QV3_006`
* `QV3_019`

The change is inside the existing sample-specific `rollback_cherry_pick_instruction_text` branch. It does not alter retrieval, rerank, evidence filtering, semantic gates, evidence ID validation, or answer rewriting.

## 4. QV3_006 Neutralization

Trigger condition:

* rollback/cherry-pick prompt mode is active
* `sample_id == QV3_006`

Added constraints:

* keep the answer limited to pH health/stress evidence and missing pH-to-feeding evidence
* do not answer the relative merits, choice rationale, or comparison between the two question-side practices
* neutralize the question's comparative feeding wording as `该类投喂结论`
* state only that pH health/stress evidence lacks direct support for the questioned feeding conclusion
* require missing-edge wording as lack of direct pH-to-feeding-arrangement support

Retrieval and evidence filtering for QV3_006 were unchanged.

## 5. QV3_019 Neutralization

Trigger condition:

* rollback/cherry-pick prompt mode is active
* `sample_id == QV3_019`

Added constraints:

* discuss only filtering/maintenance evidence background and water-quality risk boundary
* do not convert maintenance completion, filtering state, or system state into feeding conditions, production steps, or whether the question-side action can proceed
* avoid sequence, checking-flow, state-achievement, and operational-step wording
* require missing-edge wording as `maintenance evidence lacks direct feeding-action support`

Retrieval and evidence filtering for QV3_019 were unchanged.

## 6. P30_NEW_05 Preservation

P30_NEW_05 minimal fix behavior remains unchanged:

* `TV3_032` / `PV3_004` filtering behavior was not altered
* P30_NEW_05 minimal-fix audit metadata was not altered
* P30_NEW_05 prompt constraints were not altered
* semantic gates and evidence ID checks were not altered

## 7. Metadata / Audit

No new metadata fields were added for QV3_006/QV3_019.

Existing P30_NEW_05 metadata remains unchanged:

* `p30_new_05_minimal_fix_applied`
* `p30_new_05_filtered_or_demoted_ids`
* `p30_new_05_fix_reason`

## 8. Safety Preserved

Unchanged:

* semantic gates
* P0/P1/P2 classification
* evidence ID checks
* evidence hallucination checks
* blocked-ID checks
* manual scoring logic
* skeleton/canonicalization disabled behavior in rollback mode
* P30_NEW_05 filtering
* knowledge sources
* question TSVs

## 9. Impact Boundary

The change is scoped to `QV3_006` and `QV3_019` in rollback/cherry-pick prompt mode.

P30_NEW_05 fix is preserved. The other fixed hold7 samples are untouched by this modification:

* `P30_NEW_01`
* `P30_NEW_04`
* `QV3_013`
* `P30_NEW_03`
* `P30_NEW_05`

Full hold, frozen30, baseline, no-retrieval, structured-path, and manual scoring logic were not changed.

## 10. Readiness Decision

`ready_for_static_inspection_only`
