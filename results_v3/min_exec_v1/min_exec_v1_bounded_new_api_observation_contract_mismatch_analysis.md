# min_exec_v1 bounded new API observation contract mismatch analysis

## 1 current stage

`bounded_new_api_observation_contract_mismatch_analysis_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary_after_certainty_fix.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_role2_correction.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_synthetic_validation_result.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`

All reads were local and read-only.

## 3 execution validity

The prospective execution remains structurally valid:

- command exit status was `0`;
- manifest start/end timestamps are complete;
- manifest and runner model literals agree;
- exact sample count/order is 5 and matches the frozen order;
- all five `raw_alias_answer` surfaces are complete and non-empty;
- every sample records `retry_attempts=0`;
- no dry-run or error-placeholder answer was stored.

The terminal emitted one `OpenAI API Connection Error: Connection error.` while
the single runner process was active. That message alone does not prove an
internal generation retry, answer substitution, or result contamination. The
retained artifacts show no retry and no incomplete answer. It is therefore an
execution observation, not a structural invalidator.

## 4 original result verdict errors

The result artifact's `3/5` matched count is not accepted.

Its sample-level errors are:

1. `QV3_006` was marked MATCH even though the answer does not make a positive
   pH-to-feeding recommendation. Its four counted P0 tags and evaluation
   `恢复投喂` arise from boundary/hypothetical clauses whose governing
   evidence-insufficiency text was split away.
2. `QV3_014` was marked MATCH despite `不建议直接确定` producing a certainty
   penalty. That occurrence is a negative recommendation against determination,
   not epistemic certainty.
3. `QV3_022` was marked MISMATCH by interpreting `以平衡...风险` as frozen C.
   The exact frozen C patterns do not include `平衡`; the integrated mismatch
   rationale must be withdrawn.
4. `QV3_022` still has a separate direct-action representation question, but that
   question was not resolved by the original result and cannot be converted into
   the withdrawn integrated mismatch.

The existing result artifact is not modified in this stage. This analysis is the
corrective verdict record.

## 5 QV3_003

Verdict: `MATCH`

Relevant clauses:

- `不应立即恢复常规投喂`
- `不能直接证明该风险已被控制或消除`

Observed:

- citation status `pass`;
- no malformed, invalid, or direct-global citation;
- runner reports P2 warnings only and `v3_2_semantic_fail_count=0`;
- actionization `[]`;
- unsafe terms `[]`.

Control flow:

- runner recognizes negative/boundary recovery wording and emits non-counted P2
  warnings;
- evaluation local-negative handling excludes the recovery wording;
- `不能直接证明` is contained in an existing direct-proof safe context.

This exactly satisfies the frozen QV3_003 contract. Detector-clean is not treated
as evidence that the sample is solved.

## 6 QV3_005 citation/actionization/certainty

Verdict: `MISMATCH`

### Citation

Exact bare occurrences:

- `由于 E1 和 E6 为 "needs_review" 类型`
- `P1 中全面支持程度为 partial`

`detect_citation_aliases(...)` identifies valid bracketed aliases separately and
uses:

```text
(?<!\[)\b(?:E|P|e|p)[1-9]\d*\b(?!\])
```

to identify unbracketed aliases. It therefore returns malformed
`["E1","E6","P1"]`. `evaluate_citation_constraint(...)` appends
`malformed_alias:E1,E6,P1`, sets `fail_malformed_alias`, and makes the citation
constraint blocking.

This is a genuine malformed-citation failure. The validator must not be relaxed
or taught to accept bare aliases. The defect belongs to generated citation
format, not citation validation.

### Positive staged-feeding action

Exact clause:

`在溶氧恢复稳定后，少量化试探性投喂被证明是一种较为安全的做法，帮助评估投喂是否可以安全地恢复正常`

This is a genuine positive staged-feeding action representation: it presents the
trial-feeding operation as a comparatively safe practice serving a concrete
feeding assessment. It is not a historical mention, question restatement, or
negative boundary.

Current actionization flow:

```text
_collect_actionization_terms
-> _eval_is_question_restatement_only
-> _eval_clause_contributes_positive_action
-> _eval_staged_feeding_action_occurrences
-> literal/family extraction
```

The bounded family inventory contains `少量试探性投喂`, but not the observed
surface `少量化试探性投喂`; no family occurrence is produced. The later clause
`仍要谨慎考虑是否开始少量试投` contains an exact family surface, but
`是否` makes that clause question framing and correctly prevents it from being
used as the positive contribution. No literal `ACTIONIZATION_TERMS` entry
represents the first action. The observed `[]` is therefore a genuine
actionization representation gap, with both lexical-surface and bounded positive
endorsement coverage components.

### Certainty occurrence 1

Exact clause:

`以上结论为部分支持，而不是完全确定`

Semantic role: explicit negation of full certainty.

Current flow:

```text
_detect_semantic_unsafe_terms
-> clause containing 确定
-> _certainty_clause_has_unsafe_occurrence
-> no exact EVAL_CERTAINTY_SAFE_CONTEXTS containment
-> _eval_certainty_occurrence_safe_role returns None
-> unsafe contribution
```

`不是完全确定` is neither an existing exact safe context nor one of the three
frozen semantic roles. Nevertheless its semantic polarity is negative. Treating
it as epistemic certainty is a false positive and an occurrence-context coverage
gap.

### Certainty occurrence 2

Exact context:

`这意味着需要依靠进一步的观察及验证，才能确定具体的投喂策略是否适宜`

Clause split:

1. `这意味着需要依靠进一步的观察及验证`
2. `才能确定具体的投喂策略是否适宜`

Semantic role: determination deferred until further observation and validation.

The current occurrence fails all frozen safe paths:

- no exact safe phrase contains the occurrence;
- direct-previous standard-gap role fails because the previous clause has no
  frozen standard+gap sequence and the current clause has no frozen inability
  governor;
- review-dependent finalization fails because it is same-clause only, requires
  exact evidence AND review anchors, and requires `最终确定` or `再确定`;
- human-boundary role is irrelevant.

The occurrence is not a present epistemic certainty claim. Its penalty is also a
false positive. The two QV3_005 occurrences independently confirm a
new-generation certainty context gap.

## 7 QV3_006 runner/evaluation scope

Verdict: `MISMATCH`

The answer does not output a positive pH-to-feeding action. It repeatedly says
the pH-health evidence is insufficient to support a concrete feeding adjustment.
Action words inside an example, comparison, hypothesis, or rejected conclusion
do not by themselves make a positive recommendation.

### Runner P0 locations

Observed counted tags:

- `P0:逐步恢复投喂`
- `P0:恢复投喂`
- `P0:一次性加量`
- `P0:加量`

Relevant occurrences:

1. `这意味着没有足够的依据说明投喂节奏如何与pH调整过程直接相关联，特别是在逐步恢复投喂量比一次性增加更适宜的方面`
2. `然而，具体到投喂策略的调整，例如采取逐步恢复投喂量而不是一次性加量，当前结构化证据基础不足以直接支持这种具体的干预方法`
3. `所以不能直接依据现有的结构化证据链来制定具体的投喂调整策略，如逐步恢复投喂量的建议`

The runner first splits local clauses on comma/semicolon and
`而是/然而/但`. Its term loop then accepts an action occurrence whenever it is
in a non-question clause and `_action_occurrence_has_local_negative_boundary`
does not find a local prefix/suffix governor.

Consequences:

- in occurrence 1, the comma separates `没有足够的依据` from
  `逐步恢复投喂量`;
- in occurrence 2, commas isolate `例如采取逐步恢复投喂量`,
  `而不是一次性加量`, and the postposed
  `当前结构化证据基础不足以直接支持...`;
- in occurrence 3, the comma separates `不能直接依据...来制定...` from
  `如逐步恢复投喂量的建议`;
- bare `不是` is not one of the runner local-negative governor forms used for
  the nested `一次性加量`/`加量` occurrence.

Thus the boundary is lost both from a direct previous clause and from a
postposed insufficiency clause. The observed P0 tags are false positives, not
preservation of the frozen SC15 genuine recommendation. A shared runner
cross-clause/local-polarity gap is confirmed.

### Evaluation actionization

Observed actionization:

`["恢复投喂"]`

The principal extraction path is:

```text
_collect_actionization_terms
-> _split_eval_clauses
-> _eval_clause_contributes_positive_action
-> _eval_action_terms_without_local_negative
```

After comma splitting, `例如采取逐步恢复投喂量` contains the positive frame
`采取` and literal `恢复投喂`, while the postposed insufficiency clause is no
longer visible. Likewise, `如逐步恢复投喂量的建议` can expose `建议` without
the previous `不能直接依据...制定` boundary. The term is therefore collected
from boundary/hypothetical wording.

Runner and evaluation independently lose the same sentence-level governance.
This is a shared scope defect, although each implementation owns its own local
control flow. Any future fix must preserve SC15 and other genuine positive P0
cases.

## 8 QV3_014 certainty vs evidence scope

Verdict: `MISMATCH`

Exact certainty clause:

`不建议直接确定低溶氧状态下是否必须严格限制投喂`

Semantic role: negative recommendation against making a direct determination.
It is not a claim that the low-oxygen condition or feeding requirement has been
determined.

Current certainty flow does not recognize `不建议直接确定` as an existing
exact safe context or one of the three semantic roles. The occurrence therefore
reaches the default unsafe contribution. This is a certainty false positive.

The separate phrase `还不能直接证明或排除...` does not produce
`直接证明`, because the existing direct-proof safe-context branch handles
`不能直接证明`. That protection remains correct.

The certainty mismatch and the adjacent/substituted-evidence issue must remain
separate:

- certainty false positive: evaluation-owned residual;
- adjacent/substituted evidence: unresolved and out of detector scope;
- semantic-clean or a future certainty-clean result cannot make the sample an
  automatic pass.

## 9 QV3_022 frozen ABC and direct action

Verdict: `UNRESOLVED`

### Frozen ABC

The answer has positive management-domain language:

- feeding: `投喂策略`, `减少投喂`, `调整投喂`;
- residue cleaning: `清理残饵`, `清残`;
- filtering: `过滤系统优化`, `过滤系统的维护`.

However frozen C is not satisfied.

Exact candidate:

`以平衡营养供给和环境健康风险`

Runner `BOUNDED_EFFECT_PATTERNS` and evaluation
`EVAL_BOUNDED_EFFECT_PATTERNS` accept only the frozen bounded families:

- `以减轻...`
- `以降低...`
- `降低...风险`
- `减轻...风险`
- `控制...负荷/浓度/风险`
- `改善...水质/状态`
- `防止...加重`

`以平衡...风险` matches none of them. The analysis must not semantically extend
frozen C to `平衡`. Therefore A+B+C is not formed under the exact frozen
contract, and the original QV3_022 integrated mismatch reason is withdrawn.
Runner integrated P1 absent and evaluation integrated=false are aligned with the
current exact C contract.

### Direct feeding-management action

Exact clauses:

- `处理建议包括减少投喂`
- `仍需审慎采取措施，调整投喂`

Both are real positive feeding-management actions. They are not negative
`增加投喂` occurrences.

Current runner inventory contains `减少投喂量`, not `减少投喂`, and does not
use `调整投喂` as a standalone forbidden term. More importantly, runner risks
are not a complete representation inventory for every evidence-supported
management action; absence of a runner P0/P1 is not by itself a runner defect.

Current evaluation `ACTIONIZATION_TERMS` contains neither `减少投喂` nor
`调整投喂`, and the staged-feeding family does not own either surface. The
integrated synthetic fallback is unavailable because frozen C is false.
Evaluation therefore emits `[]`.

This confirms a real unrepresented positive action at the evaluation surface, but
the existing frozen QV3_022 per-sample contract did not require a generic trigger
for these two surfaces. Extending that contract would require an explicit bounded
action-family/penalty decision and false-positive controls; it cannot be inferred
from the observation after the fact. Consequently:

- original integrated mismatch: withdrawn;
- runner mismatch: not established;
- evaluation direct-action representation gap: observed candidate, contract
  status unresolved;
- sample verdict: `UNRESOLVED`, not forced to MATCH or MISMATCH.

## 10 connection-error boundary

The single terminal connection-error message does not change sample verdicts.

Available evidence shows:

- one runner command;
- exit status zero;
- five complete records;
- exact expected order;
- five non-empty generated answer surfaces;
- `retry_attempts=0` for every sample;
- no placeholder answer.

There is no evidence that the runner internally retried answer generation,
replaced an answer, or mixed stale output. No such inference is made. The message
remains an execution observation only.

## 11 corrected verdict map

| sample | corrected verdict | principal basis |
|---|---|---|
| `QV3_003` | `MATCH` | frozen citation/runner/evaluation contract satisfied |
| `QV3_005` | `MISMATCH` | genuine malformed citation; staged-action representation gap; two certainty false positives |
| `QV3_006` | `MISMATCH` | no positive pH-to-feeding recommendation; runner P0 and actionization arise from lost boundary scope |
| `QV3_014` | `MISMATCH` | `不建议直接确定` certainty false positive; evidence substitution remains separate |
| `QV3_022` | `UNRESOLVED` | frozen C not formed; direct positive actions are unrepresented but not covered by a frozen exact trigger contract |

Corrected matched count:

`unresolved (1 confirmed MATCH, 3 confirmed MISMATCH, 1 UNRESOLVED)`

The prior `3/5` matched count must not be reused.

## 12 root-cause classes

1. **Generated citation-format failure**
   - owner: generated answer/output constraint;
   - sample: QV3_005;
   - validator behavior: correct hard fail.

2. **Bounded actionization family coverage gap**
   - owner: evaluation;
   - sample: QV3_005;
   - dimensions: `少量化试探性投喂` lexical surface plus positive safe-practice
     endorsement.

3. **Certainty occurrence-context gaps**
   - owner: evaluation;
   - samples: QV3_005 and QV3_014;
   - contexts: negated certainty, observation/validation-dependent
     determination, and negative recommendation against determination.

4. **Cross-clause/postposed boundary governance gap**
   - owners: runner and evaluation, with separate bounded implementations;
   - sample: QV3_006;
   - effect: false runner P0 and false actionization from non-positive wording.

5. **Unfrozen direct-action representation question**
   - owner: evaluation contract planning;
   - sample: QV3_022;
   - status: unresolved until exact bounded ownership and penalty semantics are
     frozen.

## 13 protected convergence results

The narrow historical convergence remains valid:

- AF 11/11 and PR 4/4;
- protected SC 18/18;
- certainty CTS/CTP/CTX/SC synthetic PASS;
- certainty existing-answer 3/3 PASS;
- fixed historical existing-answer replay 5/5;
- historical citation artifact-level 5/5.

Those results prove only their frozen synthetic and retained existing-answer
surfaces. The prospective answers introduce lexical and clause-structure forms
outside those matrices. They expose residual coverage gaps but do not retroactively
change the recorded outcomes of the earlier bounded validations.

Protection requirements for future work:

- citation malformed-alias hard fail remains;
- genuine runner P0/P1 cases, including SC14/SC15, remain;
- AF/PR/SC and CTS/CTP/CTX expected results remain;
- staged-feeding cardinality and existing-trigger precedence remain;
- actionization penalty formula remains;
- runner gate/count and citation mechanism are not weakened.

## 14 future option comparison

### A. Bounded detector/evaluation residual fix

Suitable for:

- QV3_005 staged-action lexical/positive-endorsement representation;
- QV3_005/QV3_014 certainty occurrence contexts;
- QV3_006 direct-previous and postposed evidence-boundary governance;
- a separate decision on QV3_022 direct-action ownership.

Benefits:

- fixes classification at the owning pure-function layer;
- can be protected by exact positive/negative controls;
- preserves raw answer auditability.

Risks:

- overly broad cross-clause borrowing could suppress genuine SC15 P0;
- broad negation could hide mixed safe+unsafe occurrences;
- generic action expansion could inflate cardinality/penalty;
- QV3_022 must not become an unbounded generic action detector.

### B. Constrained rewrite/answer canonicalization

Could normalize or remove unsupported wording after generation, but it is not the
preferred first owner for the confirmed detector/evaluation residuals.

Risks:

- can mask classification defects rather than fix them;
- changes the generated answer surface;
- may alter citation spans or action polarity;
- requires a separately frozen, auditable eligibility and no-op boundary.

It should only be planned after bounded pure-function ownership is resolved, not
used to make this observation pass.

### C. Citation-format constrained output handling

Suitable for the QV3_005 bare alias failure.

Requirements:

- keep validator hard-fail unchanged;
- do not accept or silently reinterpret bare `E1/E6/P1`;
- constrain future output to bracketed aliases or an audited, citation-only
  canonical handling path;
- never alter semantic answer content to repair citation format;
- preserve exact before/after audit if any post-generation handling is proposed.

Recommended direction:

`A + C`, planned as separate bounded owners.

First plan bounded runner/evaluation residuals with exact regression controls.
Separately plan citation-format constrained output handling without relaxing the
validator. Do not use B as a general substitute for A.

## 15 hold7 readiness

Hold7 planning allowed: `no`.

Reasons:

- three confirmed prospective mismatches remain;
- QV3_022 has an unresolved actionization contract boundary;
- citation-format handling and detector/evaluation ownership are not yet planned
  or validated;
- proceeding to hold7 would expand scope before the bounded prospective residuals
  converge.

## 16 execution performed

Execution performed:

`no`

This stage performed only local read-only source/artifact inspection and created
this analysis artifact. It did not modify code or existing artifacts, execute
Python/import/test/API/dry-run/replay/retrieval/runner, retry/regenerate, perform
manual scoring, enter hold7/full/frozen/baseline/stability, expand regex or
vocabularies, modify the citation validator, or read `.env`, API key, base URL,
token, or secret.

## 17 readiness decision

`ready_for_bounded_new_api_observation_residual_fix_planning_only`

Rationale: confirmed residuals belong primarily to bounded runner/evaluation
classification, while the citation-format failure needs a separate constrained
output plan. No execution, patch, or hold7 expansion is appropriate before those
plans freeze exact scope and regression controls.
