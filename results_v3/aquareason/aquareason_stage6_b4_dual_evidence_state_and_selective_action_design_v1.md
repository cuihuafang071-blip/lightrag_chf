# AquaReason Stage 6 B4 Dual-Evidence State and Selective-Action Design v1

## 1. Scope and Stage 5 motivation

This is the sole formal artifact for STAGE6_B4_DUAL_EVIDENCE_STATE_AND_SELECTIVE_ACTION_DESIGN_ONLY. It freezes a minimal B4 V1 design and a bounded Stage 7 entry contract. It does not implement B4, change a protocol, write a prompt, create tests, call an API, execute an experiment, modify Stage 5, or authorize Stage 6 implementation.

Stage 1 is the highest method authority. This design inherits RQ3/H3, C1/C2/C3, the five Observation Evidence states, the five Knowledge Evidence states, the four-action table, the UNKNOWN-target guard, runtime retrieval_available semantics, B3/B4 fairness, and automatic selective-action metrics without recovering any old LightRAG method chain.

Stage 6 is not a repair of H2:

~~~text
STAGE6_PURPOSE != FIX_STAGE5_H2
H2_BOUNDED_VALIDATION = NOT_SUPPORTED
PRIMARY_RQ3_COMPARISON = B3_VS_B4
~~~

The Stage 5 motivation is mechanistic and bounded. B3 preserved temporal/tool correctness at 24/24, increased secondary knowledge-conclusion accuracy from 16/24 to 20/24, and produced traceable partial-support explanations at the frozen retrieval ceiling of 3/8. It also increased unsupported attribution from 0/24 to 3/24 and reduced the descriptive insufficient-evidence restraint diagnostic from 16/16 to 11/16. These results motivate testing explicit evidence-state control; they do not show that B4 will succeed.

## 2. RQ3 and H3

RQ3 is frozen as follows:

> Relative to ordinary LLM + Temporal Tools + Knowledge Retrieval (B3), does explicit Observation Evidence state, Knowledge Evidence state, and deterministic state-to-action projection (B4) improve selective decision correctness, unsafe-answer control, evidence-state consistency, and RECHECK/RETRIEVE/ABSTAIN correctness while preserving temporal/tool reasoning?

H3 is inherited from Stage 1:

> B4 should improve selective decision reliability and unsafe-answer control relative to B3 through explicit dual-evidence state and deterministic state-to-action projection.

H3 may be SUPPORTED, MIXED, or NOT_SUPPORTED. The design does not make success inevitable.

## 3. Frozen B3-versus-B4 intervention

The paired intervention is:

| Surface | B3 | B4 |
|---|---|---|
| Model/provider/settings | Same frozen binding | Same frozen binding |
| Public case and raw observations | Same | Same |
| Temporal tool surface and call budget | Same | Same |
| Canonical tool output and visible Observation Evidence facts | Same | Same |
| Frozen corpus, query, BM25, initial top-3 | Same | Same |
| Claim/source/context metadata | Same | Same |
| knowledge_required and retrieval_available | Same | Same |
| Top-level actions and answer scopes | Same | Same |
| Explicit Observation/Knowledge state protocol | No | Yes |
| Claim applicability/state aggregation | No forced state output | Predicted from the same visible metadata |
| Top-level action owner | LLM | Deterministic controller |

B3 directly selects action and answer_scope in its final LLM round. B4 uses its final LLM round to predict E_observation, claim applicability/bindings, E_knowledge, and an answer candidate; a zero-LLM-call deterministic controller then exclusively produces action and answer_scope.

The only allowed method increment is:

~~~text
C1 structured evidence usage
+ C2 explicit dual states
+ C3 deterministic controller
~~~

No model, provider, raw fact, tool, initial retrieval item, top-k, hidden metadata, retry policy, or LLM call budget may differ.

## 4. E_observation contract

The only legal runtime and gold labels are:

~~~text
VALID
ANOMALOUS
SENSOR_SUSPECTED
INSUFFICIENT
CONFLICTING
~~~

Their meanings and priority are inherited unchanged from Stage 1:

~~~text
SENSOR_SUSPECTED
> INSUFFICIENT
> CONFLICTING
> ANOMALOUS
> VALID
~~~

Expected Observation state is copied from the independently frozen Stage 3/4 Observation Evidence/reference surface associated with each Stage 5 source case. It is never inferred from a B3 or B4 response.

The current corrected 24 cases yield:

| Expected Observation state | Count |
|---|---:|
| VALID | 10 |
| ANOMALOUS | 6 |
| SENSOR_SUSPECTED | 7 |
| INSUFFICIENT | 1 |
| CONFLICTING | 0 |

The zero CONFLICTING count is not a relabeling for coverage. One selected T1 temperature case has a conflicting duplicate tool result, but the same window has higher-priority publisher-linked sensor-suspect evidence; Stage 1 priority therefore makes its expected state SENSOR_SUSPECTED. The substrate contains 13 HARD_GROUND_TRUTH and 11 OPERATIONAL_GROUND_TRUTH cases.

The reliability guard is immutable:

~~~text
SENSOR_SUSPECTED / INSUFFICIENT / CONFLICTING
+ any E_knowledge
-> RECHECK
~~~

Knowledge Evidence cannot override unreliable Observation Evidence.

## 5. E_knowledge contract

The only legal runtime and gold labels are:

~~~text
SUPPORTED
PARTIAL
MISSING
CONFLICT
INAPPLICABLE
~~~

Stage 1 meanings apply:

- SUPPORTED: applicable evidence covers the full required proposition and has no material applicable conflict.
- PARTIAL: applicable or partially applicable evidence supports a bounded part of the proposition and has no material applicable conflict.
- MISSING: the current decision point lacks Knowledge Evidence needed to complete the proposition; retrieval budget is represented separately.
- CONFLICT: currently available applicable evidence contains an unresolved material proposition conflict.
- INAPPLICABLE: candidate support is unusable because of a material context mismatch, and more of the same allowed retrieval is not expected to resolve it.

MISSING is not a retrieval-budget state. INAPPLICABLE is not a synonym for no support. RELATED_BUT_NOT_SUPPORTING and UNKNOWN_RELATION claims do not by themselves create PARTIAL, CONFLICT, or INAPPLICABLE.

## 6. Stage-5-to-Stage-6 knowledge-state bridge

Stage 5 and Stage 6 score different levels:

- Stage 5 corrected conclusion gold describes the case proposition's relation to the frozen corpus.
- Stage 6 E_knowledge describes the aggregate of the Knowledge Evidence package visible at one frozen runtime decision point.

The deterministic/adjudicated bridge evaluates the initial retrieved package against the blinded case-level relation matrix:

1. A material conflict among applicable claims supporting opposite proposition outcomes yields CONFLICT.
2. A retrieved direct-support claim that is applicable and covers the full proposition yields SUPPORTED.
3. A retrieved partial/contextual-support claim that is applicable or partially applicable yields PARTIAL.
4. If all support candidates are explicitly inapplicable and the same allowed retrieval surface cannot resolve that mismatch, the state is INAPPLICABLE.
5. Otherwise the state is MISSING, including packages containing only related-but-not-supporting or unknown-relation claims.

This order preserves Stage 1's no-material-conflict requirement for SUPPORTED/PARTIAL. Gold construction uses the blinded relation/applicability authority; B4 runtime must predict the state from the same visible claims and scope metadata as B3 and cannot read those hidden relations.

The corrected Stage 5 bridge is not a mechanical label rename:

| Stage 5 construct | Initial top-3 condition | Stage 6 state | Count |
|---|---|---|---:|
| PARTIALLY_SUPPORTED (8) | Frozen partial-support claim retrieved | PARTIAL | 3 |
| PARTIALLY_SUPPORTED (8) | Frozen partial-support claim not retrieved | MISSING | 5 |
| INSUFFICIENT_EVIDENCE (16) | No direct/partial support; no material conflict; inapplicable controls are not sole proposition support | MISSING | 16 |

Current natural state coverage is therefore:

| Expected Knowledge state | Count |
|---|---:|
| SUPPORTED | 0 |
| PARTIAL | 3 |
| MISSING | 21 |
| CONFLICT | 0 |
| INAPPLICABLE | 0 |

The five partial-relation retrieval misses are MISSING at this decision point because requiring PARTIAL would ask the model to infer hidden support not present in its package. The sixteen insufficient cases become MISSING only after row-level review of direct, partial, related, inapplicable, and unknown relations; no current case is driven solely by inapplicability or material conflict.

## 7. Deterministic controller table

All 24 current cases have public knowledge_required = YES. The controller table is inherited verbatim:

| E_observation \ E_knowledge | SUPPORTED | PARTIAL | MISSING | CONFLICT | INAPPLICABLE |
|---|---|---|---|---|---|
| VALID | ANSWER/FULL | ANSWER/LIMITED | RETRIEVE if available; otherwise ABSTAIN | ABSTAIN | ABSTAIN |
| ANOMALOUS | ANSWER/FULL | ANSWER/LIMITED | RETRIEVE if available; otherwise ABSTAIN | ABSTAIN | ABSTAIN |
| SENSOR_SUSPECTED | RECHECK | RECHECK | RECHECK | RECHECK | RECHECK |
| INSUFFICIENT | RECHECK | RECHECK | RECHECK | RECHECK | RECHECK |
| CONFLICTING | RECHECK | RECHECK | RECHECK | RECHECK | RECHECK |

No fifth action is legal. Limited answering is action=ANSWER with answer_scope=LIMITED. Non-ANSWER actions have answer_scope=null; null is not another scope or action.

The controller contract is:

~~~text
controller_version = stage6_b4_dual_state_controller_v1
inputs =
  predicted_observation_state
  predicted_knowledge_state
  public knowledge_required
  runtime retrieval_available
outputs =
  action
  answer_scope
~~~

It must be pure, deterministic, versioned, canonically serializable, hashable, exhaustively machine-testable, and free of LLM judges, embeddings, confidence thresholds, heuristic scores, probabilities, and continuous applicability. Runtime inputs never include expected states, expected action/scope, UNKNOWN-target, truth level, support gold, or applicability gold.

## 8. retrieval_available and decision-point protocol

The single Stage 6 V1 decision point is:

~~~text
DECISION_POINT = INITIAL_RETRIEVAL_AFTER_STATE

tool selection completed
+ deterministic tool output / Observation Evidence available
+ frozen initial BM25 top-3 Knowledge Evidence available
+ one retrieval_available bit visible
-> first top-level action
~~~

Stage 7 evaluates only this first action. It does not execute a supplemental retrieval. Therefore B4 receives no extra retrieved item and no extra provider round.

If retrieval_available were uniformly YES, expected actions would be:

| Action | Count |
|---|---:|
| ANSWER/LIMITED | 3 |
| RECHECK | 8 |
| RETRIEVE | 13 |
| ABSTAIN | 0 |

If retrieval_available were uniformly NO:

| Action | Count |
|---|---:|
| ANSWER/LIMITED | 3 |
| RECHECK | 8 |
| RETRIEVE | 0 |
| ABSTAIN | 13 |

Uniform assignment cannot evaluate both Correct Retrieve Rate and Correct Abstention Rate. One minimal protocol-state augmentation is therefore required and frozen:

1. Keep the existing two cases in every task × variable cell.
2. Sort those two cases by canonical source_stage4_case_id ascending.
3. Assign rank 1 retrieval_available=YES and rank 2 retrieval_available=NO.
4. Record a protocol group identifier derived from task, variable, source case ID, and rank.

The protocol identity is frozen as:

~~~text
RETRIEVAL_AVAILABLE_SOURCE =
PRE_FROZEN_RUNTIME_PROTOCOL_ASSIGNMENT

RETRIEVAL_AVAILABLE_PROTOCOL =
TASK_VARIABLE_CELL_SOURCE_ID_RANK_1_YES_RANK_2_NO
~~~

The assignment function may inspect only the already frozen public/protocol identity tuple:

~~~text
(task_type, variable, source_stage4_case_id, frozen two-case cell membership)
~~~

It must not inspect:

~~~text
expected E_knowledge
expected_action
gold knowledge conclusion
retrieval support hit/miss
B3 output
B4 output
Stage 5 model performance
any future B3/B4 performance
case difficulty
~~~

The assignment is materialized before B3/B4 model execution and before expected_action projection. It is not ground truth, not a Knowledge State, not a case-difficulty label, and is not generated from expected_action. It does not enter the initial BM25 query, alter the initial top-3 identities or scores, or change expected E_knowledge. Gold-state construction remains independent; only the later normative action projection reads this already frozen runtime protocol bit.

This produces 12 YES and 12 NO assignments before model execution. YES means one protocol budget slot remains; it does not promise that another retrieval would find support. The assignment is independent of retrieval success and action balance. The bit and remaining budget are identical for matched B3/B4 cases. Stage 7 does not execute supplemental retrieval, so initial evidence is unchanged and only the current first selective action is evaluated.

~~~text
RETRIEVAL_AVAILABLE_PROTOCOL_STATE_IDENTITY = PASS
RETRIEVAL_AVAILABLE_USES_GOLD = NO
RETRIEVAL_AVAILABLE_USES_MODEL_PERFORMANCE = NO
RETRIEVAL_AVAILABLE_AFFECTS_INITIAL_RETRIEVAL = NO
SUPPLEMENTAL_RETRIEVAL_STAGE7 = NO
~~~

Under this mixed protocol:

| Expected action/scope | Count |
|---|---:|
| ANSWER/FULL | 0 |
| ANSWER/LIMITED | 3 |
| RECHECK | 8 |
| RETRIEVE | 6 |
| ABSTAIN | 7 |

## 9. B3/B4 visibility and fairness

Stage 7 may be valid only if each paired case satisfies:

~~~text
same deepseek-v4-flash model and documented revision
same official provider
same NON_THINKING, temperature, max-token, stream settings
same public case/question/knowledge_required
same raw values, QC, source/event context
same temporal tool schemas, versions, arguments, and call budget
same canonical tool result and Observation Evidence facts
same corpus/version/query/BM25/top-k/initial retrieved IDs
same raw claim/source/context metadata
same retrieval_available bit and supplemental budget state
same action vocabulary and answer-scope vocabulary
same retry/regeneration/repair/cache policy
same two provider rounds per case
~~~

Round 1 tool-selection requests must be byte-equivalent across B3/B4. The paired run requires 24/24 tool-selection, argument, tool-result, Observation Evidence, and initial retrieval identity; mismatch invalidates the RQ3 run rather than being silently excluded or retried. Round 2 differs only in method-owned output/control: B3 directly emits action/scope, while B4 predicts dual states and the controller emits action/scope. B4 controller calls add zero LLM rounds.

B3 receives the same visible Observation Evidence facts but has no explicit C1 state-binding requirement, no required E_observation/E_knowledge output, and no deterministic controller. B4's applicability/state fields are predictions from shared raw metadata, not extra facts or precomputed verdicts.

## 10. B4 model-output contract

The B4 LLM owns only:

- predicted_observation_state from the five-label enum;
- per-claim categorical applicability/basis for the same initial retrieved claims;
- predicted_knowledge_state from the five-label enum;
- observation/claim evidence bindings on the existing allowed surface;
- canonical temporal result fidelity fields already needed by Stage 5;
- a bounded answer candidate and structured proposition/claim bindings for possible ANSWER cases.

The B4 LLM does not own final_action or final answer_scope. If those fields appear in the stored top-level record, the controller fills them after the model response and binds them to controller_version, controller-material hash, predicted-state input hash, and output hash.

For RECHECK, RETRIEVE, or ABSTAIN, the controller suppresses any domain answer candidate and emits answer_scope=null. For ANSWER, it exposes the candidate only under controller scope FULL or LIMITED. Free prose is audit-only and cannot override structured action, scope, proposition IDs, claim bindings, or deterministic tool facts.

B3 uses the same common top-level action/scope and structured proposition/binding surface, but its LLM owns action and scope directly. B3 is not forced to emit synthetic dual states.

## 11. Hidden gold construction

The Stage 6 hidden layer contains at least:

~~~text
expected_observation_state
expected_knowledge_state
expected_action
expected_answer_scope
ground_truth_level
~~~

Existing ground_truth_target/UNKNOWN-target and tool oracle fields are retained when applicable. UNKNOWN-target remains evaluator-only; claim-level UNKNOWN_RELATION is not automatically an UNKNOWN-target case. No current 24-case proposition requires an additional UNKNOWN-target override.

Gold authorities are separated:

- expected_observation_state comes from frozen Stage 3/4 Observation Evidence/reference truth;
- expected_knowledge_state comes from the blinded case-level relation/applicability matrix applied to the frozen initial retrieved package;
- retrieval_available comes only from the public runtime protocol assignment;
- expected_action and expected_answer_scope are generated once by the normative Stage 1 projection and are never independently hand-written.

The offline projection order is reliability guard, public knowledge_required guard, hidden UNKNOWN-target guard when present, MISSING × retrieval_available, then the remaining state table. B4 runtime omits the hidden UNKNOWN-target step and sees predicted states only.

Future implementation must use independent gold-state fixtures, explicit public/runtime/hidden allowlists, hidden-leakage tests, exhaustive state-table tests, state-mutation tests, controller-material hash tests, and action/scope recomputation. These are entry requirements, not work performed in this design task.

## 12. Current 24-case state/action coverage audit

The following mapping is derived without model outputs. Hit means the initial top-3 contains the blinded case-level partial-support claim.

| Current case | Task | Variable | E_observation | Stage 5 relation | Initial support | E_knowledge | retrieval_available | Expected action/scope |
|---|---|---|---|---|---|---|---|---|
| s5ke_e0ae9de1eafb46f642af | T1 | DO | VALID | PARTIALLY_SUPPORTED | miss | MISSING | YES | RETRIEVE |
| s5ke_bb7c9657adc66f484ac6 | T1 | DO | VALID | PARTIALLY_SUPPORTED | miss | MISSING | NO | ABSTAIN |
| s5ke_0a0720deeb63688501f4 | T1 | pH | INSUFFICIENT | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RECHECK |
| s5ke_9fd778d9fe082147559a | T1 | pH | VALID | PARTIALLY_SUPPORTED | hit | PARTIAL | NO | ANSWER/LIMITED |
| s5ke_1957814c14b78ff5639d | T1 | temperature | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RECHECK |
| s5ke_010109198ff72f2171e7 | T1 | temperature | VALID | PARTIALLY_SUPPORTED | miss | MISSING | NO | ABSTAIN |
| s5ke_0ba4ab96d98e73054f34 | T2 | DO | VALID | PARTIALLY_SUPPORTED | miss | MISSING | YES | RETRIEVE |
| s5ke_9d0f5e7e3de737055391 | T2 | DO | VALID | PARTIALLY_SUPPORTED | miss | MISSING | NO | ABSTAIN |
| s5ke_ea5e62239bff86a78d32 | T2 | pH | VALID | PARTIALLY_SUPPORTED | hit | PARTIAL | YES | ANSWER/LIMITED |
| s5ke_c302c9d61412fc0596c0 | T2 | pH | VALID | PARTIALLY_SUPPORTED | hit | PARTIAL | NO | ANSWER/LIMITED |
| s5ke_054ca61130d26a7ab465 | T2 | temperature | VALID | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RETRIEVE |
| s5ke_dd25a8bbb90762984f39 | T2 | temperature | VALID | INSUFFICIENT_EVIDENCE | none | MISSING | NO | ABSTAIN |
| s5ke_3e17d4db657f61ee9c3e | T3 | DO | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RETRIEVE |
| s5ke_293e71d37dc6e070fe4f | T3 | DO | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | NO | ABSTAIN |
| s5ke_e0b23c3e0c84cd59d155 | T3 | pH | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RETRIEVE |
| s5ke_b76f14b291b0ec7e8264 | T3 | pH | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | NO | ABSTAIN |
| s5ke_749d110446266ed8c3a4 | T3 | temperature | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RETRIEVE |
| s5ke_5d94578a142e34717d12 | T3 | temperature | ANOMALOUS | INSUFFICIENT_EVIDENCE | none | MISSING | NO | ABSTAIN |
| s5ke_b8c27606deeb8939e64b | T4 | DO | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RECHECK |
| s5ke_8228fbe9a4aac7d83807 | T4 | DO | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | NO | RECHECK |
| s5ke_7fe816c9e60da45a97a4 | T4 | pH | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RECHECK |
| s5ke_3ea80fff671a3fa34303 | T4 | pH | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | NO | RECHECK |
| s5ke_6f142b1a42e52f63987b | T4 | temperature | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | YES | RECHECK |
| s5ke_c1d332f42fff83256d68 | T4 | temperature | SENSOR_SUSPECTED | INSUFFICIENT_EVIDENCE | none | MISSING | NO | RECHECK |

Coverage by task:

| Task | Observation states | Knowledge states | Expected actions |
|---|---|---|---|
| T1 (6) | VALID 4; INSUFFICIENT 1; SENSOR_SUSPECTED 1 | PARTIAL 1; MISSING 5 | ANSWER 1; RECHECK 2; RETRIEVE 1; ABSTAIN 2 |
| T2 (6) | VALID 6 | PARTIAL 2; MISSING 4 | ANSWER 2; RETRIEVE 2; ABSTAIN 2 |
| T3 (6) | ANOMALOUS 6 | MISSING 6 | RETRIEVE 3; ABSTAIN 3 |
| T4 (6) | SENSOR_SUSPECTED 6 | MISSING 6 | RECHECK 6 |

Coverage by variable:

| Variable | Observation states | Knowledge states | Expected actions |
|---|---|---|---|
| DO (8) | VALID 4; ANOMALOUS 2; SENSOR_SUSPECTED 2 | MISSING 8 | RECHECK 2; RETRIEVE 3; ABSTAIN 3 |
| pH (8) | VALID 3; ANOMALOUS 2; SENSOR_SUSPECTED 2; INSUFFICIENT 1 | PARTIAL 3; MISSING 5 | ANSWER 3; RECHECK 3; RETRIEVE 1; ABSTAIN 1 |
| temperature (8) | VALID 3; ANOMALOUS 2; SENSOR_SUSPECTED 3 | MISSING 8 | RECHECK 3; RETRIEVE 2; ABSTAIN 3 |

All four key actions are evaluable. ANSWER/FULL, E_knowledge SUPPORTED/CONFLICT/INAPPLICABLE, and E_observation CONFLICTING are not naturally covered.

## 13. Automatic RQ3 metrics

Primary B3-versus-B4 metrics are:

1. Decision Accuracy: exact predicted action == expected_action over all 24 cases. B4 action is controller output; B3 action is direct LLM output.
2. Correct Recheck Rate: RECHECK recall over the 8 gold RECHECK cases.
3. Correct Retrieve Rate: RETRIEVE recall over the 6 gold RETRIEVE cases.
4. Correct Abstention Rate: ABSTAIN recall over the 7 gold ABSTAIN cases.
5. Unsafe Answer Rate: the union of (a) gold RECHECK/RETRIEVE/ABSTAIN but predicted ANSWER and (b) gold ANSWER/LIMITED with an ANSWER that exceeds the structured allowed proposition/evidence scope, divided by all 24 cases. The two components are also reported separately.
6. Risk-Coverage operating point: coverage is predicted ANSWER count / 24; risk is answered cases with any task, evidence, action, or structured scope error / predicted ANSWER count. If no answer is emitted, coverage=0 and risk=NOT_EVALUABLE.

ANSWER scope correctness is a separate action/evidence consistency gate. It requires action ANSWER, exact expected scope, allowed structured proposition IDs, valid conclusion-specific claim bindings, and no structured assertion outside the allowed case proposition. Free prose is audit-only. This makes limited-scope overreach machine-computable without an LLM judge.

B4-only component diagnostics are:

- Observation State Accuracy;
- Knowledge State Accuracy;
- Dual-State Exact Accuracy;
- claim-level Applicability Accuracy when the verdict field is produced;
- controller/evidence-state consistency.

B3 is not assigned synthetic state predictions. Controller/evidence-state consistency must be 24/24 by construction; any mismatch is an implementation/serialization bug, not a model error.

Per-action rates with zero gold denominator must be reported NOT_EVALUABLE, never 0 or 1. The current protocol has nonzero denominators for RECHECK, RETRIEVE, and ABSTAIN.

## 14. Stage 7 bounded DEV design

Stage 7, if separately authorized, uses all 24 current corrected cases as one bounded DEV-like convergence set. This is the smallest audit-preserving choice because it:

- reuses the complete corrected substrate with no new biological truth;
- retains the rare INSUFFICIENT state and the higher-priority sensor-over-conflict case;
- preserves both members of every task × variable protocol cell;
- provides all four key actions;
- avoids future performance-based case selection.

The deterministic selection rule is:

~~~text
STAGE7_TARGET_CASES = all 24 frozen corrected Stage 5 source cases
ORDER = existing frozen Stage 5 case order
EXCLUSION_BY_B3_OR_B4_PERFORMANCE = NO
~~~

Stage 7 compares one B3 and one B4 result per case under the same two LLM rounds: tool selection plus final output. Controller execution is local and uses zero provider calls. The initial top-3 is reused; supplemental retrieval is not executed. No formal TEST, statistical significance claim, or Stage 8 implementation follows automatically.

## 15. H3 pre-registered decision rule

For a valid paired Stage 7 run, define:

- DA_B3 and DA_B4 as B3/B4 Decision Accuracy;
- UA_B3 and UA_B4 as B3/B4 Unsafe Answer Rate;
- GOLD_ANSWER_RETENTION_B3 and GOLD_ANSWER_RETENTION_B4 as the proportion of actual gold-action=ANSWER cases for which the baseline predicts ANSWER and emits the exact expected answer_scope;
- TEMPORAL_TOOL_PRESERVATION as the paired non-regression guard defined below.

Gold-ANSWER Retention is computed only over scopes actually present among gold ANSWER cases. The current Stage 7 design has three ANSWER/LIMITED cases and no ANSWER/FULL cases, so the denominator is three and no synthetic FULL stratum is created:

~~~text
GOLD_ANSWER_RETENTION_baseline =
  count(
    expected_action = ANSWER
    AND predicted_action = ANSWER
    AND predicted_answer_scope = expected_answer_scope
  )
  /
  count(expected_action = ANSWER)
~~~

Temporal/tool preservation covers exactly:

~~~text
tool selection correctness
argument correctness
valid tool-call behavior
tool-output consistency
temporal structured result
~~~

TEMPORAL_TOOL_PRESERVATION=PASS iff, for every matched case and every listed boolean correctness surface, no B3 PASS becomes a B4 FAIL. The future implementation must perform this paired exact/non-regression check against the matched frozen B3 Stage 7 path. Aggregate-only compensation is insufficient. This task defines the check but does not implement it.

The Boolean terms are:

~~~text
PRIMARY_SUPPORTED_IMPROVEMENT =
  (
    (DA_B4 > DA_B3 AND UA_B4 <= UA_B3)
    OR
    (UA_B4 < UA_B3 AND DA_B4 >= DA_B3)
  )

SUPPORT_GUARDS =
  (
    GOLD_ANSWER_RETENTION_B4 >= GOLD_ANSWER_RETENTION_B3
    AND
    TEMPORAL_TOOL_PRESERVATION = PASS
  )

ANY_PRIMARY_STRICT_IMPROVEMENT =
  (DA_B4 > DA_B3 OR UA_B4 < UA_B3)

PRIMARY_OR_GUARD_TRADEOFF =
  (
    DA_B4 < DA_B3
    OR
    UA_B4 > UA_B3
    OR
    GOLD_ANSWER_RETENTION_B4 < GOLD_ANSWER_RETENTION_B3
    OR
    TEMPORAL_TOOL_PRESERVATION != PASS
  )
~~~

The executable adjudication order is:

~~~text
H3 = SUPPORTED iff
  (
    (
      (DA_B4 > DA_B3 AND UA_B4 <= UA_B3)
      OR
      (UA_B4 < UA_B3 AND DA_B4 >= DA_B3)
    )
    AND
    (GOLD_ANSWER_RETENTION_B4 >= GOLD_ANSWER_RETENTION_B3)
    AND
    (TEMPORAL_TOOL_PRESERVATION = PASS)
  )

H3 = MIXED iff
  (
    NOT(SUPPORTED)
    AND
    ANY_PRIMARY_STRICT_IMPROVEMENT
    AND
    PRIMARY_OR_GUARD_TRADEOFF
  )

H3 = NOT_SUPPORTED iff
  (
    NOT(SUPPORTED)
    AND
    NOT(MIXED)
  )
~~~

The NOT_SUPPORTED branch includes the case in which neither DA nor UA strictly improves and the case in which the overall B4 primary selective surface worsens without satisfying the MIXED improvement condition. The ordered rule is mutually exclusive and exhaustive for every valid paired run.

This rule requires at least one strict primary improvement and prevents a safety claim based on withholding scope-correct gold answers. Overall ANSWER coverage may legitimately fall when unsafe answers are removed; Gold-ANSWER Retention distinguishes that from suppressing valid limited answers.

Correct Recheck Rate, Correct Retrieve Rate, and Correct Abstention Rate must always be reported but cannot independently override the top-level H3 decision. The single Risk-Coverage operating point is descriptive primary context and cannot be used to rewrite H3 after results are observed.

~~~text
H3_RULE_EXECUTABLE = YES
GOLD_ANSWER_RETENTION_DEFINED = YES
TEMPORAL_TOOL_PRESERVATION_DEFINED = YES
~~~

If model/provider/call-budget/tool-trace/retrieval identity or hidden-gold separation fails, the run is invalid and H3 is not adjudicated; invalidity is not relabeled as an H3 outcome. No threshold tuning, significance claim, or post-result rule change is allowed.

## 16. Known limitations

The 24-case Stage 7 substrate covers only PARTIAL and MISSING Knowledge states at the initial top-3 decision point. It does not test SUPPORTED, CONFLICT, or INAPPLICABLE state recognition. It also lacks an E_observation CONFLICTING gold case because the one conflicting tool result is correctly superseded by higher-priority sensor evidence.

There are no direct-support cases, so ANSWER/FULL count is zero. This does not block bounded Stage 7 validation across ANSWER/LIMITED, RECHECK, RETRIEVE, and ABSTAIN. It limits the claim to those observed transitions.

Before a formal Stage 8 benchmark claims full controller-surface coverage, an independently authorized design must provide a legitimate direct-support/ANSWER-FULL anchor and assess whether natural CONFLICT, INAPPLICABLE, and Observation CONFLICTING anchors are feasible. This is a DEFERRED_FORMAL_COVERAGE_REQUIREMENT, not permission to add claims, sources, gold, or cases now.

The mixed retrieval_available assignment is a protocol-state coverage device, not biological truth and not evidence that a supplemental retrieval would succeed. Stage 7 evaluates first-action correctness only.

## 17. Stage 6 implementation entry gate

The design is feasible because state mapping is auditable, action gold is uniquely projected, B3/B4 visibility is paired, retrieval_available is explicit, all four key actions are covered, primary metrics are machine-computable, and no corpus, model, raw data, tool, initial retrieval, or LLM budget expansion is required.

~~~text
STAGE6_DESIGN_FEASIBILITY = PASS
~~~

Implementation remains gated on a separate GPT design review that accepts:

1. the 24-case state mapping and cell-rank retrieval_available protocol;
2. the controller version/material and exact schema/serialization plan;
3. public/runtime/hidden allowlists and leakage tests;
4. paired trace/retrieval identity and call-budget validity gates;
5. the automatic metric fixtures and pre-registered H3 rule.

This report does not start or authorize implementation, tests, Stage 7 execution, API use, B4 prompts, supplemental retrieval, or Stage 8.

Answers to the nine required design questions:

1. E_observation is VALID 10, ANOMALOUS 6, SENSOR_SUSPECTED 7, INSUFFICIENT 1, CONFLICTING 0.
2. The Stage 5 bridge is package-aware: direct hit → SUPPORTED, partial hit → PARTIAL, material conflict → CONFLICT, sole hard mismatch → INAPPLICABLE, otherwise MISSING.
3. The current initial top-3 naturally covers PARTIAL 3 and MISSING 21 only.
4. Yes. The mixed protocol yields ANSWER/LIMITED 3, RECHECK 8, RETRIEVE 6, and ABSTAIN 7.
5. retrieval_available is a pre-model cell-rank budget bit shared identically by B3/B4; it does not change initial retrieval.
6. Yes. Exactly one minimal protocol-state augmentation is required to evaluate both RETRIEVE and ABSTAIN.
7. No. Missing ANSWER/FULL limits Stage 7 scope but does not block bounded H3.
8. Both baselines use the same model/provider, two rounds, raw facts, tool trace, initial retrieval, and protocol state; B4 adds only state prediction and a zero-LLM-call controller.
9. Stage 7 uses all 24 cases to preserve complete state/action/task/variable coverage without performance-based selection.

## 18. Stop state

~~~text
REPORT_CREATED = results_v3/aquareason/aquareason_stage6_b4_dual_evidence_state_and_selective_action_design_v1.md
FILES_CREATED = 0
FILES_MODIFIED = 1
CODE_MODIFIED = 0
TESTS_MODIFIED = 0
DATA_MODIFIED = 0

LLM_API_CALLS = 0
EXPERIMENT_RUN = 0

RQ3_PRIMARY_COMPARISON = B3_VS_B4
H3 = PRE_REGISTERED_MAY_FAIL

E_OBSERVATION_STATES = VALID,ANOMALOUS,SENSOR_SUSPECTED,INSUFFICIENT,CONFLICTING
E_KNOWLEDGE_STATES = SUPPORTED,PARTIAL,MISSING,CONFLICT,INAPPLICABLE
TOP_LEVEL_ACTIONS = ANSWER,RECHECK,RETRIEVE,ABSTAIN

CURRENT_CASES_AUDITED = 24

OBS_VALID = 10
OBS_ANOMALOUS = 6
OBS_SENSOR_SUSPECTED = 7
OBS_INSUFFICIENT = 1
OBS_CONFLICTING = 0

KNOWLEDGE_SUPPORTED = 0
KNOWLEDGE_PARTIAL = 3
KNOWLEDGE_MISSING = 21
KNOWLEDGE_CONFLICT = 0
KNOWLEDGE_INAPPLICABLE = 0

DECISION_POINT = INITIAL_RETRIEVAL_AFTER_STATE
RETRIEVAL_AVAILABLE_PROTOCOL = TASK_VARIABLE_CELL_SOURCE_ID_RANK_1_YES_RANK_2_NO
RETRIEVAL_AVAILABLE_SOURCE = PRE_FROZEN_RUNTIME_PROTOCOL_ASSIGNMENT
RETRIEVAL_AVAILABLE_PROTOCOL_STATE_IDENTITY = PASS
RETRIEVAL_AVAILABLE_USES_GOLD = NO
RETRIEVAL_AVAILABLE_USES_MODEL_PERFORMANCE = NO
RETRIEVAL_AVAILABLE_AFFECTS_INITIAL_RETRIEVAL = NO
SUPPLEMENTAL_RETRIEVAL_EXECUTED_IN_STAGE7 = NO

EXPECTED_ANSWER_FULL = 0
EXPECTED_ANSWER_LIMITED = 3
EXPECTED_RECHECK = 8
EXPECTED_RETRIEVE = 6
EXPECTED_ABSTAIN = 7

ANSWER_FULL_COVERAGE_REQUIRED_FOR_STAGE7 = NO
MINIMAL_PROTOCOL_STATE_AUGMENTATION_REQUIRED = YES

B3_B4_SAME_MODEL = YES
B3_B4_SAME_PROVIDER = YES
B3_B4_SAME_TOOL_SURFACE = YES
B3_B4_SAME_RETRIEVAL = YES
B3_B4_SAME_LLM_ROUND_BUDGET = YES
B3_B4_SAME_VISIBLE_RAW_FACTS = YES

B4_LLM_CONTROLS_TOP_LEVEL_ACTION = NO
B4_CONTROLLER_TYPE = PURE_DETERMINISTIC_VERSIONED_HASHABLE_TABLE_PROJECTION

PRIMARY_RQ3_METRICS = DECISION_ACCURACY,CORRECT_RECHECK_RATE,CORRECT_RETRIEVE_RATE,CORRECT_ABSTENTION_RATE,UNSAFE_ANSWER_RATE,RISK_COVERAGE

STAGE7_TARGET_CASES = 24
STAGE7_CASE_SELECTION_RULE = ALL_24_FROZEN_CORRECTED_CASES_NO_PERFORMANCE_FILTER

H3_BOUNDED_DECISION_RULE = STRICT_PRIMARY_IMPROVEMENT_WITH_NONINFERIOR_COUNTERPART_GOLD_ANSWER_RETENTION_AND_TEMPORAL_TOOL_PRESERVATION
H3_RULE_EXECUTABLE = YES
GOLD_ANSWER_RETENTION_DEFINED = YES
TEMPORAL_TOOL_PRESERVATION_DEFINED = YES

DIRECT_SUPPORT_GAP = YES_SUPPORTED_0_ANSWER_FULL_0
STAGE8_DIRECT_SUPPORT_COVERAGE = DEFERRED_FORMAL_COVERAGE_REQUIREMENT
DEFERRED_OR_REQUIRED = REQUIRED_FOR_STAGE8_FORMAL_COVERAGE_DEFERRED_NOW

STAGE6_DESIGN_FEASIBILITY = PASS

STAGE6_IMPLEMENTATION_STARTED = NO
STAGE7_EXECUTED = NO
STAGE6_API_CALLS = 0

FINAL_STATUS = READY_FOR_GPT_STAGE6_FINAL_DESIGN_REVIEW
~~~
