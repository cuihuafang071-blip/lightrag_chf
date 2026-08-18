# RC3 OP06 multi-occurrence harness selector minimal correction note

## 1. Stage

Stage: `RC3_OP06_multi_occurrence_harness_selector_minimal_correction_only`.

## 2. Root cause

OP06 contains two `concrete_feeding_execution` occurrences. The harness reused `_action()`, which intentionally returns only the first matching occurrence for single-occurrence cases. OP06 therefore inspected the negative first occurrence but expected the independently positive second occurrence to be hard.

## 3. Why production defect is not yet established

The observed first occurrence was correctly classified as an explicit negative boundary. The prior mismatch arose because the harness selected the wrong occurrence for its asserted contract, not because the taxonomy classifier was shown to weaken the second positive suggestion. Production behavior is not changed by this correction.

## 4. Exact harness change

Only OP06 now directly calls `classify_action_occurrences`, filters `concrete_feeding_execution` occurrences, and sorts them by `(start, end)`. `_action()` remains unchanged for the single-occurrence cases.

## 5. OP06 dual-occurrence assertions

The harness now separately asserts:

1. exactly two feeding occurrences;
2. the earlier occurrence is non-hard, negative-governed, and `explicit_negative_boundary`;
3. the later occurrence is hard, appears after the earlier span, is not negative-governed, and has affirmative/mixed-affirmative polarity with an independent-positive or unnegated-literal reason.

No sample ID, exact character position, or production text branch is used for selection.

## 6. Expected values unchanged

The OP06 text and its intended two-occurrence contract are unchanged. OP01--OP05, OP07--OP18, Phase D/E, first-mismatch behavior, and execution order are unchanged.

## 7. Production files unchanged

`semantic_boundary_taxonomy.py`, `evidence_constrained_explanation_controller_v1.py`, and `run_evidence_constrained_path_tests_v3.py` were not modified.

## 8. Execution performed

None. No Python import, harness, test, API, dry-run, replay, retrieval, or provider operation was executed.

## 9. Harness hashes before/after

- before: `0351b047e09c61788085fb0bcb79f861a07fc7f2e420d53f1544c5cc18c5b1ba`
- after: `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a`

## 10. First mismatch

The preceding rerun mismatch remains `C:OP06`: single-occurrence selector versus a two-occurrence contract. No new mismatch was sought because execution is prohibited.

## 11. Readiness decision

`ready_for_one_RC3_no_API_contract_validation_rerun_after_OP06_harness_correction_only`
