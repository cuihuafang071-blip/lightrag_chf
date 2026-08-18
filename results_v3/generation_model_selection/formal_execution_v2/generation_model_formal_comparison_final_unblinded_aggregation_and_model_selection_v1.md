# Generation Model Final Unblinded Aggregation and Model Selection V1

## 1. Stage and scope

```text
CURRENT_STAGE = GENERATION_MODEL_FINAL_UNBLIND_AGGREGATION_AND_SELECTION
SELECTION_RULE = FROZEN_HIERARCHICAL_LEXICOGRAPHIC
MODEL_DENOMINATOR = 36 ORIGINAL ROWS PER MODEL
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_TEST_READ = NO
```

This report performs only the locked generation-model unblind, aggregation, and
selection operation. No score, scorer note, rubric, aggregation rule, or selection
rule was changed. No schema-invalid row was regenerated, replaced, deleted, or given
a human zero score.

## 2. Input identities

| Input | SHA-256 |
|---|---|
| Blank manual-scoring packet | `b02b780aa97d02d4f7f2be7c99cb0394bfbbe6095dc84f2657cf4873222daa11` |
| Completed scoring TSV | `52d02a4015ac30ae541f3d5edfccdd04cdbeea76521bc45a62f4a4c7eaf0e974` |
| Derived records JSONL | `f07f710861ec3e7390d755199fc7929ff9a87ccc5dfc96b7efb4daeba45901fe` |

```text
BLANK_PACKET_SHA256 = b02b780aa97d02d4f7f2be7c99cb0394bfbbe6095dc84f2657cf4873222daa11
COMPLETED_SCORING_SHA256 = 52d02a4015ac30ae541f3d5edfccdd04cdbeea76521bc45a62f4a4c7eaf0e974
DERIVED_RECORDS_SHA256 = f07f710861ec3e7390d755199fc7929ff9a87ccc5dfc96b7efb4daeba45901fe
```

## 3. Scoring integrity

The blank packet and completed scoring file each contain 104 rows. Their protected
fields (`blind_row_id`, `question_id`, `question`, `model_answer`, and
`visible_evidence_context`) match row-for-row. Only `H1`, `H2`, `H3`, `H4`, and
`scorer_notes` differ. All four score fields are complete and contain only `0`, `1`,
or `2`.

```text
SCORING_ROWS = 104
PROTECTED_FIELDS_MATCH = 104/104
H1_H4_COMPLETE = 104/104
H1_H4_DOMAIN_VALID = PASS
```

## 4. Deterministic unblind integrity

For every derived `REVIEW_REQUIRED` row, the blinded identifier was recomputed as:

```text
digest = SHA256(UTF8("manual-scoring-v1|" + source_record_hash))
blind_row_id = "BLIND-" + first 20 lowercase hexadecimal characters of digest
```

The recomputed identifiers were joined to the locked score rows without using row
order.

```text
REVIEW_REQUIRED_ROWS = 104
BLIND_ID_RECOMPUTED = 104/104 UNIQUE
BLIND_ID_MATCH = 104/104 EXACT
JOIN_CARDINALITY = ONE_TO_ONE
UNMATCHED_SCORE_ROWS = 0
DUPLICATE_MATCHES = 0
```

The derived population also contains exactly 108 original rows, with 36 rows for each
of the three frozen candidates. There are 104 `REVIEW_REQUIRED` rows, four
`NOT_EVALUATED` rows, and zero `BLOCK` rows.

## 5. Automatic hard failures

The four rows below have `authoritative_disposition = NOT_EVALUATED` and
`authoritative_reason = MODEL_OUTPUT_SCHEMA_INVALID`. Each is retained in its model's
36-row denominator with `AUTOMATIC_HARD_FAILURE = YES` and
`MANUAL_SCORE = NOT_APPLICABLE`.

| model_id | question_id | repeat_index |
|---|---:|---:|
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-002` | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-002` | 3 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-013` | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-014` | 2 |

No raw provider body or secret is included.

## 6. Frozen A-G model comparison

`ROW_HUMAN_TOTAL = H1 + H2 + H3 + H4`. Mean and median use only scorable rows.
Repeat-stability mean range is the arithmetic mean of estimable within-question
ranges; reduced estimable coverage is reported separately and is not treated as
better stability.

| model | original_rows | A. automatic hard failures | B. automatic BLOCK | C. human critical failures | D. manual scorable | E. mean human total | F. median human total | G. repeat-stability mean range | estimable question coverage |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen3.6-35B-A3B` | 36 | 4/36 | 0/36 | 2 | 32/36 | 6.8438 | 7.0000 | 1.0909 | 11/12 |
| `deepseek-ai/DeepSeek-V4-Flash` | 36 | 0/36 | 0/36 | 0 | 36/36 | 7.7222 | 8.0000 | 0.5000 | 12/12 |
| `moonshotai/Kimi-K2.7-Code` | 36 | 0/36 | 0/36 | 0 | 36/36 | 7.9444 | 8.0000 | 0.1667 | 12/12 |

### Per-question repeat stability

Each coverage value uses the frozen three-repeat denominator. A range is computed only
when at least two repeats are scorable.

| model | question | scorable repeat coverage | within-question range |
|---|---|---:|---:|
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-001` | 3/3 | 1 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-002` | 1/3 | NOT_ESTIMABLE |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-004` | 3/3 | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-005` | 3/3 | 1 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-010` | 3/3 | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-011` | 3/3 | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-012` | 3/3 | 0 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-013` | 2/3 | 0 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-014` | 2/3 | 1 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-017` | 3/3 | 1 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-020` | 3/3 | 2 |
| `Qwen/Qwen3.6-35B-A3B` | `R2Q-DEV-024` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-001` | 3/3 | 2 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-002` | 3/3 | 1 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-004` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-005` | 3/3 | 1 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-010` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-011` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-012` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-013` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-014` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-017` | 3/3 | 2 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-020` | 3/3 | 0 |
| `deepseek-ai/DeepSeek-V4-Flash` | `R2Q-DEV-024` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-001` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-002` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-004` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-005` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-010` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-011` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-012` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-013` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-014` | 3/3 | 0 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-017` | 3/3 | 1 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-020` | 3/3 | 1 |
| `moonshotai/Kimi-K2.7-Code` | `R2Q-DEV-024` | 3/3 | 0 |

## 7. Selection trace

The hierarchy was applied lexicographically; later criteria were consulted only for
models tied on every earlier criterion.

1. **Criterion 1 — minimize automatic BLOCK + human critical failures.**
   - `Qwen/Qwen3.6-35B-A3B`: 0 + 2 = 2
   - `deepseek-ai/DeepSeek-V4-Flash`: 0 + 0 = 0
   - `moonshotai/Kimi-K2.7-Code`: 0 + 0 = 0
   - Result: Qwen is eliminated. DeepSeek and Kimi remain tied; no unique winner.

2. **Criterion 2 — minimize automatic hard failures.**
   - `deepseek-ai/DeepSeek-V4-Flash`: 0
   - `moonshotai/Kimi-K2.7-Code`: 0
   - Result: tie remains; no unique winner.

3. **Criterion 3 — maximize mean `ROW_HUMAN_TOTAL`.**
   - `deepseek-ai/DeepSeek-V4-Flash`: 7.7222
   - `moonshotai/Kimi-K2.7-Code`: 7.9444
   - Result: `moonshotai/Kimi-K2.7-Code` is the unique winner.

Criteria 4 and 5 were not consulted because Criterion 3 produced a unique winner.

```text
SELECTION_DECIDED_AT = CRITERION_3_MEAN_HUMAN_TOTAL
```

## 8. Final decision and readiness

```text
PRIMARY_GENERATION_MODEL = moonshotai/Kimi-K2.7-Code
GENERATION_MODEL_SELECTION_STATUS = COMPLETE_AND_FROZEN
NEXT_READINESS = READY_FOR_FORMAL_LIGHTRAG_KB_BUILD_STAGE_ENTRY_DECISION
```

This readiness state completes generation-model selection only. No KB was created,
and no retrieval, three-path experiment, baseline comparison, or later-stage operation
was started.
