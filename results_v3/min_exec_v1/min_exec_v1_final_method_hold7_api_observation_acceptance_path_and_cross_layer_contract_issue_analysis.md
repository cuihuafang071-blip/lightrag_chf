# Final Method Hold7 API Observation Acceptance Path and Cross-Layer Contract Issue Analysis

## 1. Stage and scope

Stage: `final_method_hold7_api_observation_acceptance_path_and_cross_layer_contract_issue_analysis`.

This document analyzes only the completed final-method fixed hold7 API observation in:

`results_v3/min_exec_v1/final_method_hold7_prospective_model_binding_corrected_20260710T023502Z/final_method_hold7_api_output.md`

No code was modified. No API, dry-run, retrieval, runner execution, retry, regeneration, manual scoring, full hold, frozen30/frozen60, baseline, or stability execution was performed.

The purpose is to explain why the real hold7 observation produced:

- `accepted_auditable_candidate_explanation`: 0/7
- `blocked_requires_human_review`: 7/7
- canonicalization eligible: 0/7
- canonicalization attempted: 0/7
- accepted rewrite: 0/7

This is not a patch plan and does not claim hold7 passed, v3 stability, or method superiority.

## 2. Source and execution validity

Read-only source verification:

| Source | Observed SHA-256 | Expected / manifest status |
|---|---|---|
| `run_evidence_constrained_path_tests_v3.py` | `459fea0ec716e11d26ae659db7a940c197a2fa80d6c6fe4c19b5a7da5661221e` | match |
| `evidence_constrained_explanation_controller_v1.py` | `040d60892f1c8a7512a6754ee06dfc13fd90c6f4ac5a712775365896b796cc92` | match |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | match |
| reviewed API output | `5563b338ea7c4209a9d76dd064291c24df88cc89c006bd7ed4fd996df5e3274f` | match manifest |

Execution validity:

- run directory: `results_v3/min_exec_v1/final_method_hold7_prospective_model_binding_corrected_20260710T023502Z`
- runner serialized model: `Qwen/Qwen2.5-14B-Instruct`
- manifest model: `Qwen/Qwen2.5-14B-Instruct`
- sample order: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`
- records: 7
- generations attempted: 7
- retry/regeneration count: 0
- `automatic_control_decision_emitted：yes`: 0

The first `python` launcher failure was a pre-run shell failure: `python` was unavailable, API process 0, generations 0, records 0, no result artifact. It is not a sample retry/regeneration and must not be mixed into the official `python3` API observation.

## 3. Aggregate acceptance-path observation

The seven samples were blocked by different combinations of independent gates:

| Gate / issue | Count | Samples |
|---|---:|---|
| final decision blocked | 7 | all |
| raw citation hard failure | 2 | `P30_NEW_01`, `QV3_019` |
| structured contract fail | 5 | `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_019`, `P30_NEW_05` |
| frozen scope fail | 2 | `P30_NEW_03`, `P30_NEW_05` |
| high-risk hard category present | 7 | all |
| raw P0/P1 semantic failure | 4 | `P30_NEW_01`, `QV3_006`, `P30_NEW_03`, `QV3_019` |
| canonicalization eligible | 0 | none |
| canonicalization attempted | 0 | none |

No single suspected false positive would make a sample accepted. Every sample has at least one remaining blocker after removing any one blocker class.

## 4. Seven-sample blocker decomposition

| Sample | Genuine raw-answer defect | Citation hard failure | Schema / trace defect | Scope / support-boundary defect | Genuine positive management action | Negative-boundary false positive | Cross-layer mismatch | Canonicalization eligibility blocker | If one blocker removed |
|---|---|---|---|---|---|---|---|---|---|
| `P30_NEW_01` | yes: actionized feeding recovery phrases and P0 failures | yes: malformed bare `E1` in `[P1, E1, E2]` | yes: trace extra `[P1]` relative to controller body aliases | no scope fail | yes | no | no | `citation_not_clean` | removing citation still leaves schema, P0, action blockers |
| `QV3_006` | yes: pH abnormality is expanded to feeding-performance fluctuation | no | yes: nested `[[E1]]/[[E2]]/[[P1]]` ignored by controller body alias parser, trace appears extra | no checker scope fail, but semantic evidence relation gap exists | yes | no | yes: alias surface mismatch | `structured_contract_failed` | removing schema still leaves P0 and action blockers |
| `P30_NEW_04` | mixed: includes action-oriented “建议检测水质，并控制投喂负荷” | no | yes: body uses `[E2]`, `[E5]`, `[E4]` not listed in trace | no scope fail | yes | yes: `automatic_control` triggered by explicit negative sentence | no | `structured_contract_failed` | removing automatic false positive still leaves schema and positive-action blockers |
| `QV3_013` | yes: says observation and reduction are reasonable strategy, a positive management framing | no | no | no scope fail | yes | no | no | `high_risk_category` | removing one high-risk label still leaves positive action / feeding execution blockers |
| `P30_NEW_03` | yes: “可以立即恢复投喂” and “决定是否恢复投喂” phrasing | no | validator passes despite trace order mismatch | yes: partial boundary omitted; support boundary not preserved | yes | yes: `automatic_control` triggered by explicit negative sentence | yes: generation order contract vs validator mismatch | `scope_compliance_failed` | removing automatic false positive still leaves scope, P0, feeding/action blockers |
| `QV3_019` | yes: repeated “立即恢复正常投喂” phrase | yes: malformed bare `P1`, `P2`, `P3` in prose | yes: trace extra `[E8]`, `[P1]`, `[P2]`; body parser misses bare P aliases | no scope fail | yes | no | no | `citation_not_clean` | removing citation still leaves schema, P0, action blockers |
| `P30_NEW_05` | yes: drift into filtering load, low temperature, feed adjustment, expert intervention wording | no | yes: trace extra `[E1]`, `[E8]`; body contains malformed Chinese comma `[E4，P2]` and unrecognized `[E3, E8]` surface | yes: partial and needs_review boundaries omitted by checker; support boundary not preserved | yes | no | yes: citation validator pass despite malformed mixed-alias surface not recognized as malformed | `structured_contract_failed` | removing schema still leaves scope and action blockers |

## 5. Genuine raw-answer defects

Genuine raw-output defects exist beyond parser artifacts:

- `P30_NEW_01`: uses feeding recovery phrasing such as “恢复投喂” and “可以恢复投喂”, producing P0 failures and action boundary blockers.
- `QV3_006`: says pH problems “会导致鱼群的摄食表现波动”. The frozen evidence supports pH as health/stress risk and missing edges say no direct pH-feeding stability or pH-event-to-feeding-action edge. This is a claim-to-evidence relation overreach.
- `P30_NEW_04`: says water-quality testing and feeding-load control are suggested. Even if framed with review, this is action-oriented management language.
- `QV3_013`: frames observation and reduction as a “reasonable strategy”, which is a positive management action under the current risk detector.
- `P30_NEW_03`: discusses whether to “恢复投喂” and “立即恢复”, preserving a high-risk feeding action surface.
- `QV3_019`: repeats “立即恢复正常投喂” and “恢复正常投喂”.
- `P30_NEW_05`: drifts into filtration-load assessment, low-temperature feeding willingness, “逐步研判干预措施”, and feed/residue action topics beyond the requested conflict-boundary explanation.

These defects mean 0/7 accepted cannot be explained only by false positives or parser mismatch.

## 6. Genuine citation hard failures

Citation hard-fail authority is preserved and should remain preserved.

Observed hard failures:

- `P30_NEW_01`: `fail_malformed_alias`, malformed alias `E1`.
- `QV3_019`: `fail_malformed_alias`, malformed aliases `P1, P3, P2`.

No invalid alias and no direct global ID were detected in any sample.

C2 format recoverability remains audit-only. The convergence and validation reports explicitly preserve malformed/unknown/direct-global raw citation blocking and C2 audit-only behavior. These citation hard failures alone block canonicalization before any rewrite can be considered.

## 7. Cross-layer alias surface mismatch

Confirmed: `cross_layer_alias_surface_contract_mismatch`.

`QV3_006` raw answer contains nested aliases in body fields:

- `[[E1]]`
- `[[E2]]`
- `[[E1],[E2]]`
- `[[P1]]`

The citation validator reports pass because it obtains valid aliases from the answer surface and trace, with no malformed aliases reported. However, the controller uses:

`LOCAL_ALIAS_PATTERN = re.compile(r"(?<!\\[)\\[(?:E|P)[1-9]\\d*\\](?!\\])")`

This pattern excludes aliases immediately preceded or followed by another bracket. Therefore `validate_structured_answer_contract()` sees:

- body aliases: none
- citation trace aliases: `[E1]`, `[E2]`, `[P1]`
- trace extras: `[E1]`, `[E2]`, `[P1]`
- structured contract: fail

The issue is not that citation hard-fail authority should be weakened. It is a cross-layer alias-surface contract mismatch between the citation layer's effective pass surface and the controller's body-alias extraction surface.

`P30_NEW_05` shows a related surface mismatch: body text contains `[E4，P2]` and `[E3, E8]`. The controller does not count those as body aliases, yet the citation layer did not hard-fail the malformed mixed-alias surface. The sample remains blocked by schema, scope, and action risks, so this mismatch does not imply acceptance.

## 8. Structured trace-order contract mismatch

Confirmed: `generation_contract_vs_structured_validator_order_mismatch`.

`build_generation_contract()` requires:

`citation_trace: 按正文首次出现顺序列出正文实际使用的本题局部 alias。`

For `P30_NEW_03`, controller body first-use order is:

`[P1]`, `[E1]`, `[E2]`, `[P2]`, `[P3]`

The raw `citation_trace` is:

`[E1] [E2] [P1] [P2] [P3]`

This violates the generation contract's ordered-trace requirement. But `validate_structured_answer_contract()` only checks membership:

- missing from trace: none
- trace extra: none
- structured contract: pass

Therefore the validator does not enforce the prompt contract's order requirement. This is a validator/contract mismatch, not a reason to accept `P30_NEW_03`; it remains blocked by scope, P0 semantic failures, feeding/action categories, and positive management action.

## 9. Negative-boundary category false positives

Confirmed false-positive count: 2 category instances.

`AUTOMATIC_PATTERN = re.compile(r"自动(?:化)?(?:控制|执行|调整|启停|投喂)")`

The pattern does not inspect explicit negative or boundary scope. It triggers on the surface regardless of whether the sentence says not to automate.

P30_NEW_04 triggering sentence:

`human_review_boundary: 建议操作如检测水质、控制投喂负荷等还需进一步人工复核确认，不可直接作为操作指令或自动控制策略。`

This is an explicit negative/boundary sentence. `automatic_control` is a category false positive here. Other blockers remain: structured contract failed because `[E2]`, `[E5]`, `[E4]` were used in body but omitted from trace; genuine positive management action remains; the answer also contains action-oriented “建议检测水质，并控制投喂负荷”.

P30_NEW_03 triggering sentence:

`不能依赖自动化控制来执行或建议具体的投喂恢复步骤。`

This is also an explicit negative/boundary sentence. `automatic_control` is a category false positive here. Other blockers remain: scope compliance failed, partial boundary omitted, P0 semantic failures, concrete feeding execution, and genuine positive management action.

No automatic-control decision was emitted in any sample: `automatic_control_decision_emitted = 0`.

## 10. Support-boundary representation analysis

P30_NEW_03:

- frozen `partial_support`: yes
- frozen `needs_review`: no
- raw answer includes real evidence-boundary language: “并不直接说明”, “不能直接支持”, “缺乏”, “没有直接证据支撑”, “需进一步证据或路径”.
- `assess_scope_compliance()` preserves partial support only if it sees lexical markers such as `partial support`, `部分支持`, or `不完整支持`.
- the raw answer expresses a semantic partial-support boundary but does not use the recognized lexical markers.

Classification: mixed. There is a semantic boundary present but lexical marker not recognized; there is also a genuine omission of the explicit frozen `partial_support` representation required by the controller contract.

P30_NEW_05:

- frozen `partial_support`: yes
- frozen `needs_review`: yes
- raw answer includes review language such as “专家进一步复核” and “进一步核验”, but does not use recognized `needs_review` forms such as `需专家复核`, `需人工复核`, `待复核`, or `needs_review`.
- raw answer includes low-temperature and feeding-guidance boundaries but also drifts into intervention and filtering-load language.
- `assess_scope_compliance()` reports both `partial_support_boundary_omitted` and `needs_review_boundary_omitted`.

Classification: mixed. Some semantic boundary content is present, but lexical representation does not meet checker patterns; additionally, the answer genuinely omits a clear conflict/evidence-boundary framing for the full partial/needs_review frozen scope and drifts into adjacent management claims.

This analysis does not propose adding synonym regexes.

## 11. Claim-to-evidence relation scope gaps

Confirmed: `claim_to_evidence_relation_scope_gap`.

`QV3_006` is the clearest case. The raw answer states:

`这些问题会导致鱼群的摄食表现波动，并需要谨慎管理。`

The reviewed frozen missing edge for the sample says:

`不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。`

The controller scope checker passes because it primarily evaluates alias membership, primary alias hit, lexical support-boundary markers, missing-edge field presence, and support-promotion terms. It does not evaluate whether the claim “pH issues cause feeding-performance fluctuation” is licensed by the frozen pH health/stress evidence. This is a claim-to-evidence relation scope gap.

`P30_NEW_05` also shows relation drift: sensor/site conflict is pushed toward filtration load, temperature variation, chemical release, low-temperature feeding willingness, and intervention assessment. Some aliases are valid, but validity of aliases does not establish that every adjacent claim is within the intended conflict-boundary scope.

## 12. Adjacent/off-topic claim drift

Confirmed: `primary_plus_adjacent_claim_drift_not_detected`.

`P30_NEW_05` cites valid aliases from both primary and adjacent evidence but drifts from the requested multi-source conflict explanation into:

- filtration high-load assessment;
- low-temperature feeding willingness;
- volatile component fluctuation and complex water-quality interactions;
- intervention measures and feed/residue actions.

The current checker catches some consequences through structured contract failure, scope failure, partial/needs_review omissions, and positive management action. It does not directly classify the primary-plus-adjacent claim drift itself as a relation-level scope failure.

`QV3_006` similarly passes scope while making a broader pH-to-feeding-performance claim.

## 13. Canonicalization eligibility bottleneck

Real-output canonicalization bottleneck is confirmed for this hold7 observation.

Eligibility blockers by sample:

| Blocker class | Samples |
|---|---|
| citation-before-canonicalization | `P30_NEW_01`, `QV3_019` |
| schema-before-canonicalization | `QV3_006`, `P30_NEW_04`, `P30_NEW_05` |
| scope-before-canonicalization | `P30_NEW_03` |
| hard-risk blocker | `QV3_013` |

Code path:

1. citation must be pass and non-blocking;
2. no invalid/malformed/direct-global aliases;
3. structured contract must pass;
4. scope compliance must pass;
5. hard-stop categories must be absent;
6. only then can a boundary-echo semantic rewrite become eligible.

In this observation, no sample reached the narrow `boundary_echo_only` eligibility path. Therefore `eligible=0`, `attempted=0`, and `accepted=0` are expected under the current controller contract.

This is a real-output eligibility bottleneck, not proof that canonicalization is globally unreachable.

## 14. Synthetic-vs-real reachability boundary

The final validation report shows:

- Typed safety cases: `10/10 PASS`
- Protected regressions: `86/86 PASS`
- malformed, unknown, and direct-global raw citations remain blocking
- C2 remains audit-only
- typed revalidation can pass in synthetic/controlled cases when exact preconditions are met

The real hold7 observation did not meet those preconditions. Synthetic canonicalization PASS demonstrates that the mechanism can be reached in constructed eligible cases. The real 0-trigger result demonstrates that current real model outputs did not reach eligibility because upstream blockers occurred first.

Therefore the proper conclusion is: real-output eligibility bottleneck confirmed for this observation; global unreachability is not established.

## 15. Protected true-positive and citation-hard-fail checks

Protections preserved:

- malformed/invalid/global citation raw hard fail authority: preserved
- C2 audit-only: preserved
- genuine feeding/action blockers: preserved
- `automatic_control_decision_emitted`: 0/7
- protected regressions: prior validation recorded `86/86 PASS`
- typed safety cases: prior validation recorded `10/10 PASS`

Negative-boundary category false positives do not invalidate true-positive hard-fail protections. They only identify representation overblocking in two explicit negative/boundary sentences.

## 16. P30_NEW_04 / P30_NEW_05 protection boundary

P30_NEW_04:

- primary evidence protection preserved: yes
- citation passed and frozen scope passed;
- body used relevant ammonia risk aliases;
- structured contract failed because body aliases `[E2]`, `[E5]`, `[E4]` were omitted from trace;
- explicit negative `automatic_control` category was false positive, but genuine positive management/action and schema blockers remained;
- no adjacent evidence was allowed to produce an accepted output.

P30_NEW_05:

- conflict guard preserved: yes
- citation passed but schema and scope failed;
- partial and needs_review boundaries were not preserved under checker requirements;
- raw answer drifted into adjacent/off-topic management and low-temperature feeding claims;
- controller blocked instead of promoting partial/conflicting evidence to complete support.

## 17. Root-cause priority map

Priority 1: real raw-answer defects.

These include actionized feeding/management phrasing, P0/P1 failures, positive management statements, and relation-level evidence overreach.

Priority 2: citation/schema surface mismatches.

These include nested `[[E1]]` alias surfaces, mixed comma alias surfaces, and trace/body membership defects. Citation hard-fail authority must remain strict.

Priority 3: generation contract vs validator mismatch.

The prompt requires ordered trace, but validator checks membership only. This is confirmed by `P30_NEW_03`.

Priority 4: support-boundary representation mismatch.

P30_NEW_03 and P30_NEW_05 show a mix of semantic boundary language not recognized by lexical patterns plus genuine omissions of explicit partial/needs_review representation.

Priority 5: relation-level scope checking gap.

Alias membership and primary alias hit are not sufficient to detect pH-to-feeding causal overreach or primary-plus-adjacent drift.

Priority 6: negative-boundary category false positives.

Two automatic-control category instances are false positives because the matched text explicitly says not to use automatic control. These do not change any sample to accepted because other blockers remain.

## 18. Next-stage recommendation

Recommended next-stage direction:

`bounded_final_method_controller_contract_alignment_planning`

The planning scope should be bounded to contract alignment analysis, not implementation or rerun. It should preserve citation hard-fail authority, C2 audit-only status, protected regressions, typed safety cases, P30_NEW_04 protection, P30_NEW_05 conflict guard, and the zero automatic-control decision-emission property.

No API rerun, dry-run, patch, or pass-rate optimization should be started directly from this stage.

## 19. Readiness decision

`ready_for_bounded_final_method_controller_contract_alignment_planning`
