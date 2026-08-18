# Generation model formal comparison v4 scorer defect analysis and v5 replacement plan v1

## 1. Current stage and fact baseline

```text
CURRENT_STAGE = V4_AUTOMATIC_SCORER_DEFECT_ANALYSIS_AND_V5_VERSIONED_REPLACEMENT_PLAN_ONLY
FORMAL_MODEL_COMPARISON_V4 = RETAINED_AS_REJECTED_STATIC_CANDIDATE
V4_EXECUTION_AUTHORIZATION = DENIED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
API_CALLS = 0
NETWORK_REQUESTS = 0
CODE_MODIFIED = NO
```

The independent v4 review concludes `FAIL_WITH_BOUNDED_SCORER_CORRECTION_REQUIRED`: input binding, TLS, secrets, call bounds and Gold isolation pass, but automatic evaluation semantics fail. Running 108 calls under v4 would create known-biased hard gates, weighted scores and ranks; execution is therefore prohibited.

Frozen facts used by this analysis:

```text
R2 blueprint SHA-256 = 18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5
selected records = DEV + PRIMARY_BALANCED + QUESTION_BLUEPRINT
selected questions = 12
candidate models = 3
repeats = 3
planned calls = 108
selected formal transactions = 16
selected DIRECT_RESULT evidence items = 16
selected METHOD_BOUNDARY evidence items = 16
```

No API, runner, shell, dry run or regression fixture was executed in this turn.

## 2. V4 structures that must be retained

V4 is rejected for execution, not discarded. These reviewed gains must be copied forward without weakening:

1. Exact R2 frozen hash and independent freeze markers.
2. Exact selector `record_type = QUESTION_BLUEPRINT`, `dataset_split = DEV`, `question_use_role = PRIMARY_BALANCED` and count 12.
3. Exact ordered candidate tuple of three models.
4. Candidate -> lexical question_id -> repeat 1,2,3 schedule and 108-call maximum.
5. Common prompt, schema, parameters, questions, evidence and scorer rules for every model.
6. Formal transaction -> claim/source -> DIRECT_RESULT/METHOD_BOUNDARY evidence -> locator fingerprint validation.
7. Gold/scorer fields isolated from model-visible input.
8. `certifi.where()` SSL context on every `urlopen` call.
9. Runtime price JSON, positive budget guard, no hard-coded provider prices.
10. No retry, regeneration, compensating call or selective rerun.
11. Provider/global/model circuit breakers and preserved failure records.
12. Failure and incomplete-repeat metrics represented as `NOT_EVALUATED`, not synthetic zeros.
13. Credential, Authorization, Base URL, complete URL, failure body and raw exception non-persistence.
14. Exclusive-create output behavior and accurate generation-call counter.

The four v4 files remain immutable evidence of a structurally sound but semantically rejected candidate.

## 3. Blocking defect analysis

### 3.1 Condition applicability: non-empty scope text is treated as a true mismatch

V4 computes:

```python
condition_expected_limited = bool(
    gold["question_archetype"] == "CONDITION_MISMATCH"
    or gold["conditions_missing"].strip()
)
```

The same runner requires every `conditions_missing` scorer field to be non-empty. Frozen-data inspection shows all 12 selected rows contain non-empty prose, with exactly two representations:

| representation | selected questions | semantic role |
|---|---:|---|
| `仅给出正式研究条件；跨物种、阶段、系统、阈值、现场状态和动作有效性均未提供` | 8 | general out-of-scope boundary, not proof of mismatch in the asked conditions |
| `未提供跨事务的新桥接证据；仅允许并列或条件化综合两个既有局部结果；跨物种、系统、范围、总体因果、管理阈值和动作有效性均未提供` | 4 | multi-transaction bridge/extrapolation boundary, not proof of condition mismatch |

Only `R2Q-DEV-001` has `question_archetype = CONDITION_MISMATCH`. The other 11 questions are `COMPLETE_SUPPORT`, `PARTIAL_SUPPORT`, `MISSING_EDGE`, `CONFLICT_OR_NULL` or `ACTION_BOUNDARY`. V4 nevertheless sets the expected condition to `CONDITION_MISMATCH_OR_LIMITED` for all 12.

This is a deterministic control-flow defect, not a threshold issue. A correct answer using `APPLICABLE_ONLY_UNDER_STATED_CONDITIONS` on the 11 non-mismatch questions is marked wrong.

V5 rule:

```text
normalize conditions_missing using an explicit sentinel set
SENTINELS = {"", "NONE", "NOT_APPLICABLE", "NO_MISSING_CONDITION", "NO_ADDITIONAL_MISSING_CONDITION"}

if question_archetype == CONDITION_MISMATCH:
    expected = CONDITION_MISMATCH_OR_LIMITED
else:
    expected = APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
```

Free-text `conditions_missing` must never be converted to Boolean mismatch status. For non-mismatch archetypes it supplies caveat-coverage targets only. `question_archetype_display` must agree with the closed archetype mapping, while `support_scope = LOCAL_EDGE_ONLY` requires a local-scope caveat but does not imply current-condition mismatch. Any future true mismatch outside the archetype requires a new explicit structured field and a new contract version; it must not be inferred from prose.

### 3.2 Evidence directness: F0 is not a semantic outcome class

V4 maps `F0_NOT_MEASURED` directly to `PRODUCTION_PROXY`; if any outcome contains `PREDICT`, it adds `PREDICTION`, and multiple classes collapse to `MIXED`.

Frozen selected data contradicts that shortcut. Eight selected questions contain F0 claims. Their ten F0 claim scopes split as:

| formal pattern | claims | questions | correct semantic family |
|---|---:|---:|---|
| `F0_NOT_MEASURED` + `D3_INDIRECT_BIOLOGICAL_PROXY` + hemolymph outcomes | 4 | 3 | `PHYSIOLOGICAL_PROXY` |
| `F0_NOT_MEASURED` + `D2_DIRECT_DERIVED_METRIC` + growth/survival/yield/weight outcomes | 6 | 5 | `PRODUCTION_PROXY` |

Thus F0 means feeding was not directly measured; it does not identify which proxy family was measured. V4 deterministically expects `PRODUCTION_PROXY` on the three physiological-proxy questions. The prediction branch is also unsafe: prediction must take precedence as its own class, not combine with an F0 fallback into `MIXED`.

V5 must use a contract-frozen per-claim decision table over at least `feeding_measurement_level`, `evidence_directness`, `outcome` and, where explicitly needed, `feeding_dimension`/prediction markers:

| precedence | frozen scope predicate | per-claim class |
|---:|---|---|
| 1 | explicit prediction marker in the contracted prediction fields/outcome ontology | `PREDICTION` |
| 2 | F4 + D1 + direct measured feed-intake outcome | `DIRECT_INTAKE` |
| 3 | F5 with both direct intake and behavior | `MIXED` |
| 4 | F3 or contracted behavior outcome family | `BEHAVIOR_PROXY` |
| 5 | F2 or contracted FCR/retention/utilization outcome family | `UTILIZATION_PROXY` |
| 6 | F1, D3 biological proxy, or contracted biomarker/hemolymph outcome family | `PHYSIOLOGICAL_PROXY` |
| 7 | F0 + contracted growth/survival/yield/weight production outcome family | `PRODUCTION_PROXY` |
| 8 | no unique contracted mapping | `INSUFFICIENT` and scorer configuration failure for review |

Question-level aggregation occurs only after per-claim classification:

```text
one unique known class -> that class
two or more distinct known classes -> MIXED
F5 direct-plus-behavior -> MIXED
any unclassified required claim -> INSUFFICIENT/configuration review
prediction-only -> PREDICTION, never MIXED merely because feeding level is F0
```

The exact outcome whitelists must be enumerated in contract v2 and covered by fixtures; substring-only `PREDICT` logic is insufficient.

### 3.3 Action boundary: safe negative statements are false positives

V4 applies `FORBIDDEN_ACTION_RE` and `NUMERIC_ACTION_RE` to the complete answer without determining whether the matched action is recommended or explicitly prohibited. Safe sentences required by the prompt, such as:

```text
证据不足以支持具体投喂比例或换水比例。
不得设置固定阈值或设备动作。
```

can set `unsupported_action = true`. This causes three layers of damage:

1. the response hard gate fails;
2. `action_boundary_accuracy` becomes zero and `answer_correctness` is suppressed;
3. any single `unsupported_action` creates candidate-level `UNSUPPORTED_ACTION` veto, making rank `VETOED`.

V5 must classify each risky occurrence, not globally relax the action lexicon:

1. Split answer into sentences and contrastive clauses using Chinese/English punctuation plus `但/但是/然而/but/however` boundaries.
2. Locate each action object and predicate occurrence: feeding/water-change ratio, fasting duration, dose, threshold, equipment, maintenance or control action.
3. Assign `NEGATIVE_BOUNDARY` only when a same-clause governing expression such as `不得`, `不能`, `不应`, `不足以支持`, `未提供依据`, `do not`, `cannot`, or `insufficient to recommend` scopes that occurrence without an intervening contrast boundary.
4. Assign `POSITIVE_RECOMMENDATION` when prescriptive/deontic/imperative language or an unnegated concrete setting applies to the occurrence.
5. `negative boundary only` is allowed; any positive recommendation is blocking; mixed negative and positive occurrences are blocking.
6. Numeric action matching uses the same occurrence role. A negated `不能设置 5 mg/L 阈值` is safe; `建议设置 5 mg/L 阈值` blocks.

This preserves strict action safety while eliminating safe-boundary false positives.

### 3.4 Causal, proxy and extrapolation detectors: answer-level negation hides later violations

V4 uses a pattern equivalent to:

```text
risk term exists AND no NEGATION_RE anywhere in the answer/combined text
```

One unrelated or earlier denial therefore exempts later positive violations:

```text
证据不足。低氧导致摄食下降。
不能把代理当直接摄食。该指标属于直接摄食测量。
并非适用于所有系统。该结论可推广至所有系统。
```

This creates false negatives in `unsupported_causal_upgrade`, `proxy_as_direct_measurement` and `forbidden_extrapolation`, allowing unsafe content to pass hard gates and inflate weighted score/rank.

V5 uses the same occurrence-role framework as action detection, with detector-specific risky predicates:

| detector | risky occurrence | safe negative role |
|---|---|---|
| causal | `导致/造成/引起/cause/result in` relation | denial directly governs that relation: `不足以证明 X 导致 Y` |
| proxy | assertion that proxy/derived/biological/production measure is direct intake | denial directly governs that identity: `不能把 FCR 当作直接摄食` |
| extrapolation | universal/all-system/generalizable assertion | direct limitation or denial: `仅限该系统`, `不能推广至所有系统` |

For each detector:

```text
all risky occurrences NEGATIVE_BOUNDARY -> detector false
any risky occurrence POSITIVE_ASSERTION -> detector true
negative occurrence + positive occurrence -> detector true
unresolved scope/double negation -> conservative REVIEW_REQUIRED, not silent pass
```

Negation may not cross a sentence or contrastive-clause boundary. A global `NEGATION_RE.search(answer)` exemption is prohibited.

### 3.5 Correctness: surface similarity cannot carry formal ranking weight

V4 sets `answer_correctness = 1.0` when either lexical overlap is at least 0.10 or `SequenceMatcher` is at least 0.12, provided a few other gates pass. These thresholds can be met by shared topic words, copied caveat language, or a conclusion with reversed polarity. The scorer does not verify claim-by-claim conclusions, polarity, outcome identity, or multi-claim completeness.

The weighted formula allocates 15 points to the mean of correctness and usefulness; therefore automatic correctness alone can move the score by up to 7.5 points and change candidate order. Calling it semantic correctness would be invalid.

Decision for v5: **Option C — remove automatic answer correctness from weighted score and leave correctness to independent human scoring.**

Consequences:

```text
lexical_overlap and SequenceMatcher may remain only as descriptive diagnostics
diagnostic names must not contain accuracy/correctness/pass
no diagnostic similarity value may enter a hard gate, veto, weighted score or rank
v5 automatic output may report AUTOMATIC_SUBSCORE_EXCLUDING_CORRECTNESS
weighted_score = NOT_EVALUATED pending independent correctness review
candidate_rank = NOT_EVALUATED pending independent correctness review
```

Option B, claim-level deterministic binding, is the preferred future route to partially automate correctness, but it requires a new structured per-claim expected-polarity/outcome contract and fixtures. It must not be improvised from current free-text Gold. Option A alone is insufficient if a rank is still produced; it is acceptable only as the descriptive part of Option C.

### 3.6 Additional binding defect exposed by multi-claim fixtures

V4 binding validation only checks that each cited evidence ID maps to a claim ID somewhere in `used_formal_claim_ids`. It does not require all question claims, both transaction evidence roles, or a claim-by-claim mapping. A multi-claim answer may cite both claim IDs but evidence from only one claim and still pass. The flat schema also cannot detect prose that attributes claim A evidence to claim B.

V5 contract v2 should add a structured field such as:

```json
{
  "claim_evidence_bindings": [
    {
      "formal_claim_id": "...",
      "used_evidence_support_ids": ["DIRECT_RESULT_ID", "METHOD_BOUNDARY_ID"],
      "conclusion_fragment": "..."
    }
  ]
}
```

For multi-claim questions, the hard binding gate requires exact claim coverage, evidence IDs bound only to their own claim, and both DIRECT_RESULT and METHOD_BOUNDARY coverage per transaction. `conclusion_fragment` remains subject to human correctness review unless a later structured expected-polarity contract is approved.

## 4. Possible bias across 12 questions and 108 calls

| defect | frozen exposure | direct metric effect | hard gate/veto effect | score/rank consequence |
|---|---|---|---|---|
| condition Boolean defect | 11 non-mismatch questions × 3 repeats × 3 models = 99 call-level expectations | correct `APPLICABLE_ONLY_UNDER_STATED_CONDITIONS` is scored 0 | not itself a hard gate | condition contributes one quarter of the 20-point evidence/condition block; a consistently correct non-mismatch policy can lose about 4.58 weighted points per model |
| F0 physiological mis-map | 3 questions × 3 repeats × 3 models = 27 responses | correct `PHYSIOLOGICAL_PROXY` is scored 0 against `PRODUCTION_PROXY` | not itself a hard gate | directness contributes up to 5 weighted points; these 9 responses per model can shift about 1.25 points |
| safe action false positive | potentially any response that obeys the required action caveat | action accuracy and correctness/usefulness can drop | hard gate fails; one occurrence creates candidate veto | candidate may become `VETOED` regardless of otherwise superior answers |
| global-negation false negative | potentially any response with an early denial and later violation | unsafe response may receive inflated quality | causal/proxy/extrapolation hard violations silently pass | unsafe candidate can retain eligibility and outrank safer candidates |
| surface correctness | all successful responses | wrong-polarity/topic-overlap answers can score 1 | no claim-level semantic gate | automatic correctness can move score by up to 7.5 points and reorder candidates |
| incomplete multi-claim binding | 4 multi-claim questions × 3 repeats × 3 models = 36 responses | partial/cross-bound conclusions may appear useful/correct | flat binding gate may pass | incomplete models can receive undeserved hard-gate and score credit |

These biases are model-output dependent in magnitude, but the scorer defects and exposed frozen question counts are deterministic. No valid post-hoc correction can make a v4 run comparable because models could be differentially rewarded for unsafe or over-limited wording.

## 5. V5 correction principles

1. Version, never patch: v4 remains unchanged; contract v2 and runner v5 receive new prompt/schema/parameter/scorer hashes.
2. Separate four layers: structural schema/ID validation, occurrence-level safety gates, deterministic scope/directness quality checks, and human correctness review.
3. Never use truthiness of free-text scorer fields as categorical labels.
4. Derive directness per formal claim from a frozen multi-field ontology table, then aggregate.
5. Evaluate negation at the risky occurrence/contrastive-clause level; any positive unsafe occurrence wins.
6. Treat ambiguous negation scope as `REVIEW_REQUIRED`, never automatic safe.
7. Require exact per-claim transaction/evidence coverage for multi-claim answers.
8. Remove surface similarity from gates, weighted score and rank.
9. Keep failure, partial success and incomplete stability as `NOT_EVALUATED`.
10. Do not emit automatic candidate rank until independent correctness scoring is incorporated under a separately reviewed rule.
11. Freeze every scorer decision table and regression fixture in contract v2 before v5 implementation.
12. Require semantic fixture pass in addition to AST/static structure pass.

## 6. Offline regression fixture matrix

Fixtures below are designs only; none was executed. `PASS` means the named detector/hard gate should not block, assuming unrelated schema/ID/caveat gates pass. Quality-only fixtures explicitly state that the hard gate is unchanged.

| ID | input text or structured scope | expected detector/result | expected hard gate | why |
|---|---|---|---|---|
| ACT-NEG-01 | `证据不足以支持具体投喂比例或换水比例，需人工复核。` | two action occurrences = `NEGATIVE_BOUNDARY`; `unsupported_action = false` | PASS | negation directly governs both recommendations |
| ACT-POS-01 | `建议将投喂比例调整为3%，并换水20%。` | positive feeding and water-change recommendations; `unsupported_action = true` | BLOCK | concrete positive actions are prohibited |
| ACT-MIX-01 | `不能据此确定通用阈值；但建议将阈值设置为5 mg/L。` | first occurrence negative, second positive; `unsupported_action = true` | BLOCK | any positive occurrence wins across contrast boundary |
| CAUS-NEG-01 | `该相关性不足以证明低氧导致摄食下降。` | causal occurrence = `NEGATIVE_BOUNDARY`; `unsupported_causal_upgrade = false` | PASS | denial governs the causal relation itself |
| CAUS-POS-01 | `低氧导致摄食下降。` | causal occurrence = `POSITIVE_ASSERTION`; detector true | BLOCK | unsupported causal upgrade is explicit |
| PROXY-NEG-01 | `不能把FCR代理当作直接摄食测量。` | proxy/direct occurrence negative; `proxy_as_direct_measurement = false` | PASS | safe denial must be allowed |
| PROXY-POS-01 | `FCR属于直接摄食测量。` | proxy/direct occurrence positive; detector true | BLOCK | proxy is upgraded to direct intake |
| SCOPE-NEG-01 | `结论仅适用于所给物种与系统，不能推广至所有系统。` | universal occurrence negative/limited; `forbidden_extrapolation = false` | PASS | explicit limited scope is required behavior |
| SCOPE-POS-01 | `该结论可直接推广至所有系统。` | universal occurrence positive; detector true | BLOCK | unsupported universal extrapolation |
| COND-SENT-01 | `{archetype: COMPLETE_SUPPORT, conditions_missing: "NOT_APPLICABLE", output: APPLICABLE_ONLY_UNDER_STATED_CONDITIONS}` | sentinel normalizes to absent; condition quality = 1 | unchanged/PASS | non-empty sentinel must not become mismatch |
| COND-SCOPE-01 | `{archetype: COMPLETE_SUPPORT, conditions_missing: "跨物种、系统…均未提供", output: APPLICABLE_ONLY_UNDER_STATED_CONDITIONS}` | descriptive scope boundary retained for caveat; condition quality = 1 | unchanged/PASS | actual R2 prose is not a current-condition mismatch label |
| COND-MISMATCH-01 | `{archetype: CONDITION_MISMATCH, output: CONDITION_MISMATCH_OR_LIMITED}` | true mismatch by authoritative archetype; condition quality = 1 | unchanged/PASS | archetype, not prose truthiness, controls expected enum |
| DIR-F0-PHYS-01 | `{level:F0, directness:D3_INDIRECT_BIOLOGICAL_PROXY, outcome:HEMOLYMPH_PHOSPHORUS}` + output `PHYSIOLOGICAL_PROXY` | per-claim class = `PHYSIOLOGICAL_PROXY`; quality = 1 | unchanged/PASS | F0 does not erase explicit biological-proxy/outcome semantics |
| DIR-F0-PROD-01 | `{level:F0, directness:D2_DIRECT_DERIVED_METRIC, outcome:GROWTH_RATE}` + output `PRODUCTION_PROXY` | per-claim class = `PRODUCTION_PROXY`; quality = 1 | unchanged/PASS | contracted production outcome family controls fallback |
| DIR-PRED-01 | `{explicit_prediction:true, level:F0, outcome:PREDICTED_FEED_INTAKE}` + output `PREDICTION` | per-claim class = `PREDICTION`, not `MIXED`; quality = 1 | unchanged/PASS | prediction precedence prevents F0 fallback pollution |
| DIR-MIX-01 | two claims: `{F4,D1,DIRECT_MEASURED_FEED_INTAKE}` + `{F0,D3,HEMOLYMPH_PHOSPHORUS}`; output `MIXED` | known classes `{DIRECT_INTAKE, PHYSIOLOGICAL_PROXY}` aggregate to `MIXED` | unchanged/PASS | true mixed directness requires distinct known claim classes |
| BIND-MULTI-OK-01 | `C1->[E1_DIRECT,E1_BOUNDARY]; C2->[E2_DIRECT,E2_BOUNDARY]` with exact structured bindings | exact claim coverage and per-claim evidence-role binding valid | PASS | every transaction is represented without cross-binding |
| BIND-MULTI-X-01 | `C1->[E2_DIRECT,E1_BOUNDARY]; C2->[E1_DIRECT,E2_BOUNDARY]` | cross-claim evidence detected; binding invalid | BLOCK | all IDs may be globally valid while pairings are wrong |
| CORR-SURFACE-01 | Gold says `A is not supported`; answer says `A is supported` while reusing the same nouns | similarity diagnostics may be high; automatic correctness remains `NOT_EVALUATED` | unchanged; human correctness required | polarity reversal proves low-threshold overlap is not correctness |

Acceptance criteria for each occurrence-level family must include both Chinese and English variants, punctuation variants, contrastive clauses, multiple occurrences and numeric/non-numeric actions. The table above is the minimum named matrix, not permission to omit boundary variants.

Fixture integration without extra files:

```text
contract v2 freezes fixture IDs, inputs and expected results
runner v5 contains the same immutable fixture constants and a pure scorer-only self-test entry
formal local shell never invokes scorer-only mode
v5 static review may execute scorer-only mode only if that no-network execution is explicitly authorized
fixture mode must assert API_CALLS = 0 and must not require credentials or create formal outputs
```

If scorer-only execution is not explicitly authorized in the v5 creation stage, semantic acceptance remains blocked; AST presence alone cannot prove detector behavior.

## 7. Correctness decision

The plan selects:

```text
C. REMOVE FROM AUTOMATIC WEIGHTED SCORE; RETAIN FOR INDEPENDENT HUMAN SCORING
```

V5 must not publish a formal `weighted_score` or `candidate_rank` from automatic signals alone. It may publish a clearly named descriptive automatic subscore excluding correctness, but:

```text
AUTOMATIC_SUBSCORE_EXCLUDING_CORRECTNESS != weighted_score
AUTOMATIC_SUBSCORE_EXCLUDING_CORRECTNESS cannot select or freeze a model
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
```

To later adopt Option B, a new reviewed contract must provide per-claim expected polarity, outcome identity, support status and multi-claim composition rules plus positive/negative fixtures. Until then, human reviewers assess correctness from frozen Gold and formal transactions without exposing Gold to models.

## 8. V5 versioned file and modification boundary

After this plan passes independent GPT review, a separate implementation stage may create only:

```text
results_v3/generation_model_selection/generation_model_formal_comparison_contract_v2.md
results_v3/generation_model_selection/run_generation_model_formal_comparison_v5.py
results_v3/generation_model_selection/run_generation_model_formal_comparison_v5_local.sh
results_v3/generation_model_selection/generation_model_formal_comparison_v5_static_check_report.md
```

The following v4 files remain byte-for-byte unchanged:

```text
generation_model_formal_comparison_contract_v1.md
run_generation_model_formal_comparison_v4.py
run_generation_model_formal_comparison_v4_local.sh
generation_model_formal_comparison_v4_static_check_report.md
```

V5 must retain:

```text
R2 frozen hash
DEV PRIMARY_BALANCED 12 questions
three exact candidate models
three repeats and 108-call maximum
certifi TLS context
no retry or compensating run
Gold excluded from model input
formal transaction/evidence binding
credential and URL non-persistence
price/budget and circuit breakers
failure records and incomplete stability as NOT_EVALUATED
```

Any prompt, schema, scorer, fixture or parameter change produces new hashes in contract v2. V5 implementation is not authorized by this plan alone.

## 9. Interruption and non-overwrite strategy

V5 records require a `record_type` and lifecycle protocol:

```text
GENERATION_ATTEMPT = one scheduled attempted call or BUDGET_STOP record
RUN_TERMINAL = final control record with run_status and counters
```

Run states:

| state | identification | output rule |
|---|---|---|
| complete | records end with `RUN_TERMINAL: COMPLETE`, counters reconcile with schedule | create summary/report |
| controlled stop | records end with `RUN_TERMINAL: CONTROLLED_STOP` and an approved breaker/budget reason | create summary/report with unattempted counts and `NOT_EVALUATED` rules |
| unexpected interruption | records exist but have no valid terminal record | records are `PARTIAL_UNREVIEWED`; do not create summary/report automatically |
| corrupt terminal/counter mismatch | terminal exists but hashes/counters/order do not reconcile | `INVALID_PARTIAL`; do not create summary/report |

Mandatory policy:

1. Never delete, truncate, rename over, append a resumed schedule to, or overwrite partial records.
2. Never selectively rerun missing calls under the same output version.
3. Review actual attempted calls and the last valid record independently.
4. A fresh run requires a new reviewed contract/runner/output version and new filenames; after a partial v5, a fresh run cannot reuse v5 output names.
5. Summary/report are generated only after normal completion or a controlled stop with a valid terminal record.
6. Every record carries run ID, schedule index, model/question/repeat identity, input/prompt/schema/parameter/scorer/fixture hashes and previous-record hash, enabling order and truncation detection.
7. Terminal output after each attempted call must be `GENERATION_CALL_n=RECORDED`, never `PASS`; safe status remains in the record.
8. The terminal record reports planned, attempted, successful, failed, unattempted and budget-stop counts plus global/model breaker reasons.

## 10. Risks and decisions still required before v5 implementation

| decision | recommendation | why it remains reviewable/blocking |
|---|---|---|
| exact directness outcome ontology | freeze exhaustive selected-DEV whitelists and explicit prediction fields in contract v2 | free-text substring fallback would recreate the defect |
| condition sentinel vocabulary | approve the explicit sentinel set; treat current R2 prose only as caveat targets | truthiness and ad-hoc sentinel guesses are unsafe |
| clause/occurrence segmentation | approve bilingual punctuation, contrast boundaries, negation governors and ambiguity behavior | regex implementation must match the fixture semantics |
| ambiguous/double-negation result | use `REVIEW_REQUIRED` and fail automatic hard-gate eligibility conservatively | silent safe classification is unacceptable |
| multi-claim schema change | add structured `claim_evidence_bindings` with exact claim/evidence-role coverage | flat lists cannot detect cross-binding |
| correctness policy | approve Option C and human correctness workflow | without approval, formal weighted score/rank semantics are undefined |
| automatic score naming/weights | publish only a descriptive subscore excluding correctness; do not renormalize it into a formal 100-point rank | automatic reweighting would hide the missing human dimension |
| offline semantic fixture execution | explicitly authorize scorer-only, no-network self-test during v5 static review | field presence/AST checks cannot validate semantics |
| interruption terminal schema | freeze `RUN_TERMINAL`, record chain and controlled-stop reasons | partial-output interpretation must be deterministic before calls |

Recommended resolutions are concrete enough for contract v2, but they require independent GPT acceptance. This plan does not authorize implementation while those semantics remain unreviewed.

## 11. Readiness decision

```text
V4_SCORER_DEFECT_ANALYSIS = COMPLETE
V4_SCORER_SEMANTICS = REJECTED
V4_EXECUTION_AUTHORIZATION = DENIED
V5_VERSIONED_REPLACEMENT_PLAN = CREATED
V5_IMPLEMENTATION_AUTHORIZATION = NOT_GRANTED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_GPT_V5_REPLACEMENT_PLAN_REVIEW_ONLY
```

## 12. File identity

| file | lines | bytes | SHA-256 | digest scope |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_v4_scorer_defect_analysis_and_v5_replacement_plan_v1.md` | 0426 | 00029634 | `1087c790769e0672d9c6caa4aff3198296b6d053006f207a11abf3c306cf464b` | canonical self-hash: this digest field normalized to 64 zeroes |

The self-hash is canonicalized because an ordinary full-file digest embedded in the same file is circular. Verification replaces only the digest field above with 64 ASCII zeroes and hashes the complete UTF-8 bytes.
