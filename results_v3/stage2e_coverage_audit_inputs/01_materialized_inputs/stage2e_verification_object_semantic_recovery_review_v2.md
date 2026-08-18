# Stage 2E verification-object semantic recovery review v2

## Scope and authority

This rerun is limited to `STAGE2E_VERIFICATION_OBJECT_SEMANTIC_LEDGER_RECOVERY_ONLY`. It does not perform coverage mapping or academic re-adjudication.

The added authority is `03_stage2e_semantic_bindings_gpt_recovered_not_verbatim_v1.tsv` and its companion Markdown explanation. Both are treated as `GPT_RECONSTRUCTED_SEMANTIC_BINDING` and `NOT_HISTORICAL_VERBATIM`. They are used only to restore source, factor, outcome, polarity or statement type, mapping-critical boundary, and the already frozen verdict.

## Inputs read

- `stage2e_working_candidate_records_source_reconstructed_v1.tsv` — read-only, 87 rows.
- `stage2e_verification_objects_final_33_reconstructed_v1.tsv` — read-only.
- `stage2e_source_reconstruction_and_historical_reconciliation_v1.md` — read-only.
- `stage2e_verification_objects_final_33_semantically_recovered_v2.tsv` — read-only prior failed-closed ledger.
- `stage2e_verification_object_semantic_recovery_review_v1.md` — read-only prior review.
- `01_stage2c_stage2d_candidate_pool_raw_chat.md` — read-only.
- `02_stage2e_authoritative_status_reconciliation.md` — read-only.
- `03_stage2e_semantic_bindings_gpt_recovered_not_verbatim_v1.tsv` — added authoritative semantic-binding input, 33 rows.
- `03_stage2e_semantic_bindings_gpt_recovered_not_verbatim_v1.md` — authority and usage constraints.

No web search or new literature was used. No PDF was required to override or re-adjudicate a verdict.

## Recovery method

Each of the 33 frozen verification-object IDs was joined one-to-one to the 03 binding input. The 03 source reference, semantic key, final verdict, and critical boundary were expanded into the v3 ledger fields. Polarity, factor levels, outcome identity, experimental-unit structure, and causal-isolation constraints were retained from the 03 boundary and the matching read-only reconstructed working record where available. No new candidate claim or verification object was created.

Every semantic key distinguishes source, factor identity, outcome identity, polarity or statement type, and at least one mapping-critical boundary. Unknown historical wording was not reconstructed as verbatim text.

## Static reconciliation

```text
TOTAL_OBJECTS = 33
BATCH1_OBJECTS = 19
BATCH2_OBJECTS = 14
VERIFIED = 28
HOLD = 5
NARROWING_REQUIRED = 0
REJECTED = 0
SEMANTIC_KEY_RECOVERED = 33
SOURCE_REFERENCE_RECOVERED = 33
CRITICAL_BOUNDARY_SUFFICIENT_FOR_MAPPING = 33
VERBATIM_RECOVERED = 0
SEMANTICALLY_RECOVERED_ONLY = 33
UNRESOLVED_SEMANTIC_OBJECTS = 0
UNRESOLVED_OBJECT_IDS = NONE
VERDICTS_PRESERVED = YES
```

All 33 IDs are unique. The v3 ID set is identical to the frozen 33-object ledger and the 03 binding input.

## Five-HOLD checks

- `S2E-B1-05` remains HOLD. Temperature is completely confounded with recirculating-system identity because there is one system per temperature with aquaria nested inside it.
- `HOLD-H1` remains HOLD. The San Andres survival conflict between abstract and Results or Discussion is retained; neither side is selected.
- `HOLD-H2` remains HOLD. Feed-intake direction remains mixed, time-dependent, and source-internally inconsistent; shared-loop and experimental-unit independence remain unresolved.
- `S2E-B2-02` remains HOLD with `FEED_INPUT_NULL_NOT_DIRECTLY_LOCATED_WITH_INFERENTIAL_STATISTICS`; feed input is not feed intake.
- `S2E-B2-05` remains HOLD with `FULL_TEXT_RESULT_LEVEL_SUPPORT_INCOMPLETE`; abstract-level NULL wording is not promoted to full-text result support.

`HOLD` is not interpreted as `NOT_COVERED` or `REJECTED`.

## B2-12 special check

```text
comparison_support_type = DESCRIPTIVE_ONLY
approximately 10 mg/L NO3-N group cumulative survival >99%
approximately 99 mg/L NO3-N group cumulative survival >99%
survival_specific_inferential_test = NOT_LOCATED
inferential_null_claim_allowed = NO
SURVIVAL_NULL = NO
```

The object is retained as a verified descriptive statement, not an inferential survival NULL.

## Boundary protections

- Feed input is not feed intake.
- FCR is not direct intake.
- Feeding clicks are behavior or proxy measurements and are not automatically intake.
- Alpha diversity is not community composition.
- TAN, NO2-N, and NO3-N remain distinct.
- Composite treatments are not split into single-factor causal claims.
- Component evidence is not promoted to whole-RAS evidence.
- Prediction or association is not promoted to causality.
- NULL results remain outcome- and condition-specific.

## Files and readiness

```text
FILES_CREATED = stage2e_verification_objects_final_33_semantically_recovered_v3.tsv; stage2e_verification_object_semantic_recovery_review_v2.md
FILES_MODIFIED = NONE
SEMANTIC_LEDGER_RECOVERY_STATUS = COMPLETED
COVERAGE_AUDIT_PERFORMED = NO
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_SEMANTIC_LEDGER_REVIEW_ONLY
```

No existing file, including the 87-row reconstructed baseline and prior v1 or v2 artifacts, was modified.
