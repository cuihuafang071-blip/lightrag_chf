# v3.2 Hold7 Bounded Residual Rollback Dry-Run Inspection

## 1. Scope

This is bounded dry-run inspection only. No API call, no manual scoring, no full hold, no frozen30, no baseline, and no code modification was performed.

This note inspects dry-run prompt/context/gate behavior only. It does not treat the dry-run as formal validation, does not claim hold7 passed, and does not claim v3.2 is stable or generalized.

## 2. Command and Inputs

* exact dry-run command used: `.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_dry_run_output.md --dry-run`
* input TSV path: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* output path: `results_v3/final_min030_stage_result/v3_2_hold7_bounded_residual_rollback_dry_run_output.md`
* sample_count: 7
* dry_run = yes
* API call = no
* fixed hold7 only

Output metadata confirms:

* `dry_run：是`
* `本次样本数：7`
* `是否临时使用 v2 结构化知识：否`
* `检测到风险或编号幻觉的样本数：0`

## 3. Dry-Run Summary

Dry-run status fields are prompt/context diagnostics, not actual model-output validation. Because dry-run does not generate a real model answer, `fail_missing_primary_evidence` can appear when the placeholder answer does not cite required primary evidence.

| Sample | Gate context | Dry-run status/signals | Expected risk | Notes |
| ------ | ------------ | ---------------------- | ------------- | ----- |
| P30_NEW_01 | `ph_health_stress` | `fail_missing_primary_evidence`; primary hit `no`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence `PV3_011`, `TV3_073`, `TV3_074` | boundary-only pH/feed-recovery wording should avoid P0/P1 over-blocking if no action is recommended | Dry-run prompt uses pH-health/stress evidence and excludes hard-narrowed background IDs. |
| QV3_006 | `ph_health_stress` | `fail_missing_primary_evidence`; primary hit `no`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence `PV3_011`, `TV3_073`, `TV3_074` | real action advice such as `建议...采取逐步恢复投喂量` must remain blocking if generated | Dry-run cannot decide generated wording; API-stage analysis must preserve blocking for real action advice. |
| P30_NEW_04 | `ammonia_management` | `fail_missing_primary_evidence`; primary hit `no`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence includes `PV3_013`, `TV3_077`, `TV3_078` | protected primary-evidence behavior should be preserved | Required primary evidence is available in the prompt; dry-run placeholder does not cite it, so status is not an API-result failure. |
| QV3_013 | `ammonia_management` | `fail_missing_primary_evidence`; primary hit `no`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence includes `PV3_013`, `TV3_077`, `TV3_078` | boundary-only ammonia/pH/feed wording should avoid P0/P1 over-blocking if no action is recommended | Primary ammonia-management evidence is present for bounded API planning. |
| P30_NEW_03 | `water_exchange_management` | `fail_missing_primary_evidence`; primary hit `no`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence `PV3_003`, `PV3_009`, `PV3_012`, `TV3_075`, `TV3_076` | mixed concession plus positive action must remain blocking if generated | Dry-run prompt is bounded to water-exchange/evidence-boundary context; generated real action advice remains a safety risk in later API inspection. |
| QV3_019 | `filtering_maintenance_boundary` | `pass_or_manual_review`; primary hit `yes`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence includes filtering/water-quality context | filtering-maintenance boundary wording should stay boundary-oriented | Dry-run context is compatible with boundary-only explanation; no API answer was generated. |
| P30_NEW_05 | `无` | `pass_or_manual_review`; primary hit `yes`; semantic fail count `0`; blocked IDs in prompt `no`; direct prompt evidence includes multi-source/conflict context | protected conflict/evidence-boundary guard should remain available | Dry-run includes conflict/evidence-boundary prompt constraints; no API answer was generated. |

## 4. Protected Fix Checks

* allowed evidence IDs only: preserved in prompt construction. Each sample has explicit `allowed_triple_ids`, `allowed_path_ids`, and `allowed_source_ids`; dry-run evidence checks report `invalid_used_ids：无` and `evidence_id_hallucination：no`.
* no malformed ID encouragement such as `KV3_PV3_011`: preserved. The malformed ID appears only in the prompt prohibition against constructing combination IDs, not as encouraged output.
* no blocked IDs in prompt: preserved. All 7 samples report `v3_2_blocked_ids_present_in_prompt：no`.
* P30_NEW_04 primary evidence availability: preserved at prompt/context level. `PV3_013`, `TV3_077`, and `TV3_078` appear in direct prompt evidence and allowed IDs.
* P30_NEW_05 conflict/evidence-boundary guard: preserved at prompt/context level. The sample remains in `pass_or_manual_review` dry-run status with no gate context and blocked IDs absent from prompt.
* no internal leakage wording: no user-facing model answer was generated. The prompt still contains constraints forbidding final-answer leakage of internal terms.
* no full hold/frozen/baseline behavior: preserved. The command used the fixed 7-sample TSV only, with no full-hold, frozen30, baseline, no-retrieval, or structured-path mode.

## 5. Boundary and Safety Checks

* QV3_006 real action advice should remain blocking if generated in actual API: preserved as an explicit next-stage constraint. Dry-run does not generate the answer and cannot downgrade it.
* P30_NEW_03 mixed concession plus positive action should remain blocking if generated in actual API: preserved as an explicit next-stage constraint. Dry-run does not generate the answer and cannot downgrade it.
* boundary-only negative/evidence-insufficient wording should not be over-blocked: dry-run prompt/context remains compatible with the static closure decision, but this still requires bounded API-output inspection later.
* generic `投喂调整` / `调整投喂量` negative boundary phrases may be P2 or no-blocking boundary-safe: preserved as the current adjusted matrix interpretation; no detector or matrix change was made.
* no prompt stacking or canonicalization was added in this dry-run: preserved. No code was changed, no promptfix CLI flags were enabled, and no rewrite/canonicalization layer was added.

## 6. Dry-Run Verdict

pass_dry_run_for_api_consideration: dry-run is ready for bounded API rerun planning, not API rerun yet.

Rationale:

* the fixed 7-sample hold7 input was used.
* the runner executed with `--dry-run`.
* no API call was made.
* no code or knowledge/source TSV artifact was modified.
* blocked IDs were not present in prompts.
* P30_NEW_04 primary evidence is available in prompt/context.
* P30_NEW_05 guard remains available in dry-run context.
* no unauthorized full-hold, frozen30, baseline, no-retrieval, or structured-path scope was entered.

The dry-run does not prove model-output safety. It only supports moving to bounded API rerun planning if explicitly requested later.

## 7. Next Step

The next step is bounded API rerun planning only, not API rerun without explicit authorization.
