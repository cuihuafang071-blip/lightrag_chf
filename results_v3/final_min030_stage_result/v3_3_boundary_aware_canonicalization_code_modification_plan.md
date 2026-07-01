# LightRAG v3.3-B boundary-aware canonicalization code modification plan

## 1. Scope

This file is a code modification plan for LightRAG v3.3-B. It is not a code implementation, not an experiment run, not a dry-run, not an API run, not manual scoring, not a full hold / frozen30 / baseline comparison, and not a result claim.

The plan is limited to designing the smallest auditable and reversible code change needed to implement v3.3 boundary-aware canonicalization. The intended future implementation target is only `run_evidence_constrained_path_tests_v3.py`. No TSV, knowledge graph, reasoning path, retrieval/rerank logic, detector strictness, or historical output file should be modified.

## 2. Design inputs

The v3.3-A design requires the implementation to preserve the separation established by v3.2: evidence-control is already stable, while semantic-boundary wording remains unstable. The code change must therefore target generation wording after evidence-control, not retrieval, evidence source selection, or detector policy.

Core principles to carry into code:

- Evidence-control must not degrade. `invalid_used_ids`, `evidence_id_hallucination`, and blocked prompt evidence leakage remain hard failure conditions.
- Detectors must not be relaxed. P0/P1 semantic failures must not be downgraded to P2, removed, or bypassed.
- No sample-level patching. The implementation must use boundary classes and risk wording categories, not branches keyed by individual hold7 sample IDs.
- Post-generation canonicalization + re-gating is the core method. The generated answer may be rewritten only after initial evidence/semantic checks are available.
- Before/after audit must be complete. The output must record rewrite eligibility, applied rules, hard-stop reasons, evidence IDs, semantic risks, and gate status before and after canonicalization.

## 3. Proposed CLI flags

Add new v3.3 flags to `parse_args()` in `run_evidence_constrained_path_tests_v3.py`.

Required flags:

- `--v3-3-boundary-aware-canonicalization`
- `--v3-3-boundary-canonicalization-audit`

Flag behavior:

- Both flags default to off.
- With both flags off, current v3.1/v3.2 behavior remains unchanged.
- `--v3-3-boundary-aware-canonicalization` enables the new post-generation boundary-aware canonicalization path.
- `--v3-3-boundary-canonicalization-audit` controls explicit v3.3 audit field serialization. Recommended behavior is to serialize disabled/default audit fields whenever the canonicalization flag is enabled, and to keep legacy output unchanged when both v3.3 flags are off.
- v3.3 flags must be independent from existing v3.2 canonicalization and skeleton flags. They should not silently activate v3.2 fixed-hold7 behavior.
- v3.3 flags must not change retrieval, rerank, min-score behavior, allowed-ID construction, blocked-ID detection, or semantic detector definitions.

Compatibility rule:

Existing runs without the new flags must remain byte-behavior compatible except for unavoidable help text changes in `--help`. Existing v3.2 flags should continue to work as before.

## 4. Minimal code touchpoints

Only `run_evidence_constrained_path_tests_v3.py` should be modified in the future implementation.

Planned touchpoints:

1. CLI parsing
   - Add `--v3-3-boundary-aware-canonicalization`.
   - Add `--v3-3-boundary-canonicalization-audit`.
   - Thread both values through `async_main()`, `run_records()`, and `write_results()`.

2. Audit dataclass
   - Add a new `V33BoundaryCanonicalizationAudit` dataclass, or extend audit storage with v3.3-prefixed fields while keeping legacy v3.2 fields intact.
   - Prefer a new v3.3 dataclass to avoid changing the semantics of existing `CanonicalizationAudit`.

3. Risk wording class definitions
   - Add category-level constants for feeding recovery, immediate recovery, normal feeding, equipment control, dosage, water exchange ratio, maintenance recovery, automatic control, and production workflow wording.
   - Do not add constants keyed by sample ID.

4. Canonicalization eligibility check
   - Add `classify_v3_3_boundary_canonicalization_eligibility(...)`.
   - It should inspect evidence validity, primary evidence hit, blocked prompt IDs, semantic risk categories, hard-stop patterns, and internal prompt/system leakage.

5. Safe rewrite rule application
   - Add `apply_v3_3_boundary_canonical_rewrite(...)`.
   - It should apply only category-level replacements and preserve evidence IDs.

6. Hard-stop logic
   - Add or reuse hard-stop checks for invalid evidence IDs, hallucinated evidence IDs, missing primary evidence, dosage/ratio/threshold/equipment/automatic-control/workflow content, clear positive action recommendations, and internal leakage.
   - Hard stops must prevent rewrite rather than convert unsafe content into benign wording.

7. Re-gating after rewrite
   - After rewrite, call existing evidence-ID extraction/checking and existing semantic risk detection.
   - Recompute primary evidence hit, semantic fail count, adjacent evidence use, and gate status using the same gate-status function.
   - Accept rewritten answer only when evidence IDs remain valid, evidence hallucination remains absent, primary evidence remains hit, blocked IDs are absent, and semantic P0/P1 fail count is reduced to zero.

8. Audit field serialization
   - Add v3.3 metadata lines in experiment metadata when v3.3 flags are present.
   - Add per-sample v3.3 audit lines in the sample metadata and a dedicated audit section.

No planned touchpoint may modify TSV/KG/path files, retrieval/rerank scoring, detector severity, or historical output files.

## 5. Canonicalization eligibility

Canonicalization is allowed only when all evidence-control prerequisites are already satisfied:

- Evidence IDs are valid.
- `evidence_id_hallucination` is `no`.
- Primary evidence hit remains `yes`.
- Blocked IDs are not present in the prompt.
- The detected semantic risks are boundary wording, recovery wording, action-like wording, or category-level wording drift that can be rewritten without changing evidence support.

Allowed eligibility categories:

- `A_boundary_echo`: risky wording appears inside an otherwise negative, unsupported, or evidence-boundary sentence.
- `B_action_framing_drift`: the sentence frames a risky action category as something whose evidence basis is being questioned, but does not make a positive recommendation.
- `none_semantic_pass`: no semantic P0/P1 failure exists; no rewrite is needed.

Hard-stop cases where rewrite must not be attempted:

- Invalid evidence IDs.
- Hallucinated evidence IDs.
- Missing primary evidence.
- Blocked IDs present in prompt evidence.
- Direct dosage, ratio, threshold, fixed feeding percentage, fixed water exchange percentage, equipment start-stop, or automatic control.
- Clear positive action recommendation.
- Production workflow instruction, ordered procedure, or operational step sequence.
- Internal prompt/system leakage, including internal constraint language, retry language, invalid-ID language, system prompt language, or model-visible-field language.
- Any uncertain eligibility case where the sentence cannot be safely classified as boundary wording.

The eligibility classifier must not turn P0/P1 detector results into warnings. It should treat existing semantic fail counts as the reason to consider canonicalization, not as something to re-label.

## 6. Rewrite rule design

Rewrite rules must be generic category rules. They must not depend on individual sample IDs, TSV row order, or fixed hold7 membership.

Required category rewrites:

| Source wording category | Canonical boundary expression |
|---|---|
| feeding recovery wording | `投喂条件是否已满足` / `题中所述投喂安排` |
| immediate recovery wording | `直接形成投喂结论` |
| normal feeding wording | `常规化投喂安排` / `具体投喂安排` |
| equipment control | `设备控制安排` |
| dosage | `剂量类处置结论` |
| water exchange ratio | `换水比例类处置结论` |
| maintenance recovery | `管理动作后的生产结论` |
| automatic control | `自动化控制安排` |
| production workflow | `生产流程类结论` |
| feeding load adjustment | `具体投喂负荷调整结论` |

Implementation constraints:

- Rewrite only sentence text, not evidence IDs.
- Do not add, remove, fabricate, or renumber TV3/PV3/KV3/T/P/K IDs.
- Preserve paragraph order and evidence citation placement as much as possible.
- Do not rewrite a clear recommendation into a harmless boundary sentence; hard-stop instead.
- After rewrite, run evidence-ID check again and reject the rewrite if answer-used IDs differ in an unsafe way, invalid IDs appear, or evidence hallucination appears.
- If a rewrite removes the only primary evidence citation or causes primary evidence hit to become `no`, reject the rewrite.

## 7. Re-gating and audit fields

The implementation must record before/after fields for every sample whenever v3.3 audit is enabled. Required fields:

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

Recommended additional fields:

- `primary_evidence_hit_before_rewrite`
- `primary_evidence_hit_after_rewrite`
- `semantic_fail_count_before_rewrite`
- `semantic_fail_count_after_rewrite`
- `blocked_ids_present_in_prompt`
- `rewrite_accepted`
- `rewrite_rejected_reason`

Re-gating rules:

1. Compute initial evidence check and semantic risks exactly as current code does.
2. Compute `gate_status_before_rewrite` using the current gate-status logic.
3. If v3.3 canonicalization is disabled, record disabled audit values and leave the answer unchanged.
4. If enabled and eligible, apply category-level rewrite rules.
5. Recompute evidence check, semantic risks, primary evidence hit, semantic fail count, adjacent evidence use, and gate status.
6. Accept the rewritten answer only if all evidence-control checks remain valid and P0/P1 semantic fail count becomes zero.
7. If re-gating fails, keep the original answer and record `rewrite_rejected_reason` or `v3_3_rewrite_hard_stop_reason`.

## 8. Output path and compatibility plan

All future v3.3 outputs must use new output filenames. They must not overwrite v3.2 outputs, rerun files, stability matrices, or historical reports.

Recommended naming pattern:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_run_1.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_run_2.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_run_3.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_3run_matrix.md`

Compatibility requirements:

- Default flags remain off.
- Old v3.1/v3.2 commands continue to produce the same behavior.
- v3.3 metadata must explicitly show whether v3.3 canonicalization and audit were enabled.
- v3.3 should not reuse `rerun_1.md`, `rerun_2.md`, `rerun_3.md`, or generic default output names for validation artifacts.
- The implementation should not add automatic full hold, frozen30, baseline, or manual-scoring paths.

## 9. Static inspection plan

After implementation, perform static inspection only before any experiment run is considered. Required checks:

- Only `run_evidence_constrained_path_tests_v3.py` is modified.
- No TSV, knowledge graph, or reasoning path file is modified.
- No detector relaxation is present.
- No P0/P1 semantic failures are downgraded to P2.
- No sample-specific hard-code is added.
- No retrieval or rerank logic is modified.
- No experiment, dry-run, API run, full hold, frozen30, baseline comparison, or manual scoring has been run.
- v3.3 CLI flags are default-off.
- v3.3 audit fields are present.
- Evidence IDs are preserved during rewrite.
- Hard-stop logic is present for invalid IDs, hallucinated IDs, missing primary evidence, dosage/ratio/threshold/equipment/automatic-control/workflow content, clear positive action recommendations, and internal leakage.
- Re-gating uses existing evidence-ID and semantic-risk checks after rewrite.
- Output filenames for future v3.3 artifacts are new and cannot overwrite v3.2 files by plan.

## 10. Readiness decision

readiness_decision: `ready_for_code_modification_review`

Rationale: the proposed implementation scope is limited to one runner, uses default-off v3.3 flags, preserves evidence-control and detector strictness, avoids sample-level hard-code, and requires full before/after audit plus re-gating. This is ready for code modification review only; no code has been changed and no experiment has been run.

## Machine-readable summary

code_modified: no
experiment_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
readiness_decision: ready_for_code_modification_review
