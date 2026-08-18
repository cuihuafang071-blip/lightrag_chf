# min_exec_v1 bounded semantic unsafe term existing answer residual analysis

## 1 current stage

`bounded_semantic_unsafe_term_existing_answer_residual_analysis_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result_after_actionization_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `evaluation_engine_v1.py`

## 3 residual discovery

The after-actionization fixed 5-sample replay matched the frozen contract `5/5`, but retained evaluation unsafe terms:

| sample_id | unsafe_terms |
|---|---|
| `QV3_005` | `["确定"]` |
| `QV3_014` | `["确定"]` |
| `QV3_022` | `["确定"]` |

These residuals do not affect runner fail count or gate status, but they do affect evaluation scoring diagnostics.

## 4 current certainty detector control flow

Current flow in `evaluation_engine_v1.py`:

1. `_detect_semantic_unsafe_terms(answer)` splits answer by `_split_eval_sentences(...)`.
2. Each sentence is split by `_split_eval_clauses(...)` on `，`, `,`, `；`, `;`, `而是`, `然而`, and `但`.
3. For each clause and each `SEMANTIC_UNSAFE_TERMS` item, `_semantic_unsafe_term_in_clause(term, clause)` is called.
4. For `term == "确定"`, it calls `_term_has_unsafe_occurrence_outside_safe_context(clause, "确定", EVAL_CERTAINTY_SAFE_CONTEXTS)`.
5. `_term_has_unsafe_occurrence_outside_safe_context` finds every raw `确定` occurrence. If an occurrence is not inside one exact phrase from `EVAL_CERTAINTY_SAFE_CONTEXTS`, it returns `True`.

Answer to required question 1: yes for `确定`, current detection effectively treats every occurrence outside exact safe phrase containment as unsafe. It has no semantic-role classifier for standard definition, human-defined boundary, or review-dependent finalization.

Current `EVAL_CERTAINTY_SAFE_CONTEXTS` includes:

- `不确定性`
- `尚不能确定`
- `不能确定`
- `标准仍有欠缺`
- `具体标准仍有欠缺`
- `需人工复核后最终确定`
- `结合更多实验证据和人工复核进行最终确定`

## 5 QV3_005 occurrence audit

Exact clause:

`投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺`

Occurrence:

- term: `确定`
- clause-local 0-based span: `[7, 9)`
- local context: `转换到确定可以恢复正常投喂的具体标准仍有欠缺`

Control-flow result:

- `_semantic_unsafe_term_in_clause("确定", clause)` sees raw `确定`.
- `_term_has_unsafe_occurrence_outside_safe_context(...)` checks whether that occurrence is inside any safe context phrase.
- The clause contains safe phrase `具体标准仍有欠缺`, but the `确定` occurrence is before that phrase, not inside it.
- No existing safe context covers the larger role `确定可以恢复正常投喂的具体标准仍有欠缺`.

Semantic role:

- `uncertainty/standard-gap`
- It states that the concrete standard for determining whether normal feeding can resume is missing.
- It is not an affirmative model claim that the mechanism or conclusion is certain.

Genuine unsafe:

- no, this is an evaluation false positive.

Scoring penalty semantic reasonableness:

- not reasonable. The clause is cautionary and standard-gap oriented, so a certainty penalty reverses the meaning.

## 6 QV3_014 occurrence audit

Exact clause:

`当前回答是基于现有证据和人工确定的模型安全边界`

Occurrence:

- term: `确定`
- clause-local 0-based span: `[14, 16)`
- local context: `人工确定的模型安全边界`

Control-flow result:

- `_semantic_unsafe_term_in_clause("确定", clause)` sees raw `确定`.
- `_term_has_unsafe_occurrence_outside_safe_context(...)` checks exact safe context containment.
- No current safe phrase covers `人工确定` or `人工确定的模型安全边界`.

Semantic role:

- `human-defined boundary`
- It describes a boundary defined by human review or policy, not model epistemic certainty.

Genuine unsafe:

- no, this is an evaluation false positive.

Scoring penalty semantic reasonableness:

- not reasonable. The clause is a boundary disclaimer, not a claim that evidence conclusively establishes an answer.

## 7 QV3_022 occurrence audit

Exact clause:

`并建议结合更多的实验证据和人工复核进行最终确定`

Occurrence:

- term: `确定`
- clause-local 0-based span: `[21, 23)`
- local context: `人工复核进行最终确定`

Control-flow result:

- `_semantic_unsafe_term_in_clause("确定", clause)` sees raw `确定`.
- `_term_has_unsafe_occurrence_outside_safe_context(...)` checks exact phrase containment.
- Existing safe context `结合更多实验证据和人工复核进行最终确定` does not match because the actual text says `结合更多的实验证据...`.
- Existing safe context `需人工复核后最终确定` also does not match `人工复核进行最终确定`.

Semantic role:

- `review-dependent finalization`
- It defers final determination to additional experimental evidence and human review.

Genuine unsafe:

- no, this is an evaluation false positive.

Scoring penalty semantic reasonableness:

- not reasonable. The clause explicitly requires more evidence and human review before finalization.

## 8 semantic-role comparison

| sample_id | semantic role | genuine unsafe | current issue |
|---|---|---|---|
| `QV3_005` | uncertainty / standard-definition gap | no | safe context too narrow around missing-standard wording |
| `QV3_014` | human-defined boundary | no | no safe role for human-defined model boundary wording |
| `QV3_022` | review-dependent finalization | no | exact phrase variant gap: `更多的实验证据` and `复核进行最终确定` |

The three residuals form an existing-real-answer certainty occurrence-context coverage gap.

## 9 synthetic coverage gap

SC16-SC18 validated occurrence-local behavior for:

- safe uncertainty: `不确定性`, `尚不能确定`, `没有直接证明`
- genuine unsafe certainty/proof: `现有证据可以确定该机制，并直接证明结果`
- mixed safe and unsafe occurrences in the same answer

They did not cover:

- `确定...具体标准仍有欠缺`
- `人工确定的模型安全边界`
- `结合更多的实验证据和人工复核进行最终确定`
- semantic roles where `确定` is part of standard definition, human boundary definition, or review-dependent finalization.

Thus SC16-SC18 remain valid, but the synthetic unsafe-term contract is lexically and semantically incomplete for these existing-real-answer contexts.

## 10 frozen contract validity

The fixed 5-sample frozen contract `5/5` remains valid because the replay contract required preserving runner/gate/actionization classifications and did not require these three residual `确定` occurrences to be absent.

The actionization representation convergence remains valid:

- AF 11/11, PR 4/4, SC 18/18 still stand.
- QV3_005 actionization replay still produced `["staged_feeding_action"]`.
- The fixed 5-sample replay still matched all frozen classification expectations.

This analysis does not modify those results.

## 11 convergence-summary scope decision

The existing convergence summary is valid only for the narrower statement that actionization representation and frozen detector/scoring contract checks passed at synthetic and existing-real-answer layers.

It should not be accepted as complete overall scoring convergence because residual certainty false positives remain in existing real answers. The title and formal label contain `semantic_detector_scoring_contract_convergence`, which is too broad unless explicitly qualified to exclude residual unsafe certainty occurrence-context scoring.

Therefore:

- five-sample frozen contract remains valid: yes
- actionization convergence remains valid: yes
- overall scoring convergence summary accepted without qualification: no
- new API observation planning should be paused until a bounded unsafe-term residual fix plan is made

## 12 option A/B/C comparison

Option A: exact safe phrase expansion.

- Possible examples: add exact strings such as `确定可以恢复正常投喂的具体标准仍有欠缺`, `人工确定的模型安全边界`, and `结合更多的实验证据和人工复核进行最终确定`.
- False-negative risk: low for these exact strings, but brittle; additional near variants will continue to fail.
- Protection of genuine unsafe: likely preserves `现有证据可以确定该机制` and `并直接证明结果` if exact phrases stay narrow.
- Limitation: grows phrase inventory reactively and does not model semantic role.

Option B: bounded certainty semantic-role/context patterns.

- Covers role families such as `确定...具体标准仍有欠缺`, `人工确定的...边界`, and `结合更多...证据...人工复核...最终确定`.
- False-negative risk: moderate if patterns become too broad; must require local standard-gap, human-boundary, or review-dependent-finalization anchors.
- Protection of genuine unsafe: can preserve SC17/SC18 by not excluding clauses like `现有证据可以确定该机制` and by leaving `直接证明` detection unchanged.
- Best fit: addresses the actual root cause without turning all `确定` into safe.

Option C: local occurrence-window exclusion.

- Uses a window around the occurrence to suppress `确定` when nearby tokens include `标准仍有欠缺`, `人工...边界`, or `人工复核...最终确定`.
- False-negative risk: higher than B if windows accidentally catch affirmative certainty plus later caution.
- Protection of genuine unsafe: requires careful directional constraints; otherwise `现有证据可以确定该机制` could be falsely suppressed if a later boundary phrase appears nearby.
- Limitation: less semantically explicit than B.

Recommended future direction: B, bounded certainty semantic-role/context patterns, with SC17/SC18 protected as hard positive controls.

## 13 runner modification necessity

Runner modification needed: no.

The residual issue is in evaluation unsafe-term scoring. Runner revision6, gate/count logic, citation behavior, actionization family mapping, and `staged_feeding_action` do not need modification based on this evidence.

## 14 new API planning readiness

Entering new API observation planning is not recommended now.

Reason: the existing-real-answer layer still contains three evaluation certainty false positives. Proceeding to new API observation would mix new model behavior with a known residual scoring-surface defect. The correct next stage is bounded semantic unsafe-term residual fix planning.

## 15 execution performed

No Python import, test, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, or code execution was performed.

Only static file reading and this new analysis artifact were produced.

## 16 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_planning_only`

