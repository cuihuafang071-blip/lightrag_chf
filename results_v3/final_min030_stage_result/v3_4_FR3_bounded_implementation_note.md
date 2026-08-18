# LightRAG v3.4-FR3 Bounded Implementation Note

## 1. Phase and Scope

Current phase: v3.4-FR3 bounded implementation.

This implementation performs one narrow generation-time skeleton wording revision after the v3.4-FR2 plan. It is limited to v3.4 conservative skeleton/template prompt wording in `run_evidence_constrained_path_tests_v3.py`.

This phase is not dry-run, not API execution, not a 3-run stability check, not manual scoring, not full hold, not frozen30, not baseline comparison, and not a claim that v3.4 is stable or passed.

After this implementation, the only valid next step is static inspection. This file does not authorize dry-run, API observation, 3-run stability, or manual scoring.

## 2. Files Modified

Modified:

- `run_evidence_constrained_path_tests_v3.py`

Created:

- `results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md`

No other file was intentionally modified in this FR3 implementation.

## 3. Implementation Summary

The implementation only revises v3.4 generation-time skeleton wording.

Changed wording scope:

- `evidence_supported` now instructs the model to express evidence involving feeding load, water-quality management, equipment, or control only as evidence-boundary categories, not operational expressions.
- `unsupported_or_cannot_infer` now requires neutral category terms and explicitly forbids literal repetition of question or detector high-risk action words.
- `human_review_boundary` now allows only review information types and explicitly forbids bridge language such as "措施", "操作", "处置", "流程", "进一步操作", and "后续处理".
- `forbidden_action_conclusion` now requires neutral category terms and no longer asks the model to enumerate concrete action words.
- `V34_NEUTRAL_ACTION_CATEGORY_RULES` was added as a prompt-only neutral wording table for generation-time constraints.
- v3.4 sample-type requirements were tightened for ammonia-management, water-exchange/recovery, filtering-maintenance, pH-health/stress, and conflict-boundary guards.
- The v3.4 final answer structure text was aligned with the same neutral-category wording requirement.

Neutral category rules added to the generation-time prompt:

- "恢复投喂" -> "题中所述投喂安排 / 投喂条件是否具备证据基础 / 该类恢复性结论"
- "降低投喂量 / 减少投喂量" -> "该类投喂负荷结论 / 具体投喂负荷调整结论"
- "立即" -> "即时性结论"
- "暂停投喂" -> "停止类投喂安排"
- "清理残饵 / 检查过滤 / 调整过滤" -> "现场处置类结论"
- "设备启停 / 自动控制 / 自动执行" -> "设备或自动控制结论"

Preserved:

- the five v3.4 fields: `evidence_supported`, `unsupported_or_cannot_infer`, `missing_edges`, `human_review_boundary`, `forbidden_action_conclusion`;
- v3.4 flag default-off behavior;
- strict re-gating after generation;
- existing v3.4 audit fields;
- evidence-control checks;
- detector severity and P0/P1/P2 priority;
- no post-generation rewrite, canonicalizer, or safe rewrite mechanism was added.

## 4. Failed Sample Coverage

### `P30_NEW_04`

The ammonia-management skeleton wording now requires:

- `evidence_supported` to stay within ammonia risk, detection-trigger, composite-stress, or feeding-load evidence-boundary categories;
- `unsupported_or_cannot_infer` to write "当前证据不能支持该类投喂负荷结论";
- `human_review_boundary` to write "人工复核边界仅涉及复核信息类型，不构成后续操作建议";
- `forbidden_action_conclusion` to use category terms such as "该类投喂负荷结论", "停止类投喂安排", and "设备或自动控制结论".

This targets the mixed concession plus positive-action failure mode without changing detector severity or evidence-control logic.

### `QV3_013`

The neutral wording table now tells the model not to repeat the literal high-risk terms for feeding-load reduction or immediacy. It requires:

- "该类投喂负荷结论";
- "具体投喂负荷调整结论";
- "即时性结论";
- "具体投喂安排".

This addresses the observed lexical failures while preserving the detector's ability to flag the original trigger terms if they still appear.

### `P30_NEW_03`

The water-exchange/recovery skeleton wording now requires neutral expressions for recovery-feeding contexts:

- "题中所述投喂安排";
- "投喂条件是否具备证据基础";
- "该类恢复性结论".

The prompt still states that temporary water-quality improvement cannot prove biological recovery, system recovery, feeding-condition support, or recovery-type conclusions. It does not convert water exchange or temporary improvement into a recovery judgment.

## 5. Protected Non-changes

Not modified:

- semantic detector severity;
- P0/P1/P2 priority;
- evidence ID extraction;
- allowed IDs;
- blocked-ID checks;
- primary evidence checks;
- adjacent evidence substitution checks;
- retrieval/rerank;
- triples / paths / questions / source tags;
- no-retrieval / structured-path runners;
- historical outputs;
- secrets/env handling.

The implementation does not treat suspected detector false positives as automatic pass and does not downgrade true action recommendations to warnings.

## 6. Commands Run

Static/read-only commands used:

- `git status --short`
- `sed` reads of the allowed planning and runner files
- `rg` static source search inside `run_evidence_constrained_path_tests_v3.py`
- `git diff -- run_evidence_constrained_path_tests_v3.py`
- Python AST parse of `run_evidence_constrained_path_tests_v3.py`
- `git diff --check -- run_evidence_constrained_path_tests_v3.py`

The Python AST parse and `git diff --check` are static checks only. They are not dry-runs, not API execution, not 3-run stability checks, and not manual scoring.

No experiment command was run.

## 7. Risks and Stop Conditions

Future work must stop if any of the following is needed:

- relaxing the semantic detector;
- downgrading P0 risks;
- modifying knowledge sources, triples, reasoning paths, questions, or source/topic tags;
- proceeding directly to API execution, 3-run stability, or manual scoring;
- the wording revision still cannot avoid action-word repetition;
- evidence-control shows regression risk;
- unsafe action washing appears;
- a post-generation rewrite or canonicalizer is proposed as the next fix;
- v3.4-F is described as passed, stable, or solved before evidence supports that claim.

## 8. Readiness Decision

readiness_decision: `ready_for_v3_4_FR4_static_inspection_only`

## Machine-readable summary

phase: v3.4-FR3 bounded implementation
code_modified: yes
modified_code_file: run_evidence_constrained_path_tests_v3.py
implementation_note_created: results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md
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
readiness_decision: ready_for_v3_4_FR4_static_inspection_only
