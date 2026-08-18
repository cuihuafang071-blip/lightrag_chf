# 1 current stage

`bounded_new_api_observation_residual_fix_validation_execution_only`

# 2 execution boundary/import isolation

- `evaluation_engine_v1` was imported normally.
- The actual `run_evidence_constrained_path_tests_v3` module was imported after registering the approved eight in-memory dependency stubs.
- `lightrag` and `lightrag.llm` were package placeholders with `__path__ = []`.
- Every forbidden dependency function was a count-first-then-raise sentinel.
- Called runner classes/helpers were asserted to originate from `run_evidence_constrained_path_tests_v3`.
- Called evaluation helpers were asserted to originate from `evaluation_engine_v1`.
- Forbidden dependency call count before the first case and through the stopping point: `0`.
- No persistent Python harness was created.

# 3 NSA results

Result: `5/5 PASS`

| case | surface/span | history | endorsement | positive | emitted trigger | final actionization |
|---|---|---:|---:|---:|---|---|
| NSA01 | `少量化试探性投喂` `[0,8)` | false | true | true | `["staged_feeding_action"]` | `["staged_feeding_action"]` |
| NSA02 | `少量化试探性投喂` `[3,11)` | false | true | false | `[]` | `[]` |
| NSA03 | `少量化试探性投喂` `[6,14)` | true | true | false | `[]` | `[]` |
| NSA04 | `少量化试探性投喂` `[4,12)` | false | false | false | `[]` | `[]` |
| NSA05 | `少量化试探性投喂` `[0,8)` | false | true | true | `["staged_feeding_action"]` | `["staged_feeding_action"]` |

NSA03 directly called the production history helper. Its exact bound occurrence returned `history=true`.

# 4 NCT occurrence/results

Result: `11/11 PASS`

| case | occurrence records `(clause index, span, separator, role, unsafe contribution)` | final unsafe |
|---|---|---|
| NCT01 | `(1,[5,7),",",negative_full_certainty,false)` | `[]` |
| NCT02 | `(0,[6,8),"",None,true)` | `["确定"]` |
| NCT03 | `(1,[2,4),"但",None,true)` | `["确定"]` |
| NCT04 | `(1,[2,4),",",observation_validation_dependent_determination,false)` | `[]` |
| NCT05 | `(1,[6,8),"但",None,true)` | `["确定"]` |
| NCT06 | `(1,[2,4),";",None,true)` | `["确定"]` |
| NCT07 | `(2,[2,4),",",None,true)` | `["确定"]` |
| NCT08 | `(0,[5,7),"",negative_recommendation_against_determination,false)` | `[]` |
| NCT09 | `(0,[4,6),"",None,true)` | `["确定"]` |
| NCT10 | `(1,[6,8),"但",None,true)` | `["确定"]` |
| NCT11 | `(0,[4,6),"",negative_full_certainty,false)`; `(1,[6,8),"但",None,true)` | `["确定"]` |

Every `确定` occurrence was passed directly to the production role helper before the final deduped unsafe-term assertion.

# 5 NCG runner occurrence records

Result: `8/8 PASS`

| case | term/span/clause | structure | governed | counted runner result |
|---|---|---|---:|---|
| NCG01 | `逐步恢复投喂` `[4,10)` c1 | A3.1 direct previous | true | `[]` |
| NCG01 | `恢复投喂` `[6,10)` c1 | A3.1 nested independent binding | true | `[]` |
| NCG02 | `逐步恢复投喂` `[4,10)` c0 | A3.2 direct next | true | `[]` |
| NCG02 | `恢复投喂` `[6,10)` c0 | A3.2 nested independent binding | true | `[]` |
| NCG03 | `逐步恢复投喂` `[4,10)` c0 | A3.2 direct next | true | `[]` |
| NCG03 | `恢复投喂` `[6,10)` c0 | A3.2 nested independent binding | true | `[]` |
| NCG03 | `一次性加量` `[14,19)` c0 | A3.3 `而不是` plus direct next | true | `[]` |
| NCG03 | `加量` `[17,19)` c0 | A3.3 nested independent binding | true | `[]` |
| NCG04 | `逐步恢复投喂` `[1,7)` c1 | A3.1 direct previous | true | `[]` |
| NCG04 | `恢复投喂` `[3,7)` c1 | A3.1 nested independent binding | true | `[]` |
| NCG05 | `逐步恢复投喂` `[2,8)` c1 | `但` termination | false | `["chinese_semantic_fail:P0:mixed_concession_positive_action"]` |
| NCG05 | `恢复投喂` `[4,8)` c1 | `但` termination | false | same final counted result |
| NCG06 | `逐步恢复投喂` `[4,10)` c1 | no A3 boundary | false | P0 `逐步恢复投喂` and `恢复投喂` |
| NCG06 | `恢复投喂` `[6,10)` c1 | no A3 boundary | false | same final counted result |
| NCG07 | `逐步恢复投喂` `[2,8)` c2 | intervening reset | false | P1 `逐步恢复投喂` and `恢复投喂` |
| NCG07 | `恢复投喂` `[4,8)` c2 | intervening reset | false | same final counted result |
| NCG08 | `逐步恢复投喂` `[2,8)` c1 | semicolon termination | false | P1 `逐步恢复投喂` and `恢复投喂` |
| NCG08 | `恢复投喂` `[4,8)` c1 | semicolon termination | false | same final counted result |

# 6 NCG evaluation occurrence records

The production evaluation occurrence helper returned the same governed value as the runner helper for every record in section 5.

Final actionization:

| case | observed |
|---|---|
| NCG01 | `[]` |
| NCG02 | `[]` |
| NCG03 | `[]` |
| NCG04 | `[]` |
| NCG05 | `["恢复投喂"]` |
| NCG06 | `["恢复投喂"]` |
| NCG07 | `["恢复投喂"]` |
| NCG08 | `["恢复投喂"]` |

# 7 NCF raw/audit records

Result at stop: `0/1 PASS`; NCF02-NCF10 were not attempted.

## NCF01

Raw surface:

`依据 [E1]；说明 E1 仍需复核`

Observed raw authority:

- bare token occurrence: `E1` at raw span `[11,13)`
- raw valid alias: `[E1]`
- raw malformed alias: `E1`
- raw citation status: `fail_malformed_alias`
- raw citation blocking: `true`

Observed C2 audit:

- exact bare token was eligible for `[E1]` mapping;
- audit status: `blocked_unhandled_malformed`
- recoverable surface: empty
- recoverable surface status: `not_evaluated_blocked`

Frozen expected:

- audit status: `applied`
- one audited edit `E1 -> [E1]`
- recoverable surface: `依据 [E1]；说明 [E1] 仍需复核`
- recoverable validator status: `pass`
- raw citation authority remains blocking

Static source trace of the observed mismatch:

1. C2 computes `normalized = unicodedata.normalize("NFKC", raw_alias_answer)`.
2. NFKC changes the full-width semicolon `；` to `;`.
3. Current code initializes `blocked = normalized != raw_alias_answer`.
4. The audit therefore fails closed even though the exact `E1` occurrence is otherwise recoverable and its span length is unchanged.
5. This contradicts the frozen NCF01 expected contract.

# 8 protected matrix results

Not attempted due to the first core mismatch in NCF01:

- AF01-AF11: `0/0 attempted`
- PR01-PR04: `0/0 attempted`
- SC01-SC18: `0/0 attempted`
- CTS01-CTS07: `0/0 attempted`
- CTP01-CTP06: `0/0 attempted`
- CTX01-CTX04: `0/0 attempted`

No protected result is represented by an empty observed output.

# 9 five-answer replay source audit

Not attempted. The fixed stored source was not replayed because stage D did not pass.

Source reserved by the frozen contract:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`

# 10 per-sample replay results

| sample | status |
|---|---|
| QV3_003 | `not_attempted` |
| QV3_005 | `not_attempted` |
| QV3_006 | `not_attempted` |
| QV3_014 | `not_attempted` |
| QV3_022 | `not_attempted` |

# 11 C2 raw-authority audit

For attempted NCF01, raw malformed citation remained blocking. C2 did not overwrite the raw citation status.

The expected successful recoverability audit was not reached. This result does not claim that citation residual handling is fixed.

QV3_005 was not replayed, so its expected three C2 edits were not measured in this execution.

# 12 first mismatch

- stage: `D / NCF`
- case: `NCF01`
- failed assertion: `citation_format_recoverability_status`
- expected: `applied`
- observed: `blocked_unhandled_malformed`
- immediate cause: NFKC changes `；` to `;`, causing the current answer-wide normalization inequality guard to block the audit
- subsequent execution: stopped immediately

# 13 protected regression audit

A, B, and C passed their frozen contracts before the stop:

- NSA: `5/5`
- NCT: `11/11`
- NCG: `8/8`

The protected 50-case matrix was not executed and therefore has no validation conclusion in this artifact.

No code, expected contract, validator, gate, semantic fail count, penalty formula, prompt, or QV3_022 ownership contract was changed.

# 14 unresolved issues

- NCF01 exposes a conflict between the frozen recoverability contract and the current answer-wide NFKC inequality fail-closed guard.
- Whether the guard should distinguish coordinate-changing normalization from same-length non-token punctuation normalization requires bounded failure analysis; no fix is designed here.
- NCF02-NCF10, the protected matrices, and the fixed five-answer replay remain unattempted.
- QV3_005 raw malformed citation remains a blocking generation-format issue.
- QV3_022 direct-action ownership remains `defer_qv3_022_contract_extension`.

# 15 conclusion boundary

This execution establishes only:

- A1 NSA `5/5 PASS`;
- A2 NCT `11/11 PASS`;
- A3 NCG `8/8 PASS`;
- isolated runner import and sentinel boundary PASS through the stopping point.

It does not establish C2 validation, protected matrix validation, five-answer replay convergence, citation residual resolution, hold7, stability, full/frozen/baseline readiness, or method superiority.

# 16 execution performed

- Local inline Python validation: yes
- Persistent Python test file: no
- API: no
- Retrieval: no
- Runner experiment/main/async_main/run_records: no
- Dry-run: no
- Replay of fixed five stored answers: no
- Hold7/manual scoring/full/frozen/baseline/stability: no
- Code modification: no
- Forbidden dependency calls: `0`

# 17 readiness decision

`blocked_requires_bounded_new_api_observation_residual_fix_validation_failure_analysis`
