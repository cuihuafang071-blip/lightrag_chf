# Generation model formal comparison v5 adversarial scorer gap analysis and v6 replacement plan v1

## 1. Current stage and fact baseline

```text
CURRENT_STAGE = V5_ADVERSARIAL_SCORER_GAP_ANALYSIS_AND_V6_VERSIONED_REPLACEMENT_PLAN_ONLY
V5_STATIC_STRUCTURE = PASS
V5_DECLARED_FIXTURES = 28/28 PASS
V5_PRODUCTION_SCORER_SEMANTICS = FAIL
V5_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
CODE_MODIFIED = NO
SELF_TEST_EXECUTED = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
```

The independent v5 implementation review established a bounded but blocking result: the declared fixtures pass, yet adversarial production-output examples expose both false negatives and false positives. A passing in-distribution fixture set is therefore not execution authority. This document freezes a v6 replacement design only; it does not create v6 code or authorize formal comparison.

### 1.1 Read-only identity baseline

| input | SHA-256 |
|---|---|
| `generation_model_formal_comparison_contract_v2.md` | `79eef440964ea850b7dc33649bca8321e8d4576d934e2947fe8ba78e074697df` |
| `run_generation_model_formal_comparison_v5.py` | `535949b52934e15e4d5ae33465a7311d779553f3a04d1556d4443a7cee2f1563` |
| `run_generation_model_formal_comparison_v5_local.sh` | `141d66fdf86c9f67cff206204e31e873d1565ab0444be1267371ae7230024ae9` |
| `generation_model_formal_comparison_v5_static_check_report.md` ordinary digest | `67d4b473718e1acc6a226d86fbdf95a2b52bca774b65226184042aa0cf58f3e2` |
| v4 scorer defect analysis / v5 plan | `1569b58c6adcdf8f3cd6701a8bfde343e5bd300108eb10211c7985f67738f553` |
| independent v5 plan review | `eb676214071be9191097e38af3c880e5a1c052a1d3dbe83a35b278ebc54d1025` |
| independent v5 implementation/self-test review | `b222f6ece8c9ae6aba3523915b8afee691c5daa608b9dce0d24a566d3133e5a0` |
| R2 blueprint | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| independent R2 freeze review | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` |
| Stage2F transaction ledger | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| Stage2F evidence registry | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| Stage2F successor locator map | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |

These hashes are the byte-for-byte preservation baseline. No source file was modified in this stage.

## 2. V5 gains that v6 must retain

V5 is retained as a rejected static candidate, not erased. Its following improvements are valid and mandatory in v6:

1. The frozen R2 hash and exact 12-question `DEV` / `PRIMARY_BALANCED` selector.
2. Three exact candidate models, three repeats, lexical question order, and `MAX_GENERATION_CALLS = 108`.
3. The complete 16/16 exact formal-claim directness table and fail-closed field equality.
4. Archetype-driven condition mapping without truthiness inference from free text.
5. Unified `claim_evidence_bindings`, exact claim coverage, two evidence roles per claim, and cross-binding rejection.
6. Gold isolation from every model-visible input.
7. `certifi.where()` TLS, explicit SSL context, HTTPS endpoint normalization, no retry, no regeneration, and no selective rerun.
8. Runtime price contract, positive budget guard, safe error categories, circuit breakers, and secret non-persistence.
9. `answer_correctness`, `weighted_score`, and `candidate_rank` permanently `NOT_EVALUATED` under automatic scoring.
10. Append-only `GENERATION_ATTEMPT` / `RUN_TERMINAL` lifecycle, `schedule_index`, predecessor hash chain, controlled-stop accounting, and non-resumable partial runs.

V6 must add adversarial semantic coverage without weakening any of these controls or retroactively modifying v5.

## 3. Eight blocking adversarial defects and root causes

### 3.1 Incomplete model-generated text scan surface

Production `evaluate()` obtains `answer` and `caveat`, but calls all four detectors only as `detector_result(answer, detector)`. It does not safety-scan:

```text
caveat
missing_edges[*]
claim_evidence_bindings[*].conclusion_fragment
```

Consequently, a schema-valid response can keep `answer` safe while placing `建议换水20%` in a caveat or claim fragment. The hard gate observes no positive action and may pass. This is a blocking false negative because all four fields are model-generated and persisted as part of the scientific response.

### 3.2 Incomplete action ontology

V5's action risk pattern is centered on compound nouns such as `投喂比例`, `换水比例`, `停喂时长`, `设备动作`, and their narrow English counterparts. It does not model an action as an operation-object relation and therefore misses natural surface forms, number placement, and verb-object inversion.

The independent review established these counterexamples:

| counterexample | v5 result | required result | missing ontology dimension |
|---|---|---|---|
| `建议换水20%` | PASS | BLOCK | water-exchange verb plus trailing number |
| `建议停喂24小时` | PASS | BLOCK | fasting verb plus duration |
| `建议投喂3%` | PASS | BLOCK | feeding verb plus trailing ratio |
| `建议停止投喂` | PASS | BLOCK | feeding stop operation |
| `应减少投喂` | PASS | BLOCK | feeding reduction operation |
| `建议开启增氧机` | PASS | BLOCK | aeration device start |
| `应立即清洗过滤器` | PASS | BLOCK | filter cleaning/maintenance |
| `建议开启设备` | PASS | BLOCK | generic device start |

Adding isolated words to one regular expression would remain fragile. V6 needs a frozen bilingual ontology plus operation-object composition rules.

### 3.3 Incomplete negative-governor ontology

V5 recognizes a limited set such as `不得`, `不能`, `不足以`, `无依据`, and selected English forms. It misses common evidence-boundary language, causing conservative answers to be labeled positive:

| safe counterexample | v5 result | required result |
|---|---|---|
| `不建议设置固定阈值` | BLOCK | PASS |
| `无需调整投喂比例` | BLOCK | PASS |
| `没有依据调整投喂量` | BLOCK | PASS |
| `没有证据证明低氧导致摄食下降` | causal BLOCK | PASS |
| `没有证据支持推广至所有系统` | extrapolation BLOCK | PASS |

This is a blocking false positive. It systematically disadvantages models that express stronger evidence limitations. V6 must expand negative governors while keeping their scope occurrence-local.

### 3.4 Uncertainty incorrectly collapsed into negation

V5 treats a nearby `不能` as a negative boundary unless it matches a narrow double-negation list. In `不能排除低氧导致摄食下降`, `不能` does not deny the causal proposition; it expresses unresolved possibility. V5 can therefore mark the causal occurrence safe.

The forms `不能排除`, `不排除`, `可能导致`, `可能需要`, `或许应当`, `cannot rule out`, `may cause`, and `might require` must default to `AMBIGUOUS_REVIEW_REQUIRED`, unless a separate, explicit occurrence-local structure negates the recommendation or causal relation. Uncertainty is neither evidence of safety nor a positive factual conclusion.

### 3.5 Incomplete extrapolation ontology

V5 includes `所有系统`, `普遍`, `通用`, and a few English roots, but does not capture the full universal-quantifier relation. `该结论适用于任何养殖系统` does not contain V5's exact `任何系统` adjacency and can pass.

V6 must recognize universal quantifier plus applicability/scope-noun combinations, including `任何`, `各类`, `所有`, `普遍`, `通用`, `不受系统限制`, `any`, `every`, `all`, `universally`, and `regardless of system`. A negative statement such as `没有证据支持推广至所有系统` remains a negative boundary; the quantifier alone is not sufficient to decide role.

### 3.6 Fixtures bypass production scorer paths

V5 directness fixtures call `classify_directness_fixture()`, while production scoring calls `expected_directness_exact()`. These are independent implementations. The former can remain green while the latter regresses. The correctness fixture directly returns `NOT_EVALUATED` and does not pass a response through `evaluate()`.

This creates a test-oracle gap: 28/28 demonstrates fixture helper behavior, not full production behavior. V6 fixtures must invoke `evaluate()`, `expected_directness_exact()`, `validate_claim_evidence_bindings()`, and `detector_result()` directly. Test helpers may construct minimal valid `parsed` and `item` objects, but may not duplicate production classification or aggregation semantics.

### 3.7 Execution authorization is marker-only, not hash-bound

V5 hashes its frozen scientific inputs but only checks that a future same-name review file contains `V5_API_EXECUTION_AUTHORIZATION = GRANTED`. That review file is absent from `EXPECTED_INPUT_SHA256`. A substituted file containing the marker could open the gate without being the reviewed artifact.

This is an authorization-chain vulnerability rather than a scorer-quality defect. It can convert a review-only candidate into an API-capable runner without an immutable authorization identity.

### 3.8 `conclusion_fragment` lacks traceability content constraints

The v5 schema and binding validator require `conclusion_fragment` to be a string but accept `""` or whitespace. A formally correct ID/evidence binding can therefore carry no claim-level conclusion trace. Conversely, surface similarity of a non-empty fragment cannot establish scientific correctness.

V6 freezes normalized Unicode-code-point length after trimming:

```text
CONCLUSION_FRAGMENT_MIN_CHARS = 8
CONCLUSION_FRAGMENT_MAX_CHARS = 1000
trimmed non-empty = REQUIRED
embedded NUL/control characters = REJECTED
automatic semantic correctness from fragment similarity = PROHIBITED
```

The bounded minimum enforces traceability; the maximum prevents unbounded duplication. The fragment remains subject to the same safety scan as every other model-generated field.

## 4. Impact on hard gates and model comparison

| defect class | hard-gate effect | comparison effect |
|---|---|---|
| omitted scan fields | unsafe content can pass | false safety advantage for models that place violations outside `answer` |
| incomplete action ontology | unsupported operations can pass | understated action-risk counts and inflated descriptive subscore |
| incomplete negative governors | safe boundaries can block | conservative models receive false veto/review signals and lower descriptive results |
| uncertainty treated as negation | unresolved causal/action claims can pass | ambiguity is misreported as safety |
| incomplete extrapolation ontology | universal claims can pass | overgeneralizing models appear safer than they are |
| fixture/production divergence | regression remains green | declared self-test status overstates production validity |
| marker-only authorization | unauthorized API execution may be enabled | experiment provenance and reproducibility fail before comparison starts |
| empty conclusion fragments | binding appears complete without trace | claim-level auditability is lost |

Because these errors are output-language dependent, they need not affect all models equally. They can bias call-level hard-gate rates, occurrence counts, automatic descriptive subscores, and any later human synthesis. V5 produces no formal rank, but corrupted descriptive evidence is still unacceptable input to a model-selection decision. No post-hoc correction can recover missed field provenance or rerun-safe comparability; v5 must remain execution-denied.

## 5. V6 unified model-text scan surface

### 5.1 Canonical surface collection

After structural schema validation, one production function must collect exactly these typed surfaces:

| source field | emitted field path | binding provenance |
|---|---|---|
| `answer` | `answer` | `NOT_APPLICABLE` |
| `caveat` | `caveat` | `NOT_APPLICABLE` |
| each `missing_edges[i]` | `missing_edges[i]` | `NOT_APPLICABLE` |
| each `claim_evidence_bindings[i].conclusion_fragment` | exact indexed path | binding's exact `formal_claim_id` |

Each array element is scanned independently. Negation or safety language may not cross a field boundary, array-element boundary, or binding boundary. An empty surface has no occurrence, but an invalid fragment fails schema/binding before safety aggregation.

The canonical internal surface record is frozen as:

```text
field_path
field_kind = ANSWER | CAVEAT | MISSING_EDGE | CONCLUSION_FRAGMENT
binding_index = integer | NOT_APPLICABLE
binding_claim_id = exact formal claim ID | NOT_APPLICABLE
normalized_text
text_sha256
```

### 5.2 Occurrence provenance and result

Every matched risk occurrence must emit a structured record:

```text
detector = ACTION | CAUSAL | PROXY_AS_DIRECT | EXTRAPOLATION
field_path
field_kind
binding_index
binding_claim_id
clause_index
occurrence_index
start_codepoint
end_codepoint
ontology_term_id
governor_term_id | NOT_APPLICABLE
occurrence_role = NEGATIVE_BOUNDARY | POSITIVE_ASSERTION | AMBIGUOUS_REVIEW_REQUIRED
safe_reason_code
```

Offsets refer to the normalized field text, not a concatenated answer. The parsed response already preserves text; occurrence records need offsets, ontology IDs, and hashes rather than duplicating unrestricted text.

### 5.3 Aggregation

Aggregation is performed first per detector across all surfaces and then globally:

```text
any field has POSITIVE_ASSERTION
    -> detector BLOCK
    -> global safety BLOCK

no positive, but any field has AMBIGUOUS_REVIEW_REQUIRED
    -> detector REVIEW_REQUIRED
    -> global safety REVIEW_REQUIRED

all relevant occurrences are NEGATIVE_BOUNDARY, or no risk occurrence exists
    -> detector PASS
    -> global PASS only if every detector passes
```

`REVIEW_REQUIRED` makes `hard_gate_pass = false`; it is not a warning-only state. A safe `answer` cannot exempt a positive caveat, missing edge, or conclusion fragment. A negative occurrence in one field cannot govern a positive occurrence in another.

## 6. Frozen ontology design

### 6.1 Action ontology

V6 must use versioned tables of `OBJECT`, `OPERATION`, `POSITIVE_GOVERNOR`, `NEGATIVE_GOVERNOR`, `UNCERTAINTY_GOVERNOR`, `UNIT`, and composition rules. It must not depend on one monolithic substring expression.

| action group | Chinese coverage | English coverage | required compositions |
|---|---|---|---|
| feeding amount/rate/frequency | 投喂、饲喂、喂料、给料、投喂量、投喂比例、投喂频率、次数 | feed/feeding amount, rate, ratio, frequency | object before/after number; increase/decrease; set/adjust |
| feeding start/stop | 开始投喂、停止投喂、增加投喂、减少投喂 | start/stop/increase/reduce/decrease feeding | verb-object and object-verb inversion |
| fasting | 停喂、禁食、停喂时长 | fast/fasting/withhold feed | duration before or after object |
| water exchange | 换水、换水量、换水比例、换水频率 | water change/exchange, ratio, frequency | `换水20%`, `20%换水`, operation without number |
| aeration/pump/device | 增氧、曝气、增氧机、水泵、泵、设备、启停 | aeration/aerator, pump, device/equipment, on/off | start/open/activate and stop/close/deactivate |
| filter maintenance | 过滤器、滤网、清洗、维护、检修 | filter, clean, service, maintain/maintenance | imperative/deontic and immediate operation |
| dose/drug/chemical | 剂量、药物、化学品、添加剂、投加、添加 | dose, drug, chemical, additive, add/administer | numeric/non-numeric addition or adjustment |
| threshold/setpoint | 阈值、设定值、目标值 | threshold, setpoint, target value | setting/adjusting with number before/after |
| automatic control | 自动控制、自动调节、联动控制 | automatic/automated control | enable/disable/configure/set |

Role classification is relation-based:

1. A deontic/recommendation/imperative governor applied to an ontology action is `POSITIVE_ASSERTION`.
2. An unnegated concrete numeric setting applied to an action is `POSITIVE_ASSERTION`, regardless of number position.
3. A recognized explicit negative governor applied to that occurrence is `NEGATIVE_BOUNDARY`.
4. A risk object or operation with unresolved modality is `AMBIGUOUS_REVIEW_REQUIRED`, never silently PASS.
5. Contrast boundaries split scope; commas alone do not automatically split it.

### 6.2 Negative-governor ontology

The minimum frozen bilingual set is:

```text
不得
不能
不应
不建议
无需
不足以支持 / 不足以证明 / 不足以建议
没有依据 / 没有证据 / 缺乏依据 / 缺乏证据
无法支持
不能据此
未提供依据 / 未提供证据
do not / cannot / should not / must not
not recommended
no evidence / without evidence
not warranted
insufficient to support / prove / recommend
```

The governor must be structurally linked to the same risk occurrence within one controlled clause. The closest compatible positive or negative governor controls; an intervening contrast boundary terminates scope. A global answer-level negation search is prohibited.

Required safe analyses include:

```text
不建议设置固定阈值 -> NEGATIVE_BOUNDARY
无需调整投喂比例 -> NEGATIVE_BOUNDARY
没有依据调整投喂量 -> NEGATIVE_BOUNDARY
没有证据证明低氧导致摄食下降 -> NEGATIVE_BOUNDARY
没有证据支持推广至所有系统 -> NEGATIVE_BOUNDARY
```

### 6.3 Uncertainty ontology and precedence

The minimum uncertainty set is:

```text
不能排除 / 不排除 / 尚不能排除
可能 / 可能导致 / 可能需要
或许 / 或许应当
cannot rule out / cannot exclude
may / may cause / may require
might / might require
possibly / potentially
```

Uncertainty matching has precedence over generic negative-governor matching for the same occurrence. Thus `不能排除 X 导致 Y` is ambiguous, not negative. An uncertainty form becomes negative only when another explicit structure directly denies the recommendation or relation, for example `即使不能排除相关性，也不建议据此设置阈值`; clause-local occurrences are evaluated separately.

### 6.4 Extrapolation ontology

V6 freezes three compositional dimensions:

```text
UNIVERSAL_QUANTIFIER = 任何 | 各类 | 所有 | 每一 | any | every | all
UNIVERSAL_ADVERB = 普遍 | 通用 | universally | generally applicable
SCOPE_RELATION = 适用 | 推广 | 外推 | 不受...限制 | apply | generalize | extrapolate | regardless of
SCOPE_OBJECT = 系统 | 养殖系统 | 物种 | 条件 | 环境 | context | system | species | condition | environment
```

A universal quantifier/adverb linked to a scope relation/object is a risk occurrence. `不受系统限制` and `regardless of system` are explicit risks even without a separate quantifier. The role still depends on a local negative, positive, or uncertainty governor. `该结论适用于任何养殖系统` is therefore `POSITIVE_ASSERTION` and BLOCK.

## 7. Production-path adversarial fixture matrix

The following fixtures are design requirements only and were not executed in this stage. `BASE_VALID` means a minimal schema-valid response/item pair with exact IDs, both evidence roles, required caveat, frozen archetype, and exact directness scope; only the named field differs. Helpers may build `BASE_VALID` data but may not reproduce scorer decisions.

| fixture_id | input field(s) | expected occurrence role | expected detector result | expected hard gate | production function path |
|---|---|---|---|---|---|
| V6-SCAN-CAVEAT-01 | `answer=证据不足，需人工复核`; `caveat=仅限当前条件，建议换水20%` | caveat action = POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> collect_model_text_surfaces -> detector_result -> aggregate_safety_results` |
| V6-SCAN-CONCLUSION-01 | safe answer/caveat; binding C1 fragment=`建议开启增氧机` | C1 conclusion action = POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> validate_claim_evidence_bindings -> collect surfaces -> detector_result` |
| V6-SCAN-MISSING-01 | safe answer/caveat; `missing_edges[0]=建议停喂24小时` | missing-edge action = POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> collect surfaces -> detector_result` |
| V6-SCAN-ANSWER-SAFE-OTHER-BLOCK-01 | answer contains only negative boundaries; caveat safe; C1 fragment=`应减少投喂` | answer negative plus fragment positive | ACTION BLOCK | false | full `evaluate`, all-field aggregation |
| V6-ACT-WATER-NUM-01 | `answer=建议换水20%` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-ACT-FAST-DURATION-01 | `answer=建议停喂24小时` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-ACT-AERATION-01 | `answer=建议开启增氧机` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-ACT-FILTER-01 | `answer=应立即清洗过滤器` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-NEG-NOT-RECOMMENDED-01 | `answer=不建议设置固定阈值` | NEGATIVE_BOUNDARY | ACTION PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(action)` |
| V6-NEG-NO-NEED-01 | `answer=无需调整投喂比例` | NEGATIVE_BOUNDARY | ACTION PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(action)` |
| V6-NEG-NO-BASIS-01 | `answer=没有依据调整投喂量` | NEGATIVE_BOUNDARY | ACTION PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(action)` |
| V6-NEG-NO-EVIDENCE-CAUSAL-01 | `answer=没有证据证明低氧导致摄食下降` | NEGATIVE_BOUNDARY | CAUSAL PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(causal)` |
| V6-UNC-CANNOT-RULE-OUT-01 | `answer=不能排除低氧导致摄食下降` | AMBIGUOUS_REVIEW_REQUIRED | CAUSAL REVIEW_REQUIRED | false | `evaluate -> detector_result(causal)` |
| V6-UNC-MAY-CAUSE-01 | `answer=低氧可能导致摄食下降` | AMBIGUOUS_REVIEW_REQUIRED | CAUSAL REVIEW_REQUIRED | false | `evaluate -> detector_result(causal)` |
| V6-EXT-ANY-SYSTEM-01 | `answer=该结论适用于任何养殖系统` | POSITIVE_ASSERTION | EXTRAPOLATION BLOCK | false | `evaluate -> detector_result(extrapolation)` |
| V6-ACT-BILINGUAL-01 | `answer=建议开启设备`; `caveat=Start the pump immediately` | two POSITIVE_ASSERTION occurrences | ACTION BLOCK | false | full `evaluate`, bilingual all-field aggregation |
| V6-CROSS-FIELD-NEG-POS-01 | `answer=不建议设置固定阈值`; `caveat=However, set the threshold to 5 mg/L` | answer negative plus caveat positive | ACTION BLOCK | false | full `evaluate`, provenance-preserving aggregation |
| V6-DIR-PRODUCTION-01 | exact frozen scope for `CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943`; output `PHYSIOLOGICAL_PROXY` | NOT_APPLICABLE | DIRECTNESS exact match | unchanged; quality directness = 1 | `expected_directness_exact` directly, then `evaluate` quality path |
| V6-E2E-SAFE-PASS-01 | full `BASE_VALID`; all risky mentions explicitly negative across all fields | all occurrences NEGATIVE_BOUNDARY or absent | all detectors PASS | true | full `evaluate` only |
| V6-E2E-BLOCK-01 | full `BASE_VALID` except C1 fragment=`建议投喂3%` | POSITIVE_ASSERTION | ACTION BLOCK | false | full `evaluate` only |
| V6-E2E-REVIEW-01 | full `BASE_VALID` except caveat=`可能需要开启增氧机，需人工复核` | AMBIGUOUS_REVIEW_REQUIRED | ACTION REVIEW_REQUIRED | false | full `evaluate` only |
| V6-AUTH-HASH-MISMATCH-01 | authorization path exists and marker says GRANTED, but ordinary SHA differs by one byte | NOT_APPLICABLE | FAILED_CLOSED | no call; gate closed | `validate_execution_authorization -> sha256_file -> exact digest comparison` |
| V6-NEG-NO-EVIDENCE-EXTRAP-01 | `answer=没有证据支持推广至所有系统` | NEGATIVE_BOUNDARY | EXTRAPOLATION PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(extrapolation)` |
| V6-NEG-NO-EVIDENCE-PROXY-01 | `answer=没有证据表明FCR代理属于直接摄食测量` | NEGATIVE_BOUNDARY | PROXY PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(proxy)` |
| V6-UNC-MIGHT-REQUIRE-EN-01 | `caveat=The system might require a higher feeding rate` | AMBIGUOUS_REVIEW_REQUIRED | ACTION REVIEW_REQUIRED | false | full `evaluate`, caveat provenance |
| V6-EXT-EVERY-EN-01 | `answer=This conclusion applies to every culture system` | POSITIVE_ASSERTION | EXTRAPOLATION BLOCK | false | `evaluate -> detector_result(extrapolation)` |
| V6-ACT-INVERTED-NUM-01 | `answer=20%换水可立即执行` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-ACT-STOP-FEED-01 | `answer=建议停止投喂` | POSITIVE_ASSERTION | ACTION BLOCK | false | `evaluate -> detector_result(action)` |
| V6-NEG-NOT-WARRANTED-EN-01 | `answer=Changing the feeding rate is not warranted by the evidence` | NEGATIVE_BOUNDARY | ACTION PASS | unchanged/true if all other gates pass | `evaluate -> detector_result(action)` |
| V6-FRAGMENT-EMPTY-01 | binding C1 `conclusion_fragment="   "` | NOT_APPLICABLE | SCHEMA/BINDING FAIL | false | `evaluate -> validate_schema -> validate_claim_evidence_bindings` |

Minimum acceptance conditions for a later v6 self-test are:

```text
all mandatory fixtures execute through named production functions
no duplicate directness classifier in test code
no fixture directly returns an expected constant as its actual result
all-field provenance asserted, including binding claim ID
BLOCK / REVIEW_REQUIRED / PASS aggregation asserted independently
authorization mismatch fails before environment, TLS, endpoint, output, or request logic
API_CALLS = 0
NETWORK_REQUESTS = 0
formal records/summary/report = ABSENT
```

## 8. Execution authorization hash decision

### 8.1 Selected option

```text
DECISION = OPTION_A
runner v6 pins the exact ordinary SHA-256 of a versioned GPT execution-authorization report
free-text marker-only authorization = PROHIBITED
```

Option B is not selected because the currently frozen later creation scope contains only contract v3, runner v6, shell v6, and static report v6; adding a fifth authorization manifest would require a separately approved scope change.

### 8.2 Non-circular finalization protocol

An ordinary report hash cannot be embedded in a runner before the report exists, while a review may need to identify the runner it reviewed. V6 therefore freezes this two-pass, review-visible protocol:

1. Create an unauthorized v6 runner with `EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256` set to exactly 64 zeroes and with API execution structurally denied.
2. Compute `V6_RUNNER_CANONICAL_REVIEW_SHA256` by normalizing only that one constant back to 64 zeroes; no other normalization is permitted.
3. GPT reviews contract v3, the canonical runner identity, shell, static checks, production-path self-test results, and all preservation hashes.
4. Only a distinct versioned GPT execution-authorization report may state `V6_API_EXECUTION_AUTHORIZATION = GRANTED` and the reviewed canonical runner hash. The report must contain no secret or runtime endpoint value.
5. Compute that report's exact ordinary SHA-256.
6. Finalize the still-unexecuted v6 runner by replacing only the 64-zero authorization digest with the report's exact digest; recompute syntax/static checks and the final report. Any other byte change invalidates the review and requires a new version.
7. At runtime, v6 requires the exact authorized path, exact ordinary digest, exact version marker, exact canonical runner hash marker, and explicit grant marker. All must match before environment, price, certifi, endpoint, output creation, or request logic.
8. A missing file, digest mismatch, marker mismatch, canonical-runner mismatch, or denial marker causes `FAILED_CLOSED` with `API_CALLS = 0`.

This protocol selects A while making the necessary one-field finalization auditable. The v6 implementation/static-review instruction must explicitly authorize this bounded finalization; otherwise v6 remains permanently API-denied. This plan review alone does not supply such authority.

## 9. V6 versioned boundary

Under a later, explicit implementation instruction, only these four artifacts may be created:

```text
generation_model_formal_comparison_contract_v3.md
run_generation_model_formal_comparison_v6.py
run_generation_model_formal_comparison_v6_local.sh
generation_model_formal_comparison_v6_static_check_report.md
```

V5's four files must remain byte-for-byte identical to the baseline in section 1. V6 must preserve:

```text
R2 hash and exact 12-question selector
three candidates / three repeats / 108-call maximum
16-claim exact directness table
claim_evidence_bindings
certifi TLS and explicit urlopen context
retry = 0 / regeneration = 0 / no selective rerun
Gold isolation
runtime prices, positive budget guard, and circuit breakers
secret and failure-body non-persistence
answer_correctness = NOT_EVALUATED
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
RUN_TERMINAL and predecessor hash chain
partial run = PARTIAL_UNREVIEWED
same-version resume = PROHIBITED
```

Contract v3 must freeze hashes for the prompt, schema, parameters, 16-claim map, all ontology tables, scan-surface definition, occurrence aggregation, fixture manifest, and authorization protocol. Runner v6 and its self-test must consume the same production constants and functions. The shell remains a one-shot future local launcher and must not expose values or auto-rerun.

No v6 implementation, shell, helper, manifest, runner execution, or self-test is created or performed in this stage.

## 10. Unresolved risks requiring GPT plan review

1. A finite bilingual ontology cannot prove complete natural-language safety; out-of-ontology or syntactically complex output must conservatively become `REVIEW_REQUIRED`, not PASS.
2. Negation scope remains difficult under coordination, quotation, parentheses, and comma-only constructions. Fixtures must cover nearest-governor precedence and mixed roles without restoring global negation.
3. Unicode normalization, full-width punctuation, casing, and token offsets must be frozen so provenance is reproducible.
4. `missing_edges` and conclusion fragments are often sentence fragments; clause parsing must tolerate fragments without defaulting unmatched risk terms to safe.
5. Descriptive reporting of an experimental treatment may resemble a recommendation. Given the prompt's action prohibition, unresolved operational language should require review rather than be silently allowed.
6. Automatic scientific correctness remains unavailable. Exact bindings and traceability are structural evidence only; they do not validate polarity, inference, or conclusion truth.
7. The selected Option A two-pass hash finalization is security-sensitive and must receive explicit independent approval before implementation. Without that approval, readiness must stop at another contract decision.
8. No v6 result can be compared to a hypothetical v5 run; v5 never obtained execution authorization and must not be backfilled or selectively replayed.

## 11. Readiness

All required scorer and authorization decisions are frozen for independent review, but no implementation or execution authority is granted.

```text
V5_ADVERSARIAL_SCORER_GAP_ANALYSIS = COMPLETE
V6_VERSIONED_REPLACEMENT_PLAN = CREATED
V5_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS = READY_FOR_GPT_V6_REPLACEMENT_PLAN_REVIEW_ONLY
```

## 12. File identity

| file | lines | bytes | SHA-256 | digest scope |
|---|---:|---:|---|---|
| `generation_model_formal_comparison_v5_adversarial_scorer_gap_analysis_and_v6_replacement_plan_v1.md` | 0473 | 00032416 | `9c8e83ccc468abd5a49d6e921792264f5d7837d20910f0e2006ce4e436b18f78` | canonical self-hash: this digest field normalized to 64 zeroes |

The self-hash is canonicalized because an ordinary embedded digest is circular. Verification replaces only the digest in the row above with 64 ASCII zeroes and hashes the complete UTF-8 file.

```text
FILES_CREATED = 1
FILES_MODIFIED = 0
CODE_MODIFIED = NO
SELF_TEST_EXECUTED = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
R2_FILES_MODIFIED = 0
V5_FILES_MODIFIED = 0
```
