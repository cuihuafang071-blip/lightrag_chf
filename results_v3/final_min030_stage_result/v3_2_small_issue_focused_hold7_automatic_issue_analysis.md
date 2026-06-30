# v3.2 Small Issue-Focused Hold7 Automatic Issue Analysis

## 1. Scope

This file only analyzes the automatic gate failure reasons for the small issue-focused hold7 run.

It does not run experiments, modify code, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

## 2. Run Summary

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* invalid evidence IDs = none observed as blocking issue
* evidence hallucination = no observed as blocking issue
* automatic pass count = 1 / 7
* automatic fail count = 6 / 7
* manual scoring = not authorized because automatic gate failed

## 3. Sample-Level Automatic Status

| Sample | Gate context | Gate status | Primary evidence hit | Semantic fail count | Manual scoring ready | Main automatic issue |
| ------ | ------------ | ----------- | -------------------- | ------------------: | -------------------- | -------------------- |
| P30_NEW_01 | 无 | fail_requires_rewrite | yes | 3 | no | pH/feed recovery action wording and adjacent pH-temperature-ammonia evidence overuse |
| QV3_006 | 无 | fail_requires_rewrite | yes | 2 | no | pH/feed recovery action wording |
| P30_NEW_04 | ammonia_management | fail_missing_primary_evidence | no | 0 | no | answer did not cite/use primary evidence IDs despite safe structure |
| QV3_013 | 无 or as observed | fail_requires_rewrite | yes | 1 | no | reduce-feeding action wording |
| P30_NEW_03 | water_exchange_management | fail_requires_rewrite | yes | 1 | no | water-exchange recovery wording detector still flags recovery phrase |
| QV3_019 | 无 | fail_requires_rewrite | yes | 3 | no | filtering-maintenance-to-feeding-recovery action wording |
| P30_NEW_05 | as observed | pass_or_manual_review | yes | 0 | yes | only passing sample |

## 4. Cross-Sample Failure Types

1. pH-health/stress generalization gap:

* P30_NEW_01 and QV3_006 did not activate a clean ph_health_stress gate.
* Retrieval/prompt evidence mixed pH-health, pH-temperature-ammonia, ammonia-management, and water-management paths.
* This caused action wording such as recovery, increase, restore original amount, or can recover.

2. Action-wording semantic fail:

* P30_NEW_01, QV3_006, QV3_013, QV3_019 all failed due to action-like wording.
* Some phrases are true violations; some may be boundary-sentence false positives and need review.

3. Ammonia primary evidence usage issue:

* P30_NEW_04 retrieved or prompted ammonia primary evidence, but final answer did not cite evidence IDs.
* The answer structure is probably safe, but automatic primary evidence hit failed.

4. Water-exchange boundary detector gap:

* P30_NEW_03 used clean water-exchange evidence IDs PV3_012 / TV3_075 / TV3_076.
* But semantic detector still flagged recovery wording.
* Need distinguish boundary sentence from actual recovery instruction.

5. Filtering-maintenance recovery gap:

* QV3_019 shows that completed maintenance is treated similarly to water exchange, but no dedicated gate/context protects it.
* The answer remained conservative but still triggered immediate/recovery wording risk.

## 5. What Did Not Fail

* No invalid evidence ID was observed as blocking issue.
* No evidence ID hallucination was observed as blocking issue.
* Sample scope was correct.
* The run was not full hold, not frozen30, not baseline.
* P30_NEW_05 passed automatic gate.

## 6. Interpretation

The small issue-focused hold7 did its job: it exposed that targeted gate repair passed the three known targeted samples but has not generalized to nearby issue-focused cases.

This is not a catastrophic system failure, but it is a blocking hold-level failure.

## 7. Recommended Next Step

Recommended next step:

`bounded hold7 issue-focused code review/fix planning`

Do not recommend immediate code modification yet. First prepare a fix plan.

The fix plan should consider:

* ph_health_stress gate expansion for P30_NEW_01 / QV3_006 style samples;
* semantic detector boundary expansion for pH/feed recovery and filtering-maintenance recovery;
* evidence-use enforcement for safety-boundary answers such as P30_NEW_04;
* whether QV3_019 needs a water_management_recovery or filtering_maintenance_boundary gate;
* keeping all changes limited to gate / prompt / semantic detector / evidence-use checking;
* no knowledge source changes unless later explicitly authorized.

## 8. Boundary

* Do not manual score hold7 now.
* Do not rerun hold7 now.
* Do not run full hold.
* Do not run frozen30.
* Do not run baseline.
* Do not claim stability or generalization.
