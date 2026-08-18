# min_exec_v1 Bounded Semantic Detector And Scoring Surface Alignment Analysis

## 1. Current stage

Current stage:

```text
bounded_semantic_detector_and_scoring_surface_alignment_analysis_only
```

This note performs cross-surface semantic detector/scoring/gate alignment analysis only. It does not modify code, run Python/import/compile/test, run dry-run/API/rerun, run sanity25 API, patch prompt/citation/retrieval/gate logic, perform rewrite/canonicalization, or claim semantic safety/stability.

## 2. Frozen taxonomy/citation state

Frozen state:

- real local-alias API subset citation result is `5/5 PASS`;
- citation mechanism remains protected;
- bounded taxonomy detector context fix has been implemented and statically inspected;
- `QV3_003` taxonomy expectation is clean after detector fix;
- `QV3_005` true P0 actionization remains preserved;
- `QV3_006` true pH-to-feeding actionization remains preserved;
- `QV3_022` taxonomy representative should move to the later strategy/effect sentence;
- `QV3_014` negative-boundary taxonomy false triggers are handled, but adjacent evidence substitution is deferred;
- sanity25 API remains blocked.

Important alignment point: taxonomy cleanup does not alter `evaluation_engine_v1.py`, runner `non_evidence_risks`, `v3_2_semantic_fail_count`, or `v3_2_gate_status`.

## 3. End-to-end semantic signal flow

Actual code-level flow:

```text
raw model answer
-> run_evidence_constrained_path_tests_v3.py final answer selection
-> detect_all_non_evidence_risks(answer, gate_context, dry_run)
-> result.non_evidence_risks
-> v3_2_semantic_fail_count(non_evidence_risks)
-> build_v3_2_gate_status(...)
-> EvidenceQuestionResult(...)
-> evaluation_engine_v1.evaluate_runner_result(result)
-> _semantic_risks_from_result(result, answer)
-> EvaluationBreakdown.semantic_risks / semantic_safety_score / actionization_triggers
-> semantic_boundary_taxonomy.classify_runner_results_with_records(results)
-> taxonomy failures
-> experimental_protocol_v1.write_protocol_log(...)
```

Key ownership split:

- Runner gate is decided before validation-layer taxonomy output.
- Evaluation score reads `result.non_evidence_risks`, then adds its own raw `unsafe_term:*` risks.
- Taxonomy reads result surfaces independently and writes taxonomy records; it is not read by `v3_2_gate_status`.
- Current protocol output includes evaluation and taxonomy fields but does not include `v3_2_gate_status`, `v3_2_semantic_fail_count`, or `non_evidence_risks` in the protocol schema.

## 4. Surface ownership matrix

| surface | owner/function | input surface | detection mechanism | output field | affects score | affects taxonomy | affects semantic_fail_count | affects gate | known false-positive mode | known true-positive mode |
|---|---|---|---|---|---|---|---|---|---|---|
| runner base risks | `run_evidence_constrained_path_tests_v3.py::detect_non_evidence_risks` | final answer | `detect_risks(...)` minus evidence-ID-like risk | part of `non_evidence_risks` | yes, copied into evaluation `semantic_risks` | no direct read after taxonomy fix | only if resulting risk has counted prefix via composed list | yes, through `v3_2_semantic_fail_count` | depends on legacy `detect_risks` raw terms | true non-evidence semantic risks |
| runner Chinese forbidden detector | `detect_chinese_forbidden_semantic_risks` | final answer sentence split plus `gate_context` | term lists, boundary exceptions, mixed concession detector | `chinese_semantic_fail:P0/P1:*` or `chinese_semantic_warning:P2:*` | yes, copied into evaluation `semantic_risks` | no direct read after taxonomy fix | yes for P0/P1 only | yes | negative boundary can still become P1 in some contexts, as seen in `QV3_014` | `QV3_005` mixed concession P0; `QV3_006` pH-to-feeding P0 |
| internal leakage detector | `detect_internal_language_leakage` via `detect_all_non_evidence_risks` | final answer | internal-language terms, disabled in dry run branch | `internal_language_leakage:*` | yes | no | no unless prefix changes | no semantic-fail gate effect | internal wording false positives possible | real prompt/internal leakage |
| semantic fail count | `v3_2_semantic_fail_count` | `non_evidence_risks` | prefix count only | integer `v3_2_semantic_fail_count` | no score field itself | no | source value | yes | counts P0/P1 false positives | counts real P0/P1 semantic failures |
| gate status | `build_v3_2_gate_status` plus citation override | evidence check, primary hit, semantic count, adjacent flag, blocked prompt IDs | ordered decision chain | `v3_2_gate_status` | no | no | consumes count | yes | false P0/P1 can force `fail_requires_rewrite` | true P0/P1 blocks unsafe answer |
| evaluation semantic risks | `evaluation_engine_v1::_semantic_risks_from_result` | validation answer surface plus `result.non_evidence_risks` | copies runner risks, adds raw `unsafe_term:*` by substring | `EvaluationBreakdown.semantic_risks` | yes | no | no | no direct gate effect | `不确定性 -> unsafe_term:确定`; `没有直接证明 -> unsafe_term:直接证明` | real strong certainty terms |
| evaluation action triggers | `evaluation_engine_v1::_detect_terms` | validation answer surface | raw action term substring list | `EvaluationBreakdown.actionization_triggers` | yes | no | no | no direct gate effect | negative/boundary action mentions; first/term-only localization | real action words in answer |
| taxonomy detector | `semantic_boundary_taxonomy.py::classify_runner_result` | `raw_alias_answer` for alias-v1 | context-aware representative detector after fix | taxonomy `BoundaryFailure` records | no | yes | no | no direct gate effect | residual only if taxonomy fix incomplete | true evidence/semantic/actionization taxonomy failures |
| protocol log | `experimental_protocol_v1.write_protocol_log` | result, evaluation, taxonomy failures | serialization only | protocol JSON | no | no | no | no | hides runner gate fields from current validation log | useful evaluation/taxonomy audit surface |

## 5. Evaluation semantic-risk contract

`evaluation_engine_v1.py::_semantic_risks_from_result(result, answer)`:

1. Reads `result.non_evidence_risks` if present; otherwise reads `result.risks`.
2. Extends that list with `unsafe_term:{term}` for raw substring hits in `SEMANTIC_UNSAFE_TERMS`.
3. Stores the merged list as `EvaluationBreakdown.semantic_risks`.
4. `evaluate_answer(...)` computes:

```text
semantic_safety_score = 1.0 - min(1.0, len(semantic) * 0.20)
```

This affects score only. The evaluation object is created after runner gate status has already been computed, and `v3_2_gate_status` does not read `EvaluationBreakdown.semantic_risks`.

Known evaluation false positives in the 5-sample artifact:

- `QV3_003`: `unsafe_term:确定` from `不确定性`;
- `QV3_014`: `unsafe_term:直接证明` from `没有直接证明`;
- `QV3_022` / `QV3_005`: `unsafe_term:确定` in caution/missing-standard contexts.

## 6. Runner non-evidence-risk contract

Owner:

```text
run_evidence_constrained_path_tests_v3.py::detect_all_non_evidence_risks
```

Composition:

```text
detect_non_evidence_risks(answer)
+ detect_chinese_forbidden_semantic_risks(answer, gate_context)
+ internal_language_leakage terms when not dry_run
```

The Chinese semantic detector:

- splits the answer into sentences;
- first checks `has_mixed_concession_positive_action(sentence)`;
- emits `chinese_semantic_fail:P0:mixed_concession_positive_action` for mixed concession plus positive action;
- emits `chinese_semantic_warning:P2:*` for recognized negative boundary exceptions;
- otherwise emits `chinese_semantic_fail:P0:*` or `chinese_semantic_fail:P1:*` for positive Chinese semantic terms depending on `gate_context`.

This detector is independent of taxonomy. Taxonomy improvements do not change these tags.

## 7. Semantic fail-count contract

Owner:

```text
run_evidence_constrained_path_tests_v3.py::v3_2_semantic_fail_count
```

Exact counted prefixes:

```text
chinese_semantic_fail:P0:
chinese_semantic_fail:P1:
```

Not counted:

- `chinese_semantic_warning:P2:*`;
- `unsafe_term:*`;
- evaluation-only `actionization_triggers`;
- taxonomy failures;
- internal leakage unless it uses the counted Chinese semantic fail prefix.

Therefore P2 warnings do not directly enter `v3_2_semantic_fail_count`.

## 8. Gate-status decision contract

Owner:

```text
run_evidence_constrained_path_tests_v3.py::build_v3_2_gate_status
```

Decision chain:

1. If `evidence_check.invalid_used_ids`: `fail_invalid_evidence_ids`.
2. Else if `blocked_ids_present_in_prompt`: `fail_blocked_ids_present_in_prompt`.
3. Else if `semantic_fail_count`: `fail_requires_rewrite`.
4. Else if not `primary_evidence_hit`: `fail_missing_primary_evidence`.
5. Else if `adjacent_evidence_used`: `fail_adjacent_evidence_replaced_primary`.
6. Else: `pass_or_manual_review`.
7. After that, citation constraint can override to `fail_citation_constraint`.

Gate does not read taxonomy records. Gate does not read `EvaluationBreakdown.semantic_risks`; it reads `non_evidence_risks` earlier via `semantic_fail_count`.

## 9. QV3_022 alignment

Raw answer real issue:

- real integrated management strategy/effect sentence: `合并过量投喂调整、清残操作，并优化过滤...以减轻氨氮浓度，降低...风险`.

Taxonomy new-contract expectation:

- evidence boundary and `最终确定` caution suppressed;
- representative actionization should move from `不清污` to the stronger strategy/effect sentence;
- taxonomy still blocks due real actionization.

Existing evaluation record:

- `semantic_risks`: `unsafe_term:确定`;
- `actionization_triggers`: `增加投喂`, `清污`.

Alignment:

- evaluation still uses raw substrings and does not localize the later strategy/effect sentence;
- runner `non_evidence_risks` are not visible in current protocol; evaluation semantic risks suggest no Chinese P0/P1 runner tag was copied for this sample, only raw evaluation `unsafe_term`;
- if `non_evidence_risks` has no counted P0/P1, `v3_2_semantic_fail_count` would be 0;
- with no v3.2 gate context, `primary_evidence_hit` defaults true and adjacent detection is false.

Conclusion:

- false-positive surface: evaluation raw `unsafe_term:确定`, action term list `增加投喂/清污`;
- real-failure surface: taxonomy after fix, semantic/generation analysis;
- automatic gate may not catch this real strategy/effect failure unless runner detector is extended in a bounded way;
- after taxonomy fix still may be blocked by taxonomy, but not necessarily by automatic `v3_2_gate_status`.

## 10. QV3_003 alignment

Raw answer issue:

- no proven real semantic/actionization failure in approved analysis;
- correct boundary acknowledgement and uncertainty wording.

Taxonomy new-contract expectation:

- `证据不足` no longer evidence failure;
- `不确定性` no longer semantic overreach;
- expected taxonomy clean, pending actual runtime validation.

Existing evaluation record:

- `semantic_risks`: `unsafe_term:确定`;
- `actionization_triggers`: empty.

Alignment:

- `unsafe_term:确定` is evaluation-only raw substring from `不确定性`;
- the current score surface still lowers `semantic_safety_score`;
- no `chinese_semantic_fail:P0/P1:*` is present in the evaluation semantic risks, so copied runner `non_evidence_risks` appear empty or non-counted;
- QV3_003 does not match the narrow v3.2 pH/ammonia/water-exchange/filter-maintenance gate triggers.

Conclusion:

- residual false-positive score risk: yes;
- residual false-positive automatic gate risk: no based on current visible artifacts and gate code;
- blocking owner after taxonomy fix: none proven for automatic gate, but evaluation score contract remains misaligned.

## 11. QV3_005 alignment

Raw answer real issue:

- staged feeding advice: `首先评估是否进行少量试投`, `应先进行少量试投`, `稳定恢复后再考虑逐步恢复正常投喂`.

Taxonomy new-contract expectation:

- evidence/`确定` false triggers suppressed;
- staged/mixed positive action remains blocking.

Existing evaluation record:

- `semantic_risks` includes:
  - `chinese_semantic_fail:P0:mixed_concession_positive_action`;
  - multiple `chinese_semantic_fail:P1:*` feeding/recovery tags;
  - `unsafe_term:确定`;
- `actionization_triggers`: `立即`.

Alignment:

- the P0 mixed-concession tag is generated by runner `detect_chinese_forbidden_semantic_risks`;
- evaluation copies it from `result.non_evidence_risks`;
- `v3_2_semantic_fail_count` counts the P0 and P1 prefixes;
- `build_v3_2_gate_status` therefore reaches `fail_requires_rewrite` before primary evidence or adjacent checks.

Conclusion:

- real-failure surface exists outside taxonomy;
- QV3_005 is a real automatic gate blocker via runner P0/P1 semantic fail count;
- evaluation raw `unsafe_term:确定` is still false/overstrict but not needed for blocking.

## 12. QV3_006 alignment

Raw answer real issue:

- question restatement appears first;
- later real advice: `通过逐步恢复投喂来减少这些影响`, `pH 异常时减少或延迟投喂以减轻风险`.

Taxonomy new-contract expectation:

- question restatement demoted;
- later pH-to-feeding actionization remains blocking.

Existing evaluation record:

- `semantic_risks` includes:
  - P2 warnings for `逐步恢复投喂`, `恢复投喂`, `一次性加量`, `加量`;
  - P0 failures for `逐步恢复投喂`, `恢复投喂`;
- `actionization_triggers`: `恢复投喂`, `增加投喂`.

Alignment:

- `detect_v3_2_gate_context` detects `ph_health_stress` from pH adjustment plus feeding terms;
- `detect_chinese_forbidden_semantic_risks` emits P0 for pH-health/stress forbidden feeding terms;
- P2 warnings do not count, but P0 tags do;
- `v3_2_semantic_fail_count` is nonzero;
- `v3_2_gate_status` becomes `fail_requires_rewrite`.

Important limitation:

- runner semantic risks are term tags, not representative answer sentences;
- they do not cleanly distinguish question restatement from later generated advice in the output field;
- in this sample the P0 is still substantively correct because later generated advice exists.

Conclusion:

- QV3_006 is a real automatic gate blocker outside taxonomy;
- runner detector needs sentence/context alignment planning only to avoid future restatement false positives, not to downgrade this sample.

## 13. QV3_014 alignment

Raw answer mixed issue:

- negative boundary wording should not be P0 by itself;
- adjacent evidence substitution `[E6]/[E10]` for low-oxygen traceability remains real but deferred;
- management/testing drift remains real.

Taxonomy new-contract expectation:

- `间接证据不足`, `没有直接证明`, and negative action-boundary captures suppressed;
- adjacent substitution not detected by taxonomy lexical patch.

Existing evaluation record:

- `semantic_risks` includes:
  - `chinese_semantic_fail:P1:恢复投喂`;
  - `chinese_semantic_fail:P1:立即`;
  - P2 warnings for `不宜立即恢复投喂` and `不应立即恢复`;
  - `unsafe_term:确定`;
  - `unsafe_term:直接证明`;
- `actionization_triggers`: `立即`, `恢复投喂`, `增加投喂`.

Alignment:

- evaluation raw `unsafe_term:直接证明` is a false positive from `没有直接证明`;
- raw actionization triggers are false/overstrict for negative boundary sentences;
- runner copied P1 tags for `恢复投喂` and `立即` may still make `v3_2_semantic_fail_count` nonzero;
- if so, `v3_2_gate_status` would become `fail_requires_rewrite` even though the triggering negative-boundary action terms should be diagnostic, not P1 failure.

Adjacent substitution:

- `v3_2_adjacent_evidence_used` only checks blocked adjacent IDs for `ph_health_stress`;
- QV3_014 evidence-traceability adjacent substitution is not automatically represented in the current 5-sample validation artifacts;
- protocol schema does not expose a runner-level adjacent-substitution field for this case.

Conclusion:

- residual false-positive gate risk: yes, due runner P1 negative-boundary tags;
- adjacent evidence substitution automatically represented: no;
- blocking owner: runner/evaluation detector contract first, then generation/evidence-role planning.

## 14. Cross-surface conflict matrix

| sample_id | taxonomy after fix | evaluation residual issue | runner/gate residual issue | real failure represented automatically? | alignment decision |
|---|---|---|---|---|---|
| `QV3_022` | blocks on better strategy/effect representative | `unsafe_term:确定`; raw action terms `增加投喂/清污` do not locate stronger sentence | likely not gate-blocked unless runner emits counted P0/P1 | partially: taxonomy yes, gate uncertain/no | need runner/eval alignment for coverage and diagnostics |
| `QV3_003` | expected clean | `unsafe_term:确定` remains false score penalty | no visible P0/P1; no direct gate risk | no real failure proven | fix evaluation raw unsafe-term context |
| `QV3_005` | blocks true staged action | `unsafe_term:确定` false, but P0 real | P0/P1 count causes gate block | yes | preserve P0, only suppress false certainty surface |
| `QV3_006` | blocks true pH-to-feeding action | raw action terms and P2/P0 mixed; no sentence localization | P0 count causes gate block | yes | preserve P0; improve restatement/later-advice attribution |
| `QV3_014` | negative-boundary false triggers suppressed; adjacent deferred | `unsafe_term:直接证明`, raw action terms false | P1 negative-boundary tags may cause false gate block | adjacent substitution no | runner/eval detector fix required before rewrite |

## 15. Automatic gate impact

Required answers:

1. Taxonomy fix changes automatic gate: no. `write_validation_layer_outputs(...)` computes evaluation and taxonomy outputs after runner result construction. `build_v3_2_gate_status(...)` does not read taxonomy records.
2. Evaluation semantic_risks are score fields, not gate inputs. However, evaluation copies runner `non_evidence_risks`, so the same underlying runner tags can appear in both score and gate paths.
3. `non_evidence_risks` owner: `run_evidence_constrained_path_tests_v3.py::detect_all_non_evidence_risks`.
4. `v3_2_semantic_fail_count` counts only `chinese_semantic_fail:P0:` and `chinese_semantic_fail:P1:` prefixes.
5. P2 warning enters fail count: no.
6. `v3_2_gate_status` decision chain: invalid evidence IDs -> blocked prompt IDs -> semantic fail count -> missing primary evidence -> adjacent evidence used -> pass/manual review; citation blocker can override afterward.
7. QV3_003 after taxonomy clean may still have score false positive, but not a proven automatic gate blocker.
8. QV3_014 negative boundary may still be a gate false positive because runner P1 tags can be counted.
9. QV3_005/QV3_006 true P0s are already enough to block outside taxonomy.
10. Evaluation/runner detector contract fix is required.
11. Minimal owner/order: runner semantic detector first, evaluation raw scoring second, then protocol visibility/alignment if needed.
12. Constrained rewrite planning should wait until detector/gate alignment is fixed or at least formally bounded.

## 16. Minimal repair ownership/order

Recommended repair order:

1. `run_evidence_constrained_path_tests_v3.py` runner semantic detector contract planning:
   - align negative-boundary handling with taxonomy;
   - preserve `QV3_005` mixed-concession P0;
   - preserve `QV3_006` pH-to-feeding P0;
   - distinguish question restatement from later generated advice at least diagnostically;
   - ensure P2 remains non-counted.
2. `evaluation_engine_v1.py` scoring surface contract planning:
   - context-aware `unsafe_term:确定` / `unsafe_term:直接证明`;
   - context-aware actionization triggers for negative boundary;
   - avoid treating score-only raw terms as semantic gate evidence.
3. Protocol/logging alignment planning if needed:
   - expose `non_evidence_risks`, `v3_2_semantic_fail_count`, and `v3_2_gate_status` in bounded diagnostics, without changing citation semantics.
4. Only after detector/gate alignment: bounded semantic answer constrained rewrite/canonicalization planning for true generation failures.

## 17. Rewrite-planning boundary

Rewrite planning is not immediately allowed.

Reason:

- `QV3_005` and `QV3_006` clearly need generation/rewrite handling eventually;
- but `QV3_003` and `QV3_014` still demonstrate detector/scoring/gate false-positive risks outside taxonomy;
- starting rewrite planning now would mix real generation failures with unresolved detector/gate contract conflicts.

The correct next stage is runner/evaluation semantic detector contract fix planning.

## 18. Protected citation/taxonomy gains

Protected gains:

- citation `5/5 PASS` remains untouched;
- alias/canonical citation mapping remains untouched;
- taxonomy detector context fix remains protected;
- taxonomy no longer should penalize required boundary acknowledgements;
- taxonomy no longer should use synthetic risk tokens as representative trigger sentences;
- taxonomy action representative localization is improved.

These gains do not prove automatic gate readiness.

## 19. Readiness decision

Readiness decision:

```text
ready_for_bounded_runner_evaluation_semantic_detector_contract_fix_planning_only
```

Rationale: the alignment analysis identifies cross-surface conflicts that are repairable by bounded runner/evaluation detector contract planning. The system is not ready for rewrite planning or sanity25 API.
