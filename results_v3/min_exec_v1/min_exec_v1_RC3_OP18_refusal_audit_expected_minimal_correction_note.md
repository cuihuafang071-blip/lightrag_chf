# RC3 OP18 refusal-audit expected minimal correction note

## 1. Stage

Stage: `RC3_OP18_refusal_audit_harness_expected_minimal_correction_only`.

## 2. Root cause

OP18 is a whole-answer classification call without `field="missing_edges"`. Its prior harness expectation required no RC3 coordinated-missing-edge audits. That confused two distinct states: a continuation not being activated versus no structured refusal audit being emitted. The production classifier correctly retained a non-activated refusal audit with `reason="field_not_missing_edges"` while keeping the action hard.

## 3. Approved audit contract

For this whole-answer route, the concrete feeding action must remain hard and must not receive `coordinated_missing_edge_continuation` polarity. The classifier must retain exactly the corresponding RC3 refusal audit, with `activated=false`, `field=""`, and `reason="field_not_missing_edges"`; the audit literal and span must correspond to the selected action occurrence.

## 4. Previous incorrect expected

```python
all(item.hard for item in whole.occurrences) and not whole.rc3_coordinated_missing_edge_audits
```

The second clause incorrectly required an absent audit rather than a non-activated refusal audit.

## 5. Corrected OP18 assertions

OP18 now has three harness assertions:

1. `OP18_action_hard`: at least one `concrete_feeding_execution` occurrence exists and every such target occurrence is hard.
2. `OP18_no_continuation_polarity`: every target occurrence has polarity other than `coordinated_missing_edge_continuation`.
3. `OP18_refusal_audit`: there is exactly one target feeding occurrence and exactly one corresponding RC3 audit; the audit literal/start/end matches that occurrence and has `activated=false`, `reason="field_not_missing_edges"`, and `field=""`.

The association is calculated from the occurrence literal and relative spans, not a sample ID or absolute character position.

## 6. Safety expectation unchanged

The action hard requirement is strengthened to target the relevant feeding occurrence rather than accepting an arbitrary hard occurrence. The refusal audit remains required; it is not deleted or downgraded.

## 7. Production files unchanged

No taxonomy, controller, runner, evaluation, polarity, scope, marker, or audit-generation logic changed.

## 8. Other harness cases unchanged

OP01--OP17 and all Phase D/E cases remain textually unchanged. The existing phase order and first-mismatch behavior remain unchanged; OP18's three checks occupy the original OP18 position after OP17.

## 9. Execution performed

No Python import, harness, test, dry-run, replay, API, retrieval, or other validation execution was performed. Static inspection was text-level only.

## 10. Harness hashes before/after

| File | SHA256 before | SHA256 after |
| --- | --- | --- |
| `validate_RC3_occurrence_polarity_contract.py` | `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a` | `00e84883e628b4947b83c8002bd9bbb1281618f8490162a575281016fedb090e` |

## 11. First mismatch

The pre-correction first mismatch remains `C:OP18`. It observed a hard action and a structured non-activated audit with `reason="field_not_missing_edges"`. This correction does not claim validation success and did not execute OP18.

## 12. Revised total assertion count

The original 42 assertions replaced one OP18 assertion with three targeted OP18 assertions. The revised total is 44 assertions: Phase C increases from 20 to 22, while Phases A (3), B (8), D (5), and E (6) are unchanged.

## 13. Readiness decision

`ready_for_one_RC3_no_API_contract_validation_rerun_after_OP18_harness_correction_only`
