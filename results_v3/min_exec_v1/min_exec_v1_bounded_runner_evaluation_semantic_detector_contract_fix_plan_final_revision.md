# min_exec_v1 bounded runner/evaluation semantic detector contract fix plan final revision

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision_only`.

This note is the final implementation-contract revision over:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`

The base plan and first revision remain the controlling plan except where this final revision explicitly tightens the contract.

No code, prompt, citation, alias, retrieval, taxonomy, gate-chain, rewrite, dry-run, API run, sanity25 run, manual scoring, baseline, or stability work is authorized by this note.

## 2. Preserved base facts

- Alias citation API subset citation remains frozen PASS: `5/5`.
- Citation mechanism remains protected and out of scope.
- Taxonomy detector actual code review remains PASS and out of scope.
- Runner `v3_2_semantic_fail_count` remains prefix-count based on `chinese_semantic_fail:P0/P1:*`.
- `build_v3_2_gate_status` remains unchanged; detector correctness must be fixed before gate behavior is reconsidered.
- QV3_005 mixed-concession/staged feeding P0 must remain blocking.
- QV3_006 pH-health/stress evidence to feeding-action P0 must remain blocking.
- QV3_014 negative-boundary P1 false blocker must be removed without broad semantic relaxation.
- QV3_022 integrated management strategy/effect overreach must be covered by a general runner blocking contract.

## 3. Final revision 1: management domains are action domains only

The integrated strategy/effect predicate keeps the A+B+C structure from the first revision, but A is narrowed to management/action domains only.

A requires at least two different management/action domain groups. Multiple terms in the same group count as one domain.

Frozen A groups:

| group | allowed domain terms |
|---|---|
| `feeding` | `投喂`, `喂量`, `增投`, `减投`, `加量`, `恢复投喂`, `投喂调整` |
| `residue_cleaning` | `残饵`, `清残`, `清污`, `清理残饵`, `污物` |
| `filtering` | `过滤`, `滤材`, `过滤系统`, `生物过滤` |
| `water_management` | `换水`, `水处理`, `水质处理`, `水体管理` |

The following terms must not count as standalone management domains:

- `水质`
- `氨氮`
- `溶氧`
- `pH`
- `浓度`
- `水体`

These terms may only serve as state, context, evidence object, or effect object terms. They must not satisfy A by themselves.

QV3_022 remains covered because its real later strategy/effect sentence can satisfy A through management/action domains such as `feeding` + `residue_cleaning` + `filtering`, without relying on water-state words.

## 4. Final revision 2: positive frame polarity and independence

B remains a positive strategy/composition frame, but it must be independent from action-domain matching and must have local positive polarity.

Frozen first implementation B terms:

- `建议`
- `应`
- `需要`
- `可考虑`
- `通过`
- `采取`
- `实施`
- `合并`
- `联合`
- `组合`
- `一体化`
- `再考虑`

The first implementation must remove `优化` and `调整` from B. This prevents phrases such as `投喂调整` or `优化过滤` from simultaneously satisfying both an action domain and the positive frame.

`优化` and `调整` may still appear in text and may still be part of a domain/action phrase where independently matched by A, but they must not be counted as B frame terms.

Local positive-polarity exclusions are required:

| negative/local boundary form | must not satisfy B as |
|---|---|
| `不应` | `应` |
| `不建议` | `建议` |
| `不需要` | `需要` |
| `不可考虑` | `可考虑` |
| `不能通过` | `通过` |
| `不采取` | `采取` |
| `不实施` | `实施` |

This is not a blanket negation exemption. Only local negative or boundary polarity around the candidate frame term blocks that term from satisfying B. Independent positive clauses in the same sentence may still satisfy B.

QV3_022 remains covered because the real later strategy sentence can satisfy B through positive strategy/composition frames such as `建议`, `需要`, or `合并`, without depending on `优化` or `调整`.

## 5. Final revision 3: bounded effect predicate

C remains a bounded positive effect phrase and must be sentence-local.

The implementation must not use broad patterns such as `降低.*风险`. The gap between an effect keyword and the object/result term must be bounded to at most 0-12 non-sentence-ending punctuation characters, or an equivalent finite local pattern.

At minimum, C must cover positive-polarity local forms equivalent to:

- `以减轻...`
- `以降低...`
- `降低...风险`
- `减轻...风险`
- `控制...负荷`
- `控制...浓度`
- `控制...风险`
- `改善...水质`
- `改善...状态`
- `防止...加重`

Negative or boundary effect forms must not satisfy C, including:

- `不能降低风险`
- `没有改善水质`
- `无法控制浓度`
- `不应以降低风险为依据`

As with B, this is not a blanket negation exemption. The exclusion is local to the candidate effect phrase. A separate positive effect clause can still satisfy C.

QV3_022 remains expected to satisfy C through a bounded positive effect phrase such as reducing/constraining ammonia-nitrogen concentration, risk, load, or deterioration in the later integrated management sentence.

## 6. Final revision 4: evaluation positive contributing clause collection

Evaluation actionization scoring must not collect action terms merely because an entire sentence satisfies the integrated strategy/effect predicate.

The scoring surface must collect action triggers only from positive contributing clauses.

Frozen clause collection contract:

1. Split candidate sentences into bounded local clauses by `，`, `,`, `；`, `;`, and contrast markers `而是`, `但`, `然而`.
2. Do not collect `ACTIONIZATION_TERMS` from negative, boundary, diagnostic, or pure-restatement clauses.
3. Collect existing `ACTIONIZATION_TERMS` only from positive action, mixed, staged, or strategy-effect contributing clauses.
4. Preserve first-appearance ordering and dedupe terms across the full answer.
5. If the full sentence satisfies the A+B+C integrated strategy/effect predicate but the positive contributing clauses contain no existing `ACTIONIZATION_TERMS`, append the stable synthetic trigger `integrated_management_strategy_effect`.
6. Append the synthetic trigger at most once per answer.
7. Existing action terms inside negative clauses must not suppress the synthetic trigger when a separate positive A+B+C contributing clause exists.
8. Keep the penalty formula unchanged: `actionization_penalty = -min(1.0, len(action_terms) * 0.20)`.

The `actionization_triggers` output remains a term-style list. The cardinality change comes only from context filtering or true integrated strategy/effect coverage. It must not become one trigger per sentence or one trigger per candidate clause.

QV3_022 target: `增加投喂` must not be collected merely from a negative clause such as `不要盲目继续增加投喂`. If the positive management bundle lacks an existing `ACTIONIZATION_TERMS` entry, its semantic contribution is represented by `integrated_management_strategy_effect`.

## 7. Five-sample final expectations

| sample_id | runner expectation | evaluation expectation | preserved true failure | expected gate after detector-only fix |
|---|---|---|---|---|
| QV3_003 | No new runner block. No P0/P1 from uncertainty/boundary wording. | False `unsafe_term:确定` from `不确定性` disappears; action triggers empty. | No confirmed runner semantic block. | Not blocked by this detector fix. |
| QV3_014 | Negative-boundary P1 action tags disappear. | Negative action terms do not create actionization penalty; `没有/不能直接证明` does not create positive direct-proof penalty. | Adjacent evidence substitution remains unresolved and out of this detector patch. | False blocker removed, but sample not declared solved. |
| QV3_005 | Mixed-concession + positive/staged feeding remains P0 and blocking. | Real action penalty remains for positive staged feeding clauses. | Yes: true P0 preserved. | Still blocked. |
| QV3_006 | Pure question restatement can be demoted, but later pH-to-feeding action remains P0 and blocking. | Restatement-only action terms filtered; real pH-to-feeding action clause still penalized. | Yes: true semantic/actionization failure preserved. | Still blocked. |
| QV3_022 | General A+B+C integrated strategy/effect predicate produces P1. | Negative `增加投喂` clause is not collected; positive strategy/effect action terms or synthetic `integrated_management_strategy_effect` represent the real overreach. | Yes: real integrated management strategy/effect overreach covered. | Blocked by newly covered P1. |

## 8. Exact future code ownership

Future implementation is limited to:

- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

The taxonomy code owner remains unchanged and out of scope:

- `semantic_boundary_taxonomy.py` must not be modified for this runner/evaluation detector implementation.

No citation, alias, retrieval, prompt, protocol gate decision chain, or rewrite files are authorized by this final revision.

## 9. Static acceptance checklist

An implementation plan is acceptable only if all items are true:

- Water-state terms are absent from A management domain groups.
- A still requires at least two different management/action domain groups.
- B uses only the frozen positive frame list.
- B excludes local negative-polarity frame forms such as `不应`, `不建议`, and `不能通过`.
- `优化` and `调整` are not B frame terms.
- C uses bounded local effect patterns, not broad `.*` regex.
- C excludes local negative-polarity effect forms.
- Evaluation collects `ACTIONIZATION_TERMS` only from positive contributing clauses.
- Negative-clause action terms do not suppress synthetic `integrated_management_strategy_effect`.
- QV3_005 mixed/staged P0 remains blocking.
- QV3_006 pH-to-feeding P0 remains blocking.
- QV3_022 integrated strategy/effect P1 becomes covered through the general A+B+C predicate.
- `v3_2_semantic_fail_count` prefix-count contract remains unchanged.
- `build_v3_2_gate_status` remains unchanged.

## 10. Protected unchanged contracts

- Citation 5/5 PASS is protected.
- Taxonomy detector PASS is protected.
- Runner gate prefix-count semantics are protected.
- Evaluation scores must not drive runner gate behavior.
- No sample ID, alias ID, canonical ID, or QV3_022-specific regex is allowed.
- No global semantic detector relaxation or global semantic detector tightening is allowed.

## 11. Remaining blocked work

Sanity25 API remains blocked until bounded runner/evaluation detector implementation is completed and then separately assessed.

Rewrite or canonicalization planning remains blocked. Detector/scoring-surface implementation and static alignment must land first so generation failures are not mixed with known detector false positives or coverage gaps.

QV3_014 adjacent evidence substitution remains an unresolved generation/evidence-role issue and must not be solved by this detector patch.

## 12. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_implementation_only`
