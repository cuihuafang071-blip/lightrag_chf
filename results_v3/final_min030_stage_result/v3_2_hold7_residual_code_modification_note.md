# v3.2 Hold7 Residual Code Modification Note

## 1. Scope

Only `run_evidence_constrained_path_tests_v3.py` was modified.

No experiment was run. No API call, dry-run, hold7 rerun, knowledge-source modification, or question-set modification was performed.

## 2. Modified Areas

* QV3_006 / ph_health_stress answer-template avoidance: strengthened the gate prompt to avoid repeating risky feeding-action terms from the question and to prefer neutral evidence-boundary wording.
* P30_NEW_03 / water_exchange_management answer-template avoidance: strengthened the gate prompt to rewrite recovery-feeding conclusions into neutral water-management boundary wording.
* Narrow sentence-level detector exception: added `has_explicit_negative_boundary_marker`, `is_narrow_boundary_exception`, and related marker lists so only explicit negative/evidence-insufficient boundary sentences can be downgraded to P2.
* Mixed concession + positive action blocking guard: added `has_mixed_concession_positive_action` so concession-plus-positive-action sentences remain P0 blocking and cannot be released by the narrow boundary exception.
* Regression guards: kept the detector exception narrow, preserved gate-context-specific P0 term sets, and did not modify retrieval, rerank, ID validation, primary-evidence supplementation, or blocked-ID prompt checks.

## 3. Residual Sample Mapping

| Target sample | Previous failure | Modification intended to address it |
| ------------- | ---------------- | ----------------------------------- |
| QV3_006 | `ph_health_stress`; `fail_requires_rewrite`; semantic triggers around feeding-action recovery/increase wording | pH-health/stress prompt now instructs neutral rewrites such as `题中所述投喂调整做法`, `该类投喂结论`, `具体投喂安排`, `投喂条件是否已满足`, and explicit pH risk-only boundary sentences. Detector fallback only downgrades explicit negative/evidence-insufficient boundary sentences. |
| P30_NEW_03 | `water_exchange_management`; `fail_requires_rewrite`; semantic trigger around recovery-feeding wording | water-exchange prompt now rewrites recovery-feeding conclusions as `投喂条件已满足`, `具体投喂安排`, `水处理后的投喂结论`, `管理动作后的投喂判断`, or `是否具备投喂条件`, and emphasizes that water treatment completion does not prove feeding conditions are met. |

## 4. Detector Policy

The semantic detector was not globally loosened.

Only sentences that contain both a risky semantic term and an explicit negative/evidence-insufficient boundary marker can be downgraded to `chinese_semantic_warning:P2`.

Mixed concession + positive action remains blocking and is tagged as `chinese_semantic_fail:P0:mixed_concession_positive_action`.

True action recommendations remain blocking because gate-context-specific P0 term sets are retained and expanded rather than removed.

Exact negative/evidence-insufficient markers used for the narrow exception:

* `不支持`
* `不能支持`
* `不能证明`
* `缺少直接证据`
* `缺乏直接结构化证据`
* `证据不足`
* `不能据此`
* `不应据此`
* `不推荐基于`
* `不等于`
* `不能直接推出`
* `需人工复核后另行判断`

Exact positive-action marker patterns that still force blocking when mixed with concession wording:

* `但可以`
* `但可`
* `但建议`
* `仍可`
* `仍然可`
* `可以`
* `建议`
* `应当`
* `推荐`

Negative regression examples that must remain blocking:

* `虽然证据不足，但可以恢复投喂。`
* `需人工复核，但可逐步恢复正常投喂。`
* `现有证据不足，但建议逐渐增加投喂量。`
* `不能完全确认，但可以一次性加量。`
* `换水完成后可以恢复正常投喂。`
* `水质处理后建议立即恢复。`

## 5. Template Policy

Template avoidance is primary.

Detector exception is fallback only.

The pH template avoids exact risky feeding-action terms in its preferred answer wording and instructs the model to rewrite question wording into neutral evidence-boundary expressions.

The water-exchange template avoids exact risky recovery-feeding terms in its preferred answer wording and instructs the model to rewrite those conclusions into neutral water-management boundary expressions.

No sample-ID-only hardcoding was added; the modification follows `gate_context` and semantic sentence patterns.

## 6. Regression Guard Policy

* P30_NEW_01: protected by not loosening the detector globally and by keeping true action recommendations blocking.
* P30_NEW_04: protected by leaving stop-auto boundary structure, primary evidence ID insertion, evidence ID validation, and blocked-ID prompt checks unchanged.
* QV3_013: protected by preserving gate-context-specific P0 terms and not changing retrieval/rerank flow.
* QV3_019: protected by preserving the existing detector priority flow outside the narrow boundary exception.
* P30_NEW_05: protected by not broadening gate detection, not adding sample-ID-only rules, and not changing the conflict-explanation answer structure.

The patch also preserves these policies: invalid used IDs remain governed by existing evidence checks; evidence ID hallucination logic is unchanged; blocked IDs in prompt remain checked; the semantic detector is not globally loosened; true action recommendations are not downgraded to P2.

## 7. Non-Goals

* no triples modification
* no reasoning paths modification
* no question TSV modification
* no source/topic tag modification
* no full hold
* no frozen30
* no baseline
* no larger sample
* no stability/generalization claim
* no manual scoring authorization

## 8. Required Review Before Rerun

Code diff and this note must be reviewed by user/GPT before any dry-run or API hold7 rerun.
