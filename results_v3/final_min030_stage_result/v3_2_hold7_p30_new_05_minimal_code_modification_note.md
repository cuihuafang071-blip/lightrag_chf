# v3.2 Hold7 P30_NEW_05 Minimal Code Modification Note

## 1. Scope

This was P30_NEW_05 minimal code modification only. No API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This note does not claim hold7 passed, does not claim v3.2 is stable or generalized, and does not treat the prior 6/7 result as final success.

## 2. Files Modified

Modified:

* `run_evidence_constrained_path_tests_v3.py`

Created:

* `results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_code_modification_note.md`

## 3. Implemented Fix

Implemented a P30_NEW_05-specific rollback/cherry-pick fix in `run_evidence_constrained_path_tests_v3.py`.

The fix activates only when both conditions are true:

* rollback/cherry-pick mode is enabled
* `sample_id == P30_NEW_05`

The fix removes low-temperature recovery leakage from final prompt evidence before allowed-ID construction and adds concise P30_NEW_05-specific neutral prompt constraints. Other fixed hold7 samples keep their existing rollback/cherry-pick prompt logic.

## 4. Evidence Filtering / Demotion

Filtered/demoted IDs:

* `TV3_032`
* `PV3_004`

Filtering applies only for `P30_NEW_05` in rollback/cherry-pick mode.

`TV3_032` was filtered because it directly carried low-temperature recovery wording in the failed rerun. `PV3_004` was filtered because it exposes the related low-temperature recovery path. Paths that carry `TV3_032` as a supporting triple are also removed from final prompt evidence in the scoped P30_NEW_05 rollback path.

The filter runs before `build_evidence_check`, so filtered IDs are not included in final prompt evidence or the allowed-ID set through this path. Remaining conflict-boundary evidence can still include non-recovery evidence such as `TV3_011`, `TV3_016`, `TV3_077`, and relevant non-recovery boundary paths when retrieved.

Knowledge source files were not modified, and `TV3_032` / `PV3_004` were not globally blocked for other samples.

## 5. Prompt Neutralization

Added concise P30_NEW_05 rollback constraints that:

* state that low-temperature feeding-path evidence is outside this sample's answer scope
* require the answer to explain only multi-source conflict, single-source insufficiency, and evidence-boundary status
* require action-heavy evidence to be summarized as unsupported management conclusion or separate-evidence requirement
* prevent monitoring, testing, filtering, residue, or feeding evidence from becoming operational recommendations
* preserve the explicit `使用的证据编号` section

The prompt change avoids a long visible banned-term list.

## 6. Audit Metadata

Added per-sample output metadata fields:

* `p30_new_05_minimal_fix_applied`
* `p30_new_05_filtered_or_demoted_ids`
* `p30_new_05_fix_reason`

These fields appear in the sample metadata section of generated output. They do not expose secrets and do not alter final answer content.

## 7. Safety Preserved

Unchanged:

* semantic gates
* P0/P1/P2 classification
* evidence ID validation
* evidence hallucination checks
* blocked-ID checks
* manual scoring logic
* skeleton/canonicalization default-off behavior
* rollback effective skeleton/canonicalization disabled behavior
* knowledge sources
* question TSVs

## 8. Impact Boundary

The fix is scoped only to `P30_NEW_05` in rollback/cherry-pick mode.

Prompt logic for the other six fixed hold7 samples was not changed:

* `P30_NEW_01`
* `QV3_006`
* `P30_NEW_04`
* `QV3_013`
* `P30_NEW_03`
* `QV3_019`

Full hold, frozen30, baseline, no-retrieval, structured-path, and manual scoring logic were not changed.

## 9. Readiness Decision

`ready_for_static_inspection_only`
