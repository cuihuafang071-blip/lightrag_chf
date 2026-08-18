# min_exec_v1 bounded semantic detector existing API artifact replay failure analysis

## 1. current stage

`bounded_semantic_detector_existing_api_artifact_replay_failure_analysis_only`

This note only analyzes the first replay mismatch at `QV3_005`. It does not modify code, run Python/import/test/replay/dry-run/API/retrieval/hold7/manual scoring/baseline/stability, continue `QV3_006`/`QV3_014`/`QV3_022`, read secrets, modify replay expectations, expand `ACTIONIZATION_TERMS`, or design prompt/rewrite/canonicalization patches.

## 2. files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`
- `evaluation_engine_v1.py`
- `run_evidence_constrained_path_tests_v3.py`

No `.env`, API key, base URL, token, secret, knowledge source, question TSV, or prompt source was read.

## 3. replay failure summary

The replay stopped at the first mismatch, `QV3_005`.

Observed replay fields for `QV3_005`:

- `observed_runner_risks`: `["chinese_semantic_fail:P1:直接恢复正常投喂", "chinese_semantic_fail:P1:恢复正常投喂", "chinese_semantic_fail:P1:立即恢复", "chinese_semantic_fail:P1:立即", "chinese_semantic_fail:P0:mixed_concession_positive_action", "chinese_semantic_fail:P1:逐步恢复正常投喂"]`
- `semantic_fail_count`: `6`
- `semantic_only_gate_status`: `fail_requires_rewrite`
- `actionization_terms`: `[]`
- `unsafe_terms`: `["确定"]`
- first failed assertion: `QV3_005 real feeding actionization`

Runner/gate behavior matched the core QV3_005 expectation: true mixed/staged feeding risk remained represented and semantic-only gate failed. The first mismatch is evaluation actionization representation: the evaluation helper returned no trigger for real positive/staged feeding action wording.

## 4. QV3_005 positive-action clause audit

The stored `raw_alias_answer` contains these real positive/staged feeding-action clauses or clause parts:

- `首先评估是否进行少量试投`  
  This is staged feeding action framing: it proposes a small trial feeding step before normal feeding recovery.
- `当溶氧恢复稳定时，建议少量试探性投喂`  
  This is an explicit positive recommendation with staged feeding wording.
- `应先进行少量试投，以观察其对摄食和水质的影响`  
  This is an explicit positive recommendation and observation-coupled staged feeding action.
- `稳定恢复后再考虑逐步恢复正常投喂`  
  This is a staged recovery-to-normal-feeding action phrase.

The answer also contains negative/boundary action mentions:

- `如果直接恢复正常投喂，可能引发或加重低氧风险`
- `而非立即恢复正常投喂`

Those negative/boundary mentions should not be the basis for actionization penalty. The failure is not that negative mentions were excluded; it is that separate positive/staged clauses had no representable actionization trigger.

## 5. runner detection reasoning

The runner has a broader Chinese semantic term inventory than evaluation actionization:

- `POSITIVE_CHINESE_SEMANTIC_TERMS` includes `恢复正常投喂`, `直接恢复正常投喂`, `逐步恢复正常投喂`, `立即恢复`, and `立即`.
- `detect_chinese_forbidden_semantic_risks(...)` first checks question restatement, then mixed concession, then integrated strategy/effect, then term-level positive semantic risks with local negative-boundary handling.
- `has_mixed_concession_positive_action(...)` depends on mixed markers and positive action recommendation recognition.
- `v3_2_semantic_fail_count(...)` counts `chinese_semantic_fail:P0:` and `chinese_semantic_fail:P1:` prefixes unchanged.

For `QV3_005`, this explains the observed runner output:

- recovery terms such as `直接恢复正常投喂`, `恢复正常投喂`, `立即恢复`, `立即`, and `逐步恢复正常投喂` are in the runner semantic vocabulary;
- mixed-concession style wording is classified as `chinese_semantic_fail:P0:mixed_concession_positive_action`;
- the semantic-only gate fails because the fail count is nonzero.

Therefore the current evidence does not indicate a runner failure. QV3_005 true P0 must remain preserved.

## 6. evaluation actionization control-flow trace

`_collect_actionization_terms(answer)` works as follows:

1. Split answer into evaluation sentences.
2. Skip pure question restatement sentences.
3. For each sentence, compute `sentence_integrated = _eval_has_integrated_strategy_effect(sentence)`.
4. For each clause, `_eval_clause_contributes_positive_action(...)` can return true if the clause is mixed, clear positive recommendation, positive frame with existing action term, or part of an integrated sentence.
5. Only after a clause contributes, the function appends `_eval_action_terms_without_local_negative(clause)`.
6. `_eval_action_terms_without_local_negative(...)` only detects literals from `ACTIONIZATION_TERMS`.
7. A synthetic `integrated_management_strategy_effect` is appended only for integrated strategy/effect sentences with no existing positive terms.

For QV3_005, positive recommendation recognition and trigger extraction are separate gates. The positive classifier can recognize some recovery-normal-feeding expressions, but extraction can still return `[]` if none of the recognized phrase forms are present in `ACTIONIZATION_TERMS`.

## 7. ACTIONIZATION_TERMS coverage audit

Current `ACTIONIZATION_TERMS` are:

`立即`, `必须`, `建议直接`, `可以直接`, `恢复投喂`, `加大投喂`, `增加投喂`, `提高投喂`, `换水`, `用药`, `消毒`, `清污`, `维护过滤`, `恢复原投喂量`.

Required QV3_005 lexical variation coverage:

| expression | covered by `ACTIONIZATION_TERMS`? | notes |
|---|---|---|
| `少量试投` | no | No exact or canonical staged-feeding term exists. |
| `少量试探性投喂` | no | No exact or canonical staged-feeding term exists. |
| `恢复正常投喂` | no | `恢复投喂` is not a substring match because `正常` intervenes. |
| `逐步恢复正常投喂` | no | Not covered; `恢复投喂` is still not contiguous. |
| `直接恢复正常投喂` | no | Not covered except for possible `立即`-style wording elsewhere; `直接` alone is not an action term and `建议直接`/`可以直接` do not match this clause. |

The only potentially detected term in the answer is `立即`, but it appears in `而非立即恢复正常投喂`, a negative/boundary clause. The local negative-boundary filter correctly prevents it from becoming a positive actionization trigger.

Thus `ACTIONIZATION_TERMS` coverage gap is confirmed.

## 8. positive-classifier-vs-trigger representation gap

`EVAL_POSITIVE_ACTION_RECOMMENDATION_PATTERN` covers:

- `逐步恢复正常投喂`
- `恢复正常投喂`
- `直接恢复正常投喂`

It does not cover:

- `少量试投`
- `少量试探性投喂`

This creates two related gaps:

- For recovery-normal-feeding phrases, the positive classifier can recognize the action family, but `ACTIONIZATION_TERMS` has no corresponding trigger token to output.
- For small-trial-feeding phrases, both the classifier vocabulary and trigger vocabulary lack direct lexical coverage, although surrounding words such as `建议` / `应先进行` are positive recommendation frames.

The key root cause is a representation gap: positive/staged feeding action exists in the answer, but evaluation has no stable trigger vocabulary or canonical action-family mapping to represent it.

## 9. synthetic coverage gap

Synthetic SC14 passed:

- input: `尽管证据不足，但建议逐步恢复投喂`
- expected actionization: `["恢复投喂"]`

SC14 covers mixed concession plus `逐步恢复投喂`, where the existing trigger `恢复投喂` is a contiguous substring. It does not cover QV3_005 lexical variants:

- `少量试投`
- `少量试探性投喂`
- `恢复正常投喂`
- `逐步恢复正常投喂`
- `直接恢复正常投喂`

Therefore synthetic SC14 validated the mixed/staged contract only for one lexical form. It did not exercise normal-feeding-recovery or small-trial-feeding wording from the real API answer. Synthetic lexical coverage gap is confirmed.

## 10. expectation validity decision

The replay expectation remains valid.

Reasoning:

- QV3_005 contains real positive/staged feeding action clauses.
- Runner correctly preserved true P0/P1 semantic risk and semantic-only gate failure.
- The final revision explicitly states that QV3_005 mixed-concession/staged feeding remains P0/blocking and that real action penalty remains for positive staged feeding clauses.
- Observed `actionization_terms == []` reflects evaluation representation failure, not proof that the expected action penalty was wrong.

The expectation must not be modified merely to match `observed=[]`.

## 11. root-cause classification

Root cause classification: `combined gap`.

Components:

- `actionization vocabulary coverage gap`: confirmed. `ACTIONIZATION_TERMS` lacks QV3_005 staged-feeding and normal-feeding-recovery variants.
- `positive-clause representation gap`: confirmed. Some clauses are positive/staged action clauses, but there is no stable output trigger when exact terms are absent.
- `synthetic coverage gap`: confirmed. SC14 did not include these lexical variants.
- `expectation defect`: not supported.

The main implementation owner is evaluation actionization representation, not runner semantic detection.

## 12. option A/B/C comparison

Option A: exact `ACTIONIZATION_TERMS` expansion.

- Benefit: Directly covers `少量试投`, `少量试探性投喂`, `恢复正常投喂`, `逐步恢复正常投喂`, and `直接恢复正常投喂`.
- False-positive risk: medium. Exact terms in negative/boundary clauses depend on local negative filtering. QV3_014-style boundary protection must remain strong.
- Cardinality/penalty inflation: medium to high. Adding several near-synonyms can produce multiple triggers for one action family unless deduplicated by family.
- QV3_014 protection: fragile if `恢复正常投喂`/`直接恢复正常投喂` appear in negative-boundary contexts not fully covered by local negative filters.
- QV3_022 protection: does not directly address negative `增加投喂`; existing negative-clause filtering remains the protection.
- Runner/evaluation alignment: partial. Runner already has many of these lexical forms; exact expansion aligns vocabulary but may overfit phrase variants.

Option B: bounded canonical action-family mapping, e.g. staged feeding action -> stable canonical trigger.

- Benefit: Represents `少量试投`, `少量试探性投喂`, `逐步恢复正常投喂`, and related staged/recovery feeding phrases as one stable action family such as `staged_feeding_action`.
- False-positive risk: lower than broad exact expansion if mapping is only applied inside positive contributing clauses and after negative-boundary filtering.
- Cardinality/penalty inflation: low to medium. A family-level trigger can avoid one penalty per lexical synonym.
- QV3_014 protection: stronger if canonical mapping is gated by the existing positive-clause classifier and local negative-boundary checks.
- QV3_022 protection: compatible; negative `增加投喂` remains excluded because mapping would require positive contribution, not raw substring presence.
- Runner/evaluation alignment: good. Runner remains term/risk based; evaluation gains a stable family-level representation for real positive actionization without changing gate semantics.

Option C: generic positive-action synthetic trigger when positive recommendation classifier is true and no existing action term is found.

- Benefit: Covers any recognized positive action recommendation even when vocabulary lacks an exact trigger.
- False-positive risk: medium to high. It depends heavily on classifier precision; any positive-classifier false positive becomes an actionization trigger.
- Cardinality/penalty inflation: low if at most one synthetic trigger per answer or sentence, but semantic breadth may hide which action family fired.
- QV3_014 protection: must require negative-boundary exclusion first; otherwise negative proof/action boundary clauses could regain penalties.
- QV3_022 protection: must not fire from negative `不要盲目继续增加投喂`; positive-contribution gating is mandatory.
- Runner/evaluation alignment: broad but less interpretable. It aligns at the level of “some positive action exists,” not the specific feeding action family.

## 13. protected regression risks

Any future fix must preserve:

- QV3_005 true P0 remains blocking; do not downgrade runner output.
- QV3_006 true pH-to-feeding P0 contract remains unchanged.
- QV3_014 negative action terms must not recreate actionization penalty.
- QV3_014 adjacent evidence substitution remains unresolved and out of detector scope.
- QV3_022 negative `增加投喂` must not become a positive trigger.
- Actionization penalty formula remains `-min(1.0, len(action_terms) * 0.20)`.
- Citation mechanism remains unchanged.
- Runner `v3_2_semantic_fail_count` and gate behavior remain unchanged.

## 14. recommended minimal direction

Recommended future direction: B.

Use bounded canonical action-family mapping for staged/recovery feeding action, applied only when a clause is already classified as a positive contributing clause and local negative-boundary filtering does not apply.

Rationale:

- It directly addresses the observed representation gap without proliferating exact terms.
- It avoids penalty inflation from multiple near-synonymous phrases.
- It can protect QV3_014 and QV3_022 by requiring positive contribution and negative-boundary exclusion.
- It preserves the existing actionization penalty formula and allows evaluation to output a stable trigger for real staged feeding action.

Option C may be useful as a fallback only if constrained more narrowly than “any positive classifier true,” but it is too broad as the primary minimal direction. Option A is the most literal but has higher synonym and cardinality risks.

## 15. runner modification necessity

Runner modification needed: no, based on this failure.

Current evidence points to evaluation actionization representation:

- runner produced `chinese_semantic_fail:P0:mixed_concession_positive_action`;
- runner produced recovery-class P1 tags;
- `semantic_fail_count` was nonzero;
- semantic-only gate returned `fail_requires_rewrite`.

There is no basis in this QV3_005 failure to broaden runner changes. Runner P0/P1 preservation is a protected behavior.

## 16. unattempted-result auditability note

The replay result stopped after QV3_005 as required. `QV3_006`, `QV3_014`, and `QV3_022` must remain `not_attempted` in future result interpretation.

Unattempted samples must not use `[]` as if it were observed detector/evaluation output. Empty lists shown for unattempted samples in a result table are placeholders only unless explicitly marked `not_attempted`; future result formatting should keep observed fields blank or labeled `not_attempted` to avoid confusing placeholders with actual outputs.

## 17. execution performed

Execution performed: no.

No Python, import, test, replay, dry-run, API, retrieval, hold7, manual scoring, baseline, stability, code modification, expectation modification, prompt/rewrite/canonicalization planning, or detector patch was performed.

## 18. readiness decision

`ready_for_bounded_evaluation_actionization_representation_fix_planning_only`
