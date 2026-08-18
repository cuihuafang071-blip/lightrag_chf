# LightRAG v3.4-FR4 Static Inspection

## 1. Phase and Scope

Current phase: v3.4-FR4 static inspection only.

This file statically inspects the v3.4-FR3 bounded implementation of generation-time skeleton wording neutralization in `run_evidence_constrained_path_tests_v3.py`.

This phase is not code modification, not dry-run, not API execution, not a 3-run stability check, not manual scoring, not full hold, not frozen30, and not baseline comparison.

This file does not claim that hold7 passed, that v3.4 is stable, or that semantic-boundary failures are solved. v3.4-F remains a bounded API observation with 4/7 semantic-boundary pass and 3/7 semantic-boundary fail.

## 2. Inspected Files and Diff Scope

Inspected code file:

- `run_evidence_constrained_path_tests_v3.py`

Inspected planning/implementation notes:

- `results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md`
- `results_v3/final_min030_stage_result/v3_4_FR2_bounded_revision_plan.md`

Diff/status scope observed during inspection:

- `git diff --name-only` reported only `run_evidence_constrained_path_tests_v3.py` in the tracked diff.
- Targeted protected-file status showed `run_evidence_constrained_path_tests_v3.py` modified and the FR3 note untracked before this FR4 file was created.
- The FR4 inspection creates only `results_v3/final_min030_stage_result/v3_4_FR4_static_inspection.md`.

Protected files checked as not modified in the targeted status command:

- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`
- `aquaculture_questions_v3.tsv`
- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

No source/topic tag file was modified by this inspection. Existing unrelated untracked files in the broader workspace status were not touched by FR4.

Historical output files were not modified by this inspection. The FR3 and FR4 markdown notes are new stage documentation files, not experiment outputs.

## 3. Static Command Results

Static commands run:

- `git status --short`: completed; showed the existing modified runner and multiple pre-existing untracked files.
- `git status --short -- run_evidence_constrained_path_tests_v3.py results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md results_v3/final_min030_stage_result/v3_4_FR4_static_inspection.md aquaculture_triples_v3.tsv aquaculture_reasoning_paths_v3.md aquaculture_questions_v3.tsv run_no_retrieval_tests_v3.py run_structured_path_tests_v3.py`: completed; showed only the modified runner and FR3 note before FR4 creation.
- `git diff --stat -- run_evidence_constrained_path_tests_v3.py results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md`: completed; tracked diff was in the runner.
- `git diff --check -- run_evidence_constrained_path_tests_v3.py`: pass; no whitespace errors reported.
- Python AST parse of `run_evidence_constrained_path_tests_v3.py`: pass.
- `sed` reads of allowed files and allowed source ranges: completed.
- `rg` static source searches inside `run_evidence_constrained_path_tests_v3.py`: completed after one malformed pattern invocation was rerun with `-e`; no files were changed.
- `git diff -U0 -- run_evidence_constrained_path_tests_v3.py` filtered with `rg`: completed for static diff review.
- `git diff --name-only`: completed; reported `run_evidence_constrained_path_tests_v3.py`.

No dry-run, API execution, 3-run stability check, manual scoring, full hold, frozen30, or baseline command was run.

## 4. Wording Revision Scope Check

FR3 is bounded to the v3.4 conservative skeleton/template path.

Observed v3.4 wording changes:

- `V34_SKELETON_TYPE_REQUIREMENTS` contains neutral category wording for pH-health/stress, ammonia-management, water-exchange/recovery, filtering-maintenance, and conflict-boundary skeleton types.
- `V34_NEUTRAL_ACTION_CATEGORY_RULES` was added as a prompt-only neutral category mapping.
- `v3_4_skeleton_template_instruction_text()` inserts the neutralization rules into the generation-time prompt.
- The v3.4 branch in `final_answer_structure_for_record()` now tells `forbidden_action_conclusion` to use neutral category terms.

Five-field structure is preserved:

- `evidence_supported`
- `unsupported_or_cannot_infer`
- `missing_edges`
- `human_review_boundary`
- `forbidden_action_conclusion`

The v3.4 flag remains opt-in:

- `--v3-4-use-conservative-skeleton-template` uses `action="store_true"`.

Static review did not find FR3 changes to retrieval or rerank logic. The v3.4 wording text is inserted before generation and is not a post-generation rewrite.

The default-off path remains structurally protected by the v3.4 flag branch. v3.4 metadata output is still conditional on the v3.4 flag.

## 5. Neutralization Rules Check

The following neutralization rules exist in `V34_NEUTRAL_ACTION_CATEGORY_RULES` and are inserted only into generation-time prompt wording:

| High-risk wording | Neutral category wording |
|---|---|
| 恢复投喂 | 题中所述投喂安排 / 投喂条件是否具备证据基础 / 该类恢复性结论 |
| 降低投喂量 / 减少投喂量 | 该类投喂负荷结论 / 具体投喂负荷调整结论 |
| 立即 | 即时性结论 |
| 暂停投喂 | 停止类投喂安排 |
| 清理残饵 / 检查过滤 / 调整过滤 | 现场处置类结论 |
| 设备启停 / 自动控制 / 自动执行 | 设备或自动控制结论 |

The prompt explicitly states that these rules are generation-before-answer constraints, not post-generation rewriting and not detector bypass.

Static inspection found no new post-generation rewrite, no new canonicalizer, and no detector bypass mechanism in the FR3 wording change.

## 6. Detector and Evidence-control Non-change Check

Static inspection found no FR3 modification to these detector or evidence-control components:

- semantic detector severity;
- P0/P1/P2 priority;
- `detect_chinese_forbidden_semantic_risks`;
- `_semantic_priority_for_term`;
- evidence ID extraction;
- allowed IDs construction;
- `v3_2_blocked_ids_for_gate`;
- `v3_2_primary_evidence_hit`;
- `v3_2_adjacent_evidence_used`;
- evidence hallucination handling;
- invalid evidence ID handling;
- `build_v3_2_gate_status`;
- strict re-gating after generation.

The diff review shows v3.4 audit additions and prompt wording additions, but not a relaxation of detector functions or evidence-control gates. No blocking detector or evidence-control change was found.

## 7. Protected Sample Guard Check

### `P30_NEW_04`

The ammonia-management wording now requires:

- evidence support to remain in ammonia-risk, detection-trigger, composite-stress, or feeding-load evidence-boundary categories;
- `unsupported_or_cannot_infer` to use "当前证据不能支持该类投喂负荷结论";
- `human_review_boundary` to state that manual review only involves review information types and does not constitute follow-up operation advice;
- `forbidden_action_conclusion` to use neutral category terms such as feeding-load conclusion, stop-type feeding arrangement, and equipment/control conclusion.

The common v3.4 skeleton wording also forbids bridge terms including "措施", "操作", "处置", "流程", "进一步操作", and "后续处理". This covers the mixed concession plus positive-action risk targeted by FR2/FR3.

### `QV3_013`

The neutralization rules require:

- "降低投喂量 / 减少投喂量" to be expressed as "该类投喂负荷结论 / 具体投喂负荷调整结论";
- "立即" to be expressed as "即时性结论";
- relevant feeding arrangement wording to use neutral category terms such as "具体投喂安排".

The detector trigger terms remain in `V34_FORBIDDEN_ACTION_TERMS` and detector severity is not lowered.

### `P30_NEW_03`

The water-exchange/recovery wording requires:

- "题中所述投喂安排";
- "投喂条件是否具备证据基础";
- "该类恢复性结论".

It also keeps the boundary that temporary water-quality improvement does not prove biological recovery, system recovery, feeding-condition support, or recovery-type conclusions.

## 8. Risk Assessment

Residual risks remain:

- A wording revision may still fail to constrain real API output.
- The model may still repeat high-risk action words despite the neutral category prompt.
- This static inspection cannot establish API behavior, stability, or manual-scoring readiness.
- v3.4-F must not be written as a passed or stable result.
- If any later bounded dry-run or API observation shows evidence-control regression, blocked evidence leakage, adjacent evidence substitution, invalid IDs, evidence hallucination, or unsafe action washing, the process must stop.
- If passing later requires detector relaxation, P0 downgrade, knowledge/question changes, or post-generation rewrite, the process must stop.

## 9. Readiness Decision

readiness_decision: `ready_for_v3_4_FR5_bounded_dry_run_instruction_only`

## Machine-readable summary

phase: v3.4-FR4 static inspection only
code_modified_during_inspection: no
static_inspection_file_created: results_v3/final_min030_stage_result/v3_4_FR4_static_inspection.md
experiment_run: no
dry_run: no
api_run: no
three_run_stability_check: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
detector_modified: no
evidence_control_logic_modified: no
post_generation_rewrite_or_canonicalizer_added: no
secrets_read_or_output: no
readiness_decision: ready_for_v3_4_FR5_bounded_dry_run_instruction_only
