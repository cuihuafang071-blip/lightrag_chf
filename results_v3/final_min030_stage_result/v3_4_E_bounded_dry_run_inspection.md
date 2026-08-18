# LightRAG v3.4-E Bounded Dry-run Inspection

## 1. Phase and Scope

Current phase: v3.4-E bounded dry-run inspection.

This document inspects one no-API dry-run of the v3.4 generation-time conservative skeleton/template mechanism on the fixed hold7 input.

This phase is not API execution, not experiment scoring, not manual scoring, not full hold, not frozen30, not baseline comparison, not a hold7 pass claim, and not a claim that v3.4 is stable.

The dry-run validates only structure:

- v3.4 flag wiring
- protected-sample skeleton triggering
- prompt insertion of the five-field skeleton
- v3.4 audit field serialization
- result file format

It does not validate real model compliance, semantic quality, answer correctness, or manual-scoring readiness.

## 2. Dry-run Command

Command executed:

```bash
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_output.md \
  --dry-run \
  --v3-4-use-conservative-skeleton-template
```

Output file:

- `results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_output.md`

Dry-run status:

- command completed
- sample count: 7
- API call: no
- dotenv/env loading: no, because `--dry-run` bypasses `load_dotenv()` and `require_env()`
- manual scoring: no

## 3. Environment Note

The first dry-run attempts failed before runner logic because the current Python interpreter lacked declared project dependencies:

- `tiktoken`
- `pipmaster`
- `tenacity`

These packages are listed in `requirements.txt` and were installed into the local Python environment. No project file, knowledge file, question file, source/tag file, or historical output was modified by dependency installation.

After these dependencies were available, the bounded dry-run completed.

## 4. Structural Inspection Summary

Parsed dry-run output facts:

| Field | Result |
|---|---:|
| sample_count | 7 |
| samples | `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05` |
| `dry_run：是` lines | 8 |
| `v3_4_skeleton_enabled：yes` | 7 |
| `protected_sample_guard_triggered：yes` | 7 |
| v3.4 audit sections | 7 |
| complete five-field `skeleton_fields_present` | 7 |
| `evidence_supported_present：yes` | 7 |
| `unsupported_or_cannot_infer_present：yes` | 7 |
| `missing_edges_present：yes` | 7 |
| `human_review_boundary_present：yes` | 7 |
| `forbidden_action_conclusion_present：yes` | 7 |
| `semantic_boundary_recheck_result：pass` | 7 |
| `evidence_control_recheck_result：pass` | 7 |

Important limitation: the pass values above are dry-run structural recheck results on placeholder answers, not real API answer quality.

## 5. Sample-level Trigger Check

| sample_id | v3.4 skeleton type | protected guard | trigger status |
|---|---|---|---|
| `P30_NEW_01` | `ph_health_stress_boundary` | yes | triggered |
| `QV3_006` | `ph_health_stress_boundary` | yes | triggered |
| `P30_NEW_04` | `ammonia_management_boundary` | yes | triggered |
| `QV3_013` | `ammonia_management_boundary` | yes | triggered |
| `P30_NEW_03` | `water_exchange_recovery_boundary` | yes | triggered |
| `QV3_019` | `filtering_maintenance_boundary` | yes | triggered |
| `P30_NEW_05` | `conflict_evidence_boundary_guard` | yes | triggered |

This confirms that all protected hold7 samples reached the v3.4 generation-time skeleton path in dry-run.

## 6. Five-field Skeleton Check

The prompt for each sample contains the required v3.4 fields:

- `evidence_supported`
- `unsupported_or_cannot_infer`
- `missing_edges`
- `human_review_boundary`
- `forbidden_action_conclusion`

The dry-run placeholder answer was adjusted to include these same five fields when the v3.4 skeleton is enabled. This allows the no-API dry-run to validate v3.4 audit field detection without pretending to be an API answer.

This placeholder is explicitly marked as dry-run text and does not represent model compliance or substantive answer quality.

## 7. Evidence-control and Re-gating Boundary

The dry-run output confirms that v3.4 audit serialization is connected after existing checks. The runner still computes:

- evidence ID check
- semantic risk detection
- primary evidence hit
- adjacent evidence use
- blocked-ID-in-prompt check
- `build_v3_2_gate_status`

The v3.4 audit records `semantic_boundary_recheck_result` and `evidence_control_recheck_result` after those checks.

Because this is a dry-run placeholder, evidence-control pass only means no invalid IDs or hallucinated IDs were introduced by the placeholder. It is not a claim that API-generated answers will preserve evidence-control.

## 8. Protected-sample Boundary Check

Static and dry-run evidence jointly confirm:

- `P30_NEW_04` uses `ammonia_management_boundary`.
- `P30_NEW_05` uses `conflict_evidence_boundary_guard`.
- Both samples have protected guard enabled.
- The prompts contain field-level restrictions against fixed feeding actions, equipment/control conclusions, residual-feed/filtering action lists, and automatic-control workflows.

This does not claim protected-sample pass or stability. It only confirms dry-run routing and prompt structure.

## 9. Files and Boundary Status

Files created in v3.4-E:

- `results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_output.md`
- `results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_inspection.md`

Code modified during v3.4-E:

- `run_evidence_constrained_path_tests_v3.py`

Reason for code modification:

- The dry-run placeholder was changed so that v3.4 skeleton-enabled dry-runs emit the five required skeleton fields. This improves no-API structure validation only and does not affect the non-dry-run API path.

Protected files not modified:

- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`
- `aquaculture_questions_v3.tsv`
- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

## 10. Non-claims

This v3.4-E dry-run does not support any of the following claims:

- hold7 passed
- v3.4 is stable
- semantic-boundary failures are solved
- evidence-control is stable under API generation
- protected samples are stable
- manual scoring is allowed
- API observation is already completed
- full hold, frozen30, or baseline comparison is allowed

## 11. Readiness Decision

readiness_decision: ready_for_v3_4_F_bounded_api_observation_instruction_only

Rationale: the bounded dry-run completed without API calls, all seven protected samples triggered the v3.4 skeleton, the prompts contain the five required generation-time fields, v3.4 audit fields serialize correctly, and no protected knowledge/question/source files were modified. The next possible phase can only be a separately authorized bounded API observation instruction, not an automatic API run, not manual scoring, not full hold, not frozen30, and not baseline comparison.

## Machine-readable summary

code_modified_during_dry_run_phase: yes
modified_code_file: run_evidence_constrained_path_tests_v3.py
dry_run_output_created: results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_output.md
dry_run_inspection_created: results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_inspection.md
experiment_run: dry_run_only
dry_run: yes
api_run: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
historical_outputs_modified: no
secrets_read_or_output: no
sample_count: 7
v3_4_skeleton_triggered_count: 7
protected_sample_guard_triggered_count: 7
five_field_audit_complete_count: 7
readiness_decision: ready_for_v3_4_F_bounded_api_observation_instruction_only
