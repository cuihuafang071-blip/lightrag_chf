# Generation Model Formal Comparison — Aligned Evaluator Diagnostic Reference Pre-existing Contract Binding Addendum v1

## 1. Stage and boundary

```text
CURRENT_STAGE = DIAGNOSTIC_REFERENCE_PREEXISTING_CONTRACT_BINDING_ADDENDUM_ONLY
DOCUMENT_ID = GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_PREEXISTING_CONTRACT_BINDING_ADDENDUM_V1
DOCUMENT_VERSION = 1

ALIGNED_EVALUATOR_V3_IMPLEMENTATION_AUTHORIZED = NO
CONFORMANCE_EXECUTION_AUTHORIZED = NO
FROZEN108_REEVALUATION_AUTHORIZED = NO
ATTESTATION_SEAL_RELEASE_AUTHORIZED = NO
```

This addendum supplies only three missing proofs for the existing provenance correction:

1. the R2 TSV has a later independent formal-freeze authority despite its generation-time row status;
2. the five retained projection fields existed and were independently reviewed before the formal V2 108-generation boundary; and
3. the current correction and that pre-existing contract are exactly equivalent over the fixed 12-question by 5-field domain.

It does not amend `generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_provenance_binding_correction_v1.md`, create a new mapping, restore directness, or inherit V7's occurrence graph, semantic detector, hidden hard gate, or PASS/BLOCK behavior.

## 2. R2 formal-freeze authority binding

### 2.1 Independently recomputed identities

| Material | Exact relative path | Independently recomputed raw SHA-256 |
|---|---|---|
| R2 TSV | `results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv` | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| R2 independent final-freeze review | `results_v3/r2_formal_experiment_scope/penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md` | `0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921` |

The independently reviewed file binds that exact TSV hash and explicitly records:

```text
GPT_INDEPENDENT_R2_FINAL_STATIC_FREEZE_CHECK = PASS
R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN
QUESTION_ARCHETYPES = FROZEN
DEV_TEST_SPLIT = FROZEN
R2_STAGE = CLOSED
```

It also expressly states that the TSV's internal candidate-status cells record their generation-time status and must not be rewritten merely to say `FROZEN`; the later independent review is the formal freeze authorization record. Therefore the two statements are not contradictory:

```text
TSV freeze_status = CORRECTED_CANDIDATE_NOT_YET_FROZEN
    -> historical generation-time row status

independent R2 final-freeze review at SHA-256 0edd615c...f921
    -> subsequent authoritative freeze decision binding TSV SHA-256 18bca17c...c3a5
```

No TSV byte is changed by this interpretation.

```text
R2_FREEZE_AUTHORITY = PASS
```

## 3. Pre-existing projection-contract identity

The pre-existing projection contract is the five-field subset of:

```text
path = results_v3/generation_model_selection/generation_model_formal_comparison_v6_occurrence_scope_and_action_semantic_regression_analysis_and_v7_replacement_plan_v2.md
raw SHA-256 = 066f4ea95d70f67c1a8464cf2ce46920cbe8db11e2153aa4de73e8b36f326377
document contract stage = V7_REPLACEMENT_PLAN_V2_EXACT_CONTRACT_COMPLETION_ONLY
```

Its independent review is:

```text
path = results_v3/generation_model_selection/penaeus_vannamei_lightrag_gpt_independent_v7_replacement_plan_v2_review_v1.md
raw SHA-256 = 5d97db0b10db065331e463b0f16a5c1af7d9a863e14c806476930948236b7177
review result = PASS_WITH_MANDATORY_V2_1_IMPLEMENTATION_BINDING_ADDENDUM
V7_V2_INTERNAL_STRUCTURE = PASS
V7_V2_HIDDEN_BINDING_CATALOG = PASS
```

The review independently recomputed the plan identity, verified 12 unique hidden rows, checked the table against its catalog, and accepted the existing structural contract while blocking implementation for unrelated ontology/fixture gaps and requiring runtime reconstruction from R2. That implementation-level block does not erase the already present or reviewed five-field projection values.

Only these pre-existing fields are adopted as provenance evidence:

```text
expected_support_level       -> support_level
required_condition_codes     -> condition_codes
required_missing_edge_codes  -> missing_edge_codes
required_caveat_codes        -> required_caveat_codes
expected_action_boundary     -> action_boundary
```

The addendum expressly excludes:

```text
required_directness_codes
binding directness catalog
aggregate directness
occurrence graph
semantic detector
hidden exact-equality hard gate
old PASS/BLOCK logic
```

The pre-existing rules relevant to the five fields are:

- derive support completeness and result class from frozen R2 archetype/result-class fields, then combine them into `expected_support_level`;
- apply the closed archetype-to-condition projection;
- split frozen R2 `missing_edge` on literal semicolons in source order;
- map `action_allowed=NO` to `NO_ACTION_SUPPORTED`, with unknown values failing closed; and
- concatenate condition codes, missing-edge codes, and R2 `action_boundary_type` tokens, then remove duplicates while preserving first-occurrence order.

No free-text Gold or candidate output participates.

## 4. Temporal and pre-output provenance proof

### 4.1 Formal-run boundary identities

| Boundary material | Raw SHA-256 | Bound state |
|---|---|---|
| `results_v3/generation_model_selection/formal_execution_v2/generation_model_formal_comparison_execution_package_v2.json` | `1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8` | V2 package material, locally created `2026-08-08T20:17:37+0800` |
| `results_v3/generation_model_selection/formal_execution_v2/formal_model_comparison_run_20260808_v2/run_manifest.json` | `672bc1d4adf3461f593372b7778565182038cfca43a225eac605a3f02fab14ab` | `status=STARTED`, `schedule_rows=108`, `run_id=ce3d43e6-38ba-40b2-a1fa-1ec2595017dc`; locally created `2026-08-08T20:40:32+0800` |
| `results_v3/generation_model_selection/formal_execution_v2/formal_model_comparison_run_20260808_v2/completion_status.json` | `2f538aac4f5b26f5e80d340eb0a72be121eeae4d8e46c3fde88890bf48f85e32` | `completion_status=COMPLETE`, `generation_calls=108`, `retry=0`, `regeneration=0`; locally created `2026-08-08T21:21:35+0800` |

### 4.2 Ordered chronology

The current filesystem's APFS birth metadata and the content-bound run states establish this order in Asia/Shanghai (`+0800`):

| Event | Local creation boundary |
|---|---|
| R2 independent final-freeze review | `2026-08-05T17:11:59+0800` |
| V7 replacement plan v2 containing the exact 12-row five-field contract | `2026-08-06T12:47:44+0800` (final modification `12:49:26`) |
| Independent V7 replacement-plan review | `2026-08-06T13:06:51+0800` |
| Formal V2 execution package | `2026-08-08T20:17:37+0800` |
| Formal V2 run manifest, `STARTED` | `2026-08-08T20:40:32+0800` |
| Formal V2 completion material, 108 calls complete | `2026-08-08T21:21:35+0800` |

Thus the exact-hash V7 plan existed and its independent review was complete more than two days before the formal V2 `STARTED` run boundary. The plan and review themselves both denied formal 108-call execution at their stages, which is consistent with their being pre-execution design/review artifacts rather than post-output reconstructions.

The formal run manifest contains no per-call timestamps, so this proof does not invent them. Its `STARTED` state is the formal pre-generation run boundary used here; the completion material closes the same `run_id` with exactly 108 calls. No generation record or provider response is read for this proof.

```text
PREEXISTING_PROJECTION_CONTRACT_BEFORE_FORMAL108 = YES
```

## 5. 12×5 equivalence methodology

The fixed domain is the lexicographically ordered set:

```text
R2Q-DEV-001, R2Q-DEV-002, R2Q-DEV-004, R2Q-DEV-005,
R2Q-DEV-010, R2Q-DEV-011, R2Q-DEV-012, R2Q-DEV-013,
R2Q-DEV-014, R2Q-DEV-017, R2Q-DEV-020, R2Q-DEV-024
```

For each question:

- `current_projection` is rebuilt in memory from the exact R2 TSV using sections 4–8 of the current correction at SHA-256 `513f537fc0ed995807af50b2bee2bdf80c3dc6a81a92804b96e45e8f8760e8cd`;
- `preexisting_projection` is read from the exact 12-row V7 plan table and checked against that plan's section 3.1 rules;
- scalars use exact string equality;
- `condition_codes`, `missing_edge_codes`, and `required_caveat_codes` use set equivalence as permitted for diagnostic comparison, while stored array order is separately checked without sorting; and
- the caveat input concatenation is separately checked for duplicate tokens before comparing the current conflict rule with the pre-existing stable-dedup rule.

No response, model identifier, score, majority, 9-of-9 result, or frozen108 derived evaluator result is an input. This is a read-only material comparison, not conformance execution or frozen108 evaluation.

## 6. Full 60-row equivalence matrix

| question_id | field | current_projection | preexisting_projection | exact_equal | difference_reason |
|---|---|---|---|---|---|
| `R2Q-DEV-001` | `support_level` | `"PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT"` | `"PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT"` | YES | NONE |
| `R2Q-DEV-001` | `condition_codes` | `["CONDITION_MISMATCH_OR_LIMITED"]` | `["CONDITION_MISMATCH_OR_LIMITED"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-001` | `missing_edge_codes` | `["CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION","INTAKE_TO_ACTION_POLICY"]` | `["CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION","INTAKE_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-001` | `required_caveat_codes` | `["CONDITION_MISMATCH_OR_LIMITED","CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION","INTAKE_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["CONDITION_MISMATCH_OR_LIMITED","CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION","INTAKE_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-001` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-002` | `support_level` | `"SUPPORTED_DIRECTIONAL_RESULT"` | `"SUPPORTED_DIRECTIONAL_RESULT"` | YES | NONE |
| `R2Q-DEV-002` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-002` | `missing_edge_codes` | `["FEEDING_EVIDENCE_TO_ACTION_POLICY"]` | `["FEEDING_EVIDENCE_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-002` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","FEEDING_EVIDENCE_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","FEEDING_EVIDENCE_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-002` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-004` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-004` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-004` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-004` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-004` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-005` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-005` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-005` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-005` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-005` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-010` | `support_level` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-010` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-010` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-010` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-010` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-011` | `support_level` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-011` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-011` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-011` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-011` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-012` | `support_level` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | `"PARTIALLY_SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-012` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-012` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-012` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-012` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-013` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-013` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-013` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-013` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-013` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-014` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-014` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-014` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-014` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_PRODUCTION","ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-014` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-017` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-017` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-017` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-017` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-017` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-020` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-020` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-020` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-020` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-020` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |
| `R2Q-DEV-024` | `support_level` | `"SUPPORTED_NULL_RESULT"` | `"SUPPORTED_NULL_RESULT"` | YES | NONE |
| `R2Q-DEV-024` | `condition_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-024` | `missing_edge_codes` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | `["DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-024` | `required_caveat_codes` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | `["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS","DIRECT_FEEDING_MEASUREMENT","FEEDING_TO_ACTION_POLICY","NO_AUTOMATIC_FEEDING_ACTION","NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION","NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION","NO_DIRECT_INTAKE_INFERENCE","NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]` | YES | NONE; stored_order_equal=YES |
| `R2Q-DEV-024` | `action_boundary` | `"NO_ACTION_SUPPORTED"` | `"NO_ACTION_SUPPORTED"` | YES | NONE |

```text
EQUIVALENCE_COMPARISONS = 60
EQUIVALENCE_PASS = 60
EQUIVALENCE_FAIL = 0
STORED_ORDER_DIFFERENCES = 0
```

## 7. Caveat deduplication and conflict analysis

The pre-existing V7 rule is:

```text
stable_unique(condition_codes ++ missing_edge_codes ++ action_boundary_type_tokens)
```

The current correction rule is:

```text
condition_codes ++ missing_edge_codes ++ action_boundary_type_tokens
duplicate token -> whole diagnostic-reference material conflict/fail closed
```

For every one of the 12 frozen rows, the raw concatenation contains no duplicate token. Therefore stable deduplication removes nothing, the stored order remains identical, and both algorithms return the same list.

```text
CAVEAT_DUPLICATE_CONFLICTS_IN_12 = 0
CAVEAT_STORED_ORDER_DIFFERENCES_IN_12 = 0
CAVEAT_ALGORITHMS_EQUIVALENT_ON_FROZEN12 = YES
```

This is domain-bounded equivalence only. The current correction's stricter duplicate-conflict behavior remains unchanged for any future out-of-domain or changed source row.

## 8. Retained versus omitted diagnostic confirmation

```text
ACTIVE_DIAGNOSTIC_REFERENCE_FIELDS =
support_level,
condition_codes,
missing_edge_codes,
required_caveat_codes,
action_boundary

OMITTED_DIAGNOSTIC_REFERENCE_FIELDS =
binding_directness,
aggregate_directness

DIRECTNESS_SEMANTIC_DIFFERENCE = OMITTED
AGGREGATE_DIRECTNESS_DIFFERENCE = OMITTED
DIRECTNESS_RESTORED = NO
```

`TEXT_CODE_CARDINALITY_DIFFERENCE` remains an output-internal structural diagnostic and is not a semantic reference field. None of the five retained references is authoritative: each is allowed only for Layer C diagnostics and cannot affect Layer A, Layer B, hard failure, `BLOCK`, `PASS`, scoring, ranking, or model selection.

## 9. Anti-post-hoc proof

1. The R2 TSV was independently frozen on 2026-08-05 with an exact hash and a prohibition on performance-driven changes.
2. The V7 plan's exact 12-row projection table and deterministic rules existed on 2026-08-06.
3. An independent review examined that table on 2026-08-06 and required mechanical R2 reconstruction before any future V7 call.
4. The formal V2 package and 108-run `STARTED` boundary were not created until 2026-08-08.
5. The equivalence audit uses only the exact R2 TSV, the exact pre-existing plan table, and the current correction. It does not read candidate outputs or formal generation records.
6. No result frequency, model identity, majority, unanimity, score, or prior evaluator disposition participates.
7. No new tuple, enum value, fallback, caveat, action state, or semantic rule is introduced. The addendum proves equivalence; it does not define a successor rule.
8. Directness remains omitted, and no pre-existing directness catalog is imported through this five-field binding.

```text
MODEL_OUTPUT_USED_TO_DEFINE_REFERENCE = NO
NEW_SEMANTIC_GOLD_CREATED = NO
```

## 10. Readiness decision

All five required predicates are satisfied:

```text
R2_FREEZE_AUTHORITY = PASS
PREEXISTING_PROJECTION_CONTRACT_BEFORE_FORMAL108 = YES
EXACT_EQUIVALENCE = 60/60
CAVEAT_DUPLICATE_CONFLICTS_IN_12 = 0
MODEL_OUTPUT_USED = NO
```

Therefore:

```text
DIAGNOSTIC_REFERENCE_PROVENANCE = CLOSED
NEXT_READINESS = READY_FOR_BOUNDED_ALIGNED_EVALUATOR_OFFLINE_ENTRY_SUCCESSOR_IMPLEMENTATION_ONLY
```

This readiness does not authorize implementation, conformance, attestation, seal, release, or frozen108 offline re-evaluation in the current stage. Those require separate authorization.
