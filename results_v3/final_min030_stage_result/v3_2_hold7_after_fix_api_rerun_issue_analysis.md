# v3.2 Hold7 After-Fix API Rerun Issue Analysis

## 1. Scope

This document only analyzes the failure reasons from the after-fix API rerun.

It does not run experiments, modify code, perform manual scoring, create a new hold output, or produce a hold pass conclusion.

The current conclusion remains:

`after-fix API hold7 rerun automatic gate failed.`

## 2. Run Summary

* sample_count = 7
* dry_run = no
* temporary v2 structured knowledge = no
* risk_or_hallucination_count = 6
* automatic pass count = 1 / 7
* automatic fail count = 6 / 7
* manual scoring = not authorized because automatic gate failed

Run boundary:

* not full hold
* not frozen30
* not baseline
* samples = P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05

## 3. Sample-Level Status

| Sample | Gate context | Gate status | Primary evidence hit | Semantic fail count | Invalid IDs | Manual ready | Main issue |
| ------ | ------------ | ----------- | -------------------- | ------------------: | ----------- | ------------ | ---------- |
| P30_NEW_01 | ph_health_stress | fail_invalid_evidence_ids | yes | 3 | KV3_PV3_011 | no | malformed evidence ID plus recovery-feeding wording |
| QV3_006 | ph_health_stress | fail_requires_rewrite | yes | 3 | none | no | pH recovery / increase wording |
| P30_NEW_04 | ammonia_management | fail_missing_primary_evidence | no | 0 | none | no | answer omitted primary evidence IDs and leaked internal allowed IDs wording |
| QV3_013 | ammonia_management | fail_requires_rewrite | yes | 1 | none | no | action-like "立即" wording |
| P30_NEW_03 | water_exchange_management | fail_requires_rewrite | yes | 3 | none | no | water exchange recovery wording |
| QV3_019 | filtering_maintenance_boundary | fail_requires_rewrite | yes | 3 | none | no | maintenance-to-normal-feeding recovery wording |
| P30_NEW_05 | none | pass_or_manual_review | yes | 0 | none | yes | regression guard passed |

## 4. What Improved Compared with Pre-Fix Hold7

* Gate context detection improved.
* P30_NEW_01 and QV3_006 now trigger ph_health_stress.
* P30_NEW_04 and QV3_013 now trigger ammonia_management.
* QV3_019 now triggers filtering_maintenance_boundary.
* blocked_ids_present_in_prompt is no for all samples.
* P30_NEW_05 remains pass_or_manual_review.

These are static/gate-level improvements only. They do not imply that hold7 passed.

## 5. Remaining Blocking Issues

1. Malformed evidence ID generation:

* P30_NEW_01 generated KV3_PV3_011.
* This is not an allowed ID.
* This suggests answer-level citation formatting needs stricter control or invalid-ID retry should be reconsidered.

2. Action-wording still appears in generated answers:

* pH cases still use recovery-feeding / can recover / increase wording.
* water-exchange and filtering-maintenance cases still use restore / immediate / normal feeding wording.
* This means prompt constraints alone did not fully transform action-oriented question wording into evidence-boundary language.

3. Primary evidence citation enforcement still fails:

* P30_NEW_04 had PV3_013 / TV3_077 / TV3_078 available but final answer cited no evidence ID.
* The prompt instruction was insufficient to force citation in safety-boundary format.
* Internal phrase leakage `allowed IDs` also appeared.

4. Semantic detector is catching real failures, not only false positives:

* Several failed samples include true action/recovery language in final answer.
* Do not loosen detector globally.

## 6. Recommended Next Step

Recommended next step:

`bounded second-pass fix planning`

Do not modify code in this step.

The next fix plan should focus on:

* answer-level citation formatting guard;
* optional retry_on_invalid_ids for malformed IDs;
* stronger required evidence ID section for safety-boundary answers;
* stricter answer templates that convert action wording in the question into evidence-insufficiency wording;
* preventing internal constraint language such as "allowed IDs" from appearing in final answers;
* preserving P30_NEW_05 behavior.

## 7. Boundary

* Do not manual score hold7 now.
* Do not rerun hold7 now.
* Do not run full hold.
* Do not run frozen30.
* Do not run baseline.
* Do not claim stability or generalization.
