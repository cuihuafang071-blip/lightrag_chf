# Generation Model Formal Comparison V1 Output-Token-Cap and Versioned-Replacement Decision v1

## 1. Stage and scope

```text
CURRENT_STAGE =
FORMAL_MODEL_COMPARISON_V1_OUTPUT_TOKEN_CAP_BOUNDED_DECISION_ONLY

DECISION_SCOPE = OUTPUT_TOKEN_CAP_AND_VERSIONED_REPLACEMENT_ONLY
CODE_MODIFICATION = NO
EXECUTION_PACKAGE_MODIFICATION = NO
V2_MATERIAL_CREATED = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_TEST_READ = NO
```

This is an offline decision based only on the authorized V1 execution package and adapter, the four preserved V1 provider responses and their run records, and the current Minimal Successor output-schema contract. It does not change the prompt, schema, scorer, guard, schedule, or any execution material.

## 2. V1 observed failure facts

The preserved V1 run is internally consistent with a stop-on-first-failed-attempt execution:

```text
completion_status = PARTIAL_UNREVIEWED
generation_calls = 4
schedule_rows_planned = 108
retry = 0
regeneration = 0

schedule_index 4:
model = Qwen/Qwen3.6-35B-A3B
question = R2Q-DEV-002
repeat = 1
HTTP status = 200
api_status = SUCCESS
raw completion_tokens = 900
configured max_tokens = 900
finish_reason = length
inner JSON = INVALID_TRUNCATED
record status = PARSE_OR_EVALUATION_FAILED
```

The attempt record correctly stores zero usage after parsing failed, but the preserved raw provider response is authoritative for the provider-reported usage and records `prompt_tokens=2104`, `completion_tokens=900`, and `total_tokens=3004`.

## 3. Independent root-cause classification

```text
ROOT_CAUSE = EXECUTION_PACKAGE_OUTPUT_TOKEN_CAP_DEFECT
```

The transport and provider completed successfully with HTTP 200. The model exhausted exactly the configured 900-token output cap, the provider returned `finish_reason=length`, and the JSON ended without a closing string, array, or object. This is not a connectivity, retry, schema-parser, scorer, or semantic-detector defect. The parser's controlled failure is the correct downstream reaction to an upstream output cap that was too small for this response.

## 4. Observed completion-token evidence

Raw provider response evidence is:

| Schedule index | Completion tokens | Finish reason | Inner JSON |
|---:|---:|---|---|
| 1 | 741 | `stop` | valid |
| 2 | 772 | `stop` | valid |
| 3 | 795 | `stop` | valid |
| 4 | 900 | `length` | truncated |

The first three valid responses already consume 82.3%, 85.8%, and 88.3% of the 900-token cap. They therefore do not establish a safe maximum; they show that normal outputs operate close to the ceiling.

For response `0004`, JSON decoding reports:

```text
Unterminated string starting at line 37 column 9 (character 1619)
content length = 1650 characters
```

The cut occurs inside the second `used_evidence_support_ids` string of the first `claim_evidence_bindings` object. At truncation, that binding still lacks its closing evidence-ID string, `claim_evidence_directness`, and `conclusion_fragment`; the top-level `caveat` and `missing_edges` fields and all final closing delimiters are also absent. This is materially short of completion, not a response missing only a few closing tokens.

## 5. Closed-schema output-size considerations

The public response is a closed 12-field JSON object. Relevant schema ceilings are:

```text
answer: maxLength = 4000
caveat: maxLength = 2000
missing_edges: maxItems = 8; item maxLength = 500
claim_evidence_bindings: maxItems = 2
claim_evidence_bindings[].conclusion_fragment: maxLength = 1000
claim_evidence_bindings[].used_evidence_support_ids: exactly 2
top-level used_evidence_support_ids: maxItems = 4; item maxLength = 128
top-level used_formal_claim_ids: maxItems = 2; item maxLength = 96
```

The four major free-text surfaces alone permit 12,000 characters:

```text
4000 answer
+ 2000 caveat
+ 8 * 500 missing_edges
+ 2 * 1000 conclusion_fragment
= 12000 characters
```

Deterministically materializing every array/object at its schema maximum yields approximately 14,801 characters in compact JSON and 15,185 characters in formatted JSON, before considering tokenizer-specific variance. A CJK-filled form remains the same number of Unicode characters but is approximately 41.6–42.0 KiB in UTF-8.

Observed V1 outputs use 0.4102–0.5455 completion tokens per rendered character. Scaling the worst observed density to the 15,185-character formatted legal structure gives about 8,283 tokens. Because the prompt and observed answers are Chinese and identifier-heavy, a cap chosen exactly at that empirical projection would not leave sufficient tokenizer/model variance. Conversely, the schema and scorer already impose finite length, array-count, Unicode, and resource limits, so a finite higher transport cap does not make output length unbounded.

## 6. Candidate token-cap options

| Uniform cap | Decision | Basis |
|---:|---|---|
| 1536 | Reject | Only 1.71 times the failed cap; may finish response 0004 but has no closed-schema long-form margin. |
| 2048 | Reject | 2.28 times the failed cap, but below the capacity implied by the 12,000 free-text characters plus identifiers and JSON structure. |
| 4096 | Reject | Strong for the observed short responses, but still does not cover a schema-compliant response using much of the declared text capacity. |
| 8192 | Reject as final cap | Approximately matches the worst-density full-structure projection, leaving effectively no robust margin for Chinese/tokenizer variance. |
| 16384 | Select | Conventional power-of-two ceiling; roughly twice the 8,283-token empirical worst-density projection and above a conservative one-token-per-character estimate for the 15,185-character formatted structure. |
| 32768 | Reject | Disproportionate to the closed schema's bounded size and unnecessary for correcting the observed defect. |

The choice is not `900 + 100` and is not derived from the maximum of only four outputs. It is tied to both the observed truncation and the frozen schema's declared maximum structure.

## 7. Selected unified max_tokens

```text
ONE_UNIFORM_MAX_TOKENS = 16384
```

The same value must apply to all three candidate models, all 12 DEV questions, and all three repeats. There must be no model-specific, question-specific, repeat-specific, or adaptive token cap.

## 8. Why the selected value is minimally sufficient

`16384` is the first evaluated conventional ceiling that provides a material safety margin above both relevant bounds:

1. It is 18.2 times the defective 900-token cap and 20.6 times the largest valid observed response (795), so ordinary variance cannot place normal responses immediately against the ceiling.
2. It is about 1.98 times the 8,283-token projection obtained by applying the worst observed tokens-per-character density to a maximally populated formatted schema instance.
3. It exceeds the 15,185-character formatted maximum-structure estimate even under a conservative one-token-per-character planning assumption, while the unchanged closed schema still bounds semantic field lengths and item counts.
4. `8192` would sit at the empirical full-structure estimate and therefore fails the required safety-margin test; `32768` adds no evidence-based benefit for this bounded schema.

This is an engineering sufficiency decision for the frozen Chinese/identifier-heavy workload, not a claim that arbitrary adversarial Unicode has a universal character-to-token ratio. V2 preparation must fail closed if static provider/model capability evidence cannot support a uniform 16,384-token output ceiling for all three models. It must not silently lower the cap or compensate by changing prompt/schema/scorer behavior.

## 9. V1 disposition

```text
V1_FULL_MODEL_COMPARISON_RESULT = INVALID
V1_FULL_MODEL_COMPARISON_STATUS = INVALIDATED_FOR_FULL_MODEL_COMPARISON
V1_PARTIAL_EXECUTION_ARTIFACTS = PRESERVE
V1_FIRST_3_GENERATIONS = DIAGNOSTIC_ONLY
V1_GENERATION_4 = TRUNCATED_BY_OUTPUT_TOKEN_CAP
MODEL_RANKING_FROM_V1 = PROHIBITED
```

The directory `formal_model_comparison_run_20260808_v1` must remain immutable execution-defect and diagnostic evidence. It must not be deleted, overwritten, relabeled as a complete comparison, manually scored, or used for model ranking/selection.

V1 cannot continue, resume, or selectively rerun because its frozen failure policy is `retry=0`, `regeneration=0`, `same_version_resume=false`, and `selective_rerun=false`; the adapter stops after the first failed attempt and requires a fresh run directory. More importantly, calls 1–4 were generated under `max_tokens=900`. Continuing at a new cap would mix generation conditions within one comparison, while replaying only index 4 or indices 1–4 would violate the single uniform schedule treatment and exactly-once interpretation. With only 4 of 108 calls attempted, V1 cannot support a full comparison.

## 10. V2 invariant experiment conditions

The V2 replacement must preserve the following byte-exact or canonical-semantic identities from V1:

```text
candidate models = same exact 3 IDs in the same order
DEV questions = same exact 12 IDs in the same order
repeats = 3
schedule rows = 108
schedule order = unchanged

temperature = 0
top_p = 1
n = 1
stream = false
enable_thinking = false
response_format = {"type":"json_object"}

prompt text and prompt_sha256 = unchanged
question payloads and their hashes = unchanged
output schema and schema_sha256 = unchanged
scorer implementation/binding = unchanged
guard implementation/allowlist/binding = unchanged

retry = 0
regeneration = 0
same-version resume = false
selective rerun = false
```

No model, prompt, schema, payload, scorer, guard, schedule, or semantic rule may be altered to improve pass rates or model behavior.

## 11. V2 permitted differences

Only consequences of replacing the uniform output cap are permitted:

```text
generation_parameters.max_tokens: 900 -> 16384
generation_parameters canonical material and parameter_sha256
versioned V2 execution-package identity and package hash
adapter/package binding only if required by the versioned package contract
versioned approval/preauthorization/seal material and their hashes
fresh V2 run identity and fresh run directory
```

V2 must be a complete, fresh, versioned 108-call replacement. It is not a retry, regeneration, continuation, resume, selective rerun, or patch of V1.

## 12. Risks and stop conditions

V2 package preparation must stop and report a blocker if any of the following occurs:

- a uniform `max_tokens=16384` cannot be statically supported for every candidate model under the same provider contract;
- changing the cap would require changing prompt, schema, scorer, guard, question payload, model set, schedule, retry, or regeneration;
- V1 artifacts would need deletion, overwrite, reuse, or continuation;
- regenerated package hashes do not correspond solely to the permitted version/cap/binding changes;
- any proposal introduces per-model caps, adaptive caps, retries, resumability, or selective reruns.

No API probe, connectivity preflight, manual scoring, model ranking, or FORMAL_TEST read is authorized to resolve these risks in this stage.

## 13. Readiness decision

The real failure evidence and closed-schema size analysis are sufficient to select one uniform bounded cap without an API probe.

```text
SELECTED_V2_MAX_TOKENS = 16384
V2_REPLACEMENT_TYPE = COMPLETE_108_CALL_VERSIONED_REPLACEMENT
RERUN_OR_RESUME_AUTHORIZED = NO

NEXT_READINESS =
READY_FOR_V2_VERSIONED_REPLACEMENT_PACKAGE_PREPARATION_ONLY
```
