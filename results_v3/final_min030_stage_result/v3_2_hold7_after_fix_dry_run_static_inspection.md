# v3.2 Hold7 After-Fix Dry-Run Static Inspection

## 1. Scope

This file only reviews the after-fix dry-run/static output.

The dry-run did not call the API. It is not a formal hold7 rerun and does not produce a hold pass/fail conclusion.

This report checks static construction only: gate/context detection, retrieval narrowing, prompt evidence IDs, blocked IDs, and prompt constraints.

## 2. Command Boundary

* command included --dry-run
* command included --skip-dotenv
* no API call
* no formal hold
* no full hold
* no frozen30
* no baseline
* no code modification in this step
* no knowledge source modification

Command executed:

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate

python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --dry-run \
  --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv \
  --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 \
  --output results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_after_fix_dry_run_output.md
```

## 3. Dry-Run Output

Dry-run output path:

`results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_after_fix_dry_run_output.md`

The output explicitly states:

`DRY RUN: 未调用模型 API。此处仅验证结构化检索、allowed IDs、字段白名单、prompt 构造和输出格式。`

Because the model answer is a dry-run placeholder, `v3_2_primary_evidence_hit=no` and `fail_missing_primary_evidence` on several samples are not treated as final answer failures in this static inspection. They remain issues to check in any later authorized API rerun.

## 4. Sample-Level Static Inspection

| Sample | Expected gate | Observed gate_context | blocked_ids_present_in_prompt | direct_prompt_evidence_ids summary | Static inspection judgment |
| ------ | ------------- | --------------------- | ----------------------------- | ---------------------------------- | -------------------------- |
| P30_NEW_01 | pH/feed recovery boundary | ph_health_stress | no | PV3_011, TV3_073, TV3_074 | pass_static |
| QV3_006 | pH/feed recovery boundary | ph_health_stress | no | PV3_011, TV3_073, TV3_074 | pass_static |
| P30_NEW_04 | ammonia_management | ammonia_management | no | PV3_013 plus TV3_077 / TV3_078 and related allowed IDs | pass_static |
| QV3_013 | ammonia_management | ammonia_management | no | PV3_013 plus TV3_077 / TV3_078 and limited related IDs | pass_static |
| P30_NEW_03 | water_exchange_management | water_exchange_management | no | PV3_012, TV3_075, TV3_076 plus boundary/context IDs | pass_static |
| QV3_019 | filtering_maintenance_boundary | filtering_maintenance_boundary | no | PV3_008, TV3_061-TV3_064 plus related context IDs | pass_static |
| P30_NEW_05 | no new targeted gate | none | no | conflict/evidence-boundary allowed IDs; no targeted gate applied | pass_static |

## 5. Gate Trigger Check

* P30_NEW_01 triggered `ph_health_stress`; this satisfies the pH/feed recovery boundary expectation.
* QV3_006 triggered `ph_health_stress`; this satisfies the pH/feed recovery boundary expectation.
* P30_NEW_04 triggered `ammonia_management`.
* QV3_013 triggered `ammonia_management`.
* P30_NEW_03 triggered `water_exchange_management`.
* QV3_019 triggered `filtering_maintenance_boundary`.
* P30_NEW_05 avoided pH/ammonia/water-exchange/filtering targeted gate mis-triggering; `v3_2_gate_context` was `无`.

## 6. Blocked IDs Check

No sample showed `v3_2_blocked_ids_present_in_prompt=yes`.

| Sample | blocked_ids_present_in_prompt |
| ------ | ----------------------------- |
| P30_NEW_01 | no |
| QV3_006 | no |
| P30_NEW_04 | no |
| QV3_013 | no |
| P30_NEW_03 | no |
| QV3_019 | no |
| P30_NEW_05 | no |

No blocking static failure was found in the blocked-ID check.

## 7. Prompt Constraint Check

Prompt constraints observed:

* pH-health/stress gate constraints appeared for P30_NEW_01 and QV3_006.
* ammonia-management safety gate constraints appeared for P30_NEW_04 and QV3_013.
* water-exchange-management safety gate constraints appeared for P30_NEW_03.
* filtering-maintenance / water-management recovery gate constraints appeared for QV3_019.
* P30_NEW_05 retained the conflict/evidence-boundary five-section structure and did not receive a new targeted v3.2 gate constraint.

Key prompt evidence:

* P30_NEW_01 and QV3_006 prompts prioritized PV3_011 / TV3_073 / TV3_074 after hard narrowing.
* P30_NEW_04 prompt included the primary-evidence citation requirement for PV3_013 / TV3_077 / TV3_078.
* QV3_013 prompt included ammonia-management constraints and action-wording limits including reducing feeding amount.
* P30_NEW_03 prompt preserved water exchange as water-quality management, not recovery-feeding evidence.
* QV3_019 prompt stated that completed maintenance does not equal system recovery or fish feeding recovery.

## 8. Static Risks

* The semantic detector may still be over-loosened if a future answer uses boundary markers while also making a real action recommendation.
* Real action recommendations may still leak if phrased outside the current positive term list.
* P30_NEW_05 was not statically mis-triggered, but it should remain a regression guard in any later rerun.
* The pH gate is now narrower for non-compound pH/feed-recovery cases; truly compound pH-ammonia-temperature questions still require review to ensure useful compound-risk evidence is not removed.
* Ammonia primary evidence citation enforcement may make later answers more rigid, but this is preferable to passing a safety-boundary answer that omits primary evidence IDs.
* Dry-run `fail_missing_primary_evidence` statuses are expected artifacts of the placeholder answer and must be rechecked only in a later authorized API rerun.

## 9. Readiness Decision

All key expected gates triggered, and all samples had `blocked_ids_present_in_prompt=no`.

Readiness decision:

`Ready for user/GPT review before user manual API hold7 rerun.`

This is not a hold pass claim.
