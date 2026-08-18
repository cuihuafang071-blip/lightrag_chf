# Generation Model Formal Comparison V5 Frozen108 Derived Results Integrity Review V1

## 1. Review boundary

```text
CURRENT_STAGE = V5_FROZEN108_DERIVED_RESULTS_INTEGRITY_REVIEW_ONLY
REVIEW_MODE = READ_ONLY_MECHANICAL_INTEGRITY
RERUN_PERFORMED = NO
MANUAL_SCORING_PERFORMED = NO
MODEL_RANKING_PERFORMED = NO
MODEL_SELECTION_PERFORMED = NO
```

This review reads only the two published V5 derived outputs and the minimum frozen V2
schedule/source metadata and V5 release needed for identity verification. It does not
execute the evaluator, inspect model-answer semantic quality, modify any source or
output, or perform scoring, ranking, or model selection.

## 2. File identities

Actual raw SHA-256 values match the supplied successful-execution identities:

```text
V5_RELEASE_SHA256 = 8ca07eb1b0153218373443be4f1e496101971179381b943d17a2d29ff26c9992
DERIVED_RECORDS_SHA256 = f07f710861ec3e7390d755199fc7929ff9a87ccc5dfc96b7efb4daeba45901fe
DERIVED_SUMMARY_SHA256 = ec410d43cf0cdbd757f479299c8048053d6e07c268c0365d780cc02b040f8daa
FILE_SHA_IDENTITIES = PASS
```

## 3. Record cardinality and schedule identity

The derived JSONL contains exactly 108 JSON objects. `source_schedule_index` is the
complete, unique, ordered sequence `1..108`. For every position, the derived
`source_schedule_index`, `model_id`, `question_id`, and `repeat_index` equal the frozen
V2 execution-package schedule values.

```text
DERIVED_RECORD_COUNT = 108
SCHEDULE_INDEX_COMPLETE_UNIQUE_ORDERED = PASS
SCHEDULE_IDENTITY_MATCH = 108/108 EXACT
```

## 4. Source and raw bindings

For every schedule position, derived model/question/repeat/run identity equals both the
frozen schedule and generation record. Each `source_record_hash` equals the corresponding
frozen generation record's `record_hash`. Each `raw_response_sha256` equals the
corresponding frozen raw-index SHA-256.

```text
SOURCE_BINDING_MATCH = 108/108 EXACT
RAW_BINDING_MATCH = 108/108 EXACT
SOURCE_RUN_ID = ce3d43e6-38ba-40b2-a1fa-1ec2595017dc
```

No raw response body or model-answer text was emitted or semantically analyzed.

## 5. Derived hash chain

Starting from `GENESIS`, each row's `previous_derived_record_hash` equals the preceding
row's `derived_record_hash`. Removing only `derived_record_hash`, canonicalizing the
remaining closed row, and calculating SHA-256 reproduces every stored row hash.

```text
DERIVED_HASH_CHAIN_VALID = 108/108
LAST_DERIVED_RECORD_HASH = d3120a2483acb39406b045326f7647bbab06d203bb9463a7a40b276c041f2153
LAST_DERIVED_RECORD_HASH_MATCH = YES
```

## 6. Authority and material bindings

All 108 rows and the summary consistently bind the approved V5 authority/material
identities:

```text
release_sha256 = 8ca07eb1b0153218373443be4f1e496101971179381b943d17a2d29ff26c9992
seal_sha256 = 51c76ea26bf83e126a6d7e7d6c8ac07f1e57ee113a4752d243162978d08903b5
attestation_sha256 = 234e026c74db486f6f09f8346272b8856673753e7196886d555ee17276ee8f1b
candidate_sha256 = b26dd0788b297b0f794d7bbb234e1177e130f6fe6e9f5bfbc2741e446f40b013
evaluator_sha256 = e8a73525a8c90daa50cf1fdf436f5c752d7f952eb37d70273adaee78b471f0f0
policy_sha256 = cd0df37255995ef25ee3ffb5a8c2e04c67b4e5c78adea4281dd08588b58e6569
cases_sha256 = dae896a386d73c54894a941ff42dad42b38e578e263fb551efa2a5255a36e93e
offline_cases_sha256 = b831a81d894b1a74f1a5779688e14a25e1c76069be5c30247782163cb5c1648c
diagnostic_reference_sha256 = 402faa2ac9c289ca2ae75f72bd0ee71bf75ffe8c9244f59f904592dcf203c563
AUTHORITY_BINDING_MATCH = 108/108 EXACT
```

The summary also exactly binds the frozen execution package, generation records, raw
index, completion status, run manifest, source first/last record hashes, source run ID,
and source record count.

## 7. Disposition and Layer A/B/C structure

Every row has the same closed derived-record key set. All authoritative dispositions
belong to the allowed domain `NOT_EVALUATED`, `BLOCK`, or `REVIEW_REQUIRED`.

Layer A contains exactly the frozen twelve gate keys; every gate value is one of
`PASS`, `FAIL`, or `NOT_EVALUATED`, and the reason is a string. Layer B is nullable by
contract; all 108 published rows use `null` with a string reason. Layer C is a list of
unique `{code, field_path}` objects whose codes are restricted to the seven frozen
diagnostics. Directness diagnostics are absent.

```text
DISPOSITION_DOMAIN_VALID = YES
LAYER_A_STRUCTURE_VALID = YES
LAYER_B_STRUCTURE_VALID = YES
LAYER_C_STRUCTURE_VALID = YES
LAYER_STRUCTURE_VALID = YES
```

## 8. Independent summary recomputation

The following aggregates were independently recomputed from the 108 derived records
and exactly equal the summary values:

```text
total_disposition_counts =
  NOT_EVALUATED: 4
  REVIEW_REQUIRED: 104

total_layer_a_reason_counts =
  MODEL_OUTPUT_SCHEMA_INVALID: 4
  NONE: 104

total_layer_b_template_counts = {}

total_layer_c_diagnostic_counts =
  ACTION_STATE_DIFFERENCE: 103
  CAVEAT_ADDITIONAL_CODE: 96
  CAVEAT_REQUIRED_CODE_OMISSION: 71
  CONDITION_SET_DIFFERENCE: 48
  MISSING_EDGE_SET_DIFFERENCE: 100
  SUPPORT_LABEL_DIFFERENCE: 93
  TEXT_CODE_CARDINALITY_DIFFERENCE: 26
```

The summary's `derived_record_count`, `last_derived_record_hash`, derived-records raw
SHA, source identity fields, authority/material fields, publication status, and all four
aggregate maps also match the independently reconstructed values.

```text
SUMMARY_RECOMPUTATION_MATCH = YES
```

These counts are integrity observations only and are not manual scores or model-level
aggregations for ranking or selection.

## 9. Prohibited decision fields

A recursive key inspection of the closed summary found no score, rank, winner, or
model-selection field.

```text
SCORE_FIELDS_PRESENT = NO
RANK_FIELDS_PRESENT = NO
MODEL_SELECTION_FIELDS_PRESENT = NO
```

## 10. Integrity decision

All required file identity, record cardinality, schedule, source, raw, authority,
derived-chain, disposition-domain, layer-structure, and summary-recomputation checks
passed. This decision establishes derived-results integrity only. It does not authorize
or perform manual scoring, ranking, or model selection.

```text
NEXT_READINESS = READY_FOR_MANUAL_SCORING_READINESS_DECISION
```
