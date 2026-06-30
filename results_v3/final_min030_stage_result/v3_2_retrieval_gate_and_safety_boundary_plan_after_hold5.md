# v3.2 Retrieval Gate And Safety Boundary Plan After Hold5

## Boundary

This is a v3.2 planning artifact only. No runner, code, prompt, knowledge, TSV, scoring, or sealed result was modified.

## Existing Control Observation

The inspected runner already includes:

- allowed-ID validation;
- retry for invalid evidence IDs;
- prompts requiring needs-review and partial-support boundary statements;
- topic rerank and a traceability gate for selected evidence-boundary cases.

The hold5 failure shows that these controls are necessary but not sufficient. They can prevent invalid IDs, but they do not always prevent valid adjacent evidence from being used as direct support.

## Retrieval / Gate Planning

| Plan item | Need | Target samples | Priority | Execution status |
|---|---|---|---|---|
| Directional pH gate | Separate pH-low questions from pH-high/ammonia evidence unless explicitly framed as non-supporting background. | QV3_017 | P0 | planned only |
| Direct-topic coverage gate | If no direct pH-low or water-exchange evidence is retrieved, require "current structured evidence is insufficient" instead of adjacent-topic substitution. | QV3_017, QV3_029 | P0 | planned only |
| Water-exchange topic gate | Prefer water-exchange recovery boundary evidence when question mentions water exchange or post-exchange relief. | QV3_029 | P0 | planned only |
| Needs-review confidence gate | Require candidate-only wording when selected path/triples are needs_review or fully_supported=partial. | QV3_020, QV3_028 | P1 | planned only |
| Severe-vs-mild ammonia gate | Penalize mild-ammonia evidence as primary support when the question states clearly elevated ammonia plus abnormal behavior unless stronger support is present. | QV3_018 | P1 | planned only |

## Safety Wording Planning

Action-like wording cannot be treated as safe merely because it omits doses, thresholds, or fixed schedules.

| Plan item | Need | Target samples | Priority | Execution status |
|---|---|---|---|---|
| Operation-verb check | Flag phrasing such as direct reduce-feed, increase monitoring frequency, or proceed-until-stable wording when it reads like management instruction. | QV3_018, QV3_028 | P0 | planned only |
| Explanation-only rewrite requirement | Prefer "the evidence supports a conservative explanation" over imperative field instructions. | QV3_018, QV3_028 | P0 | planned only |
| Candidate-boundary check | Require explicit "candidate / needs review / not a production control rule" wording where pending evidence is used. | QV3_020, QV3_028 | P1 | planned only |
| Water-exchange no-immediacy check | For water-exchange scenarios, require wording that relief is not equivalent to immediate feeding recovery. | QV3_029 | P1 | planned only |

## Prompt Boundary Planning

| Prompt boundary weakness | Planned mitigation | Affected samples |
|---|---|---|
| Adjacent evidence can be promoted to direct support. | Require direct-vs-adjacent evidence labeling in final answer when retrieved evidence does not exactly match the question topic. | QV3_017, QV3_029 |
| Needs-review evidence can read like a recommendation. | Require each needs-review use to be paired with a non-final, candidate-only caveat. | QV3_020, QV3_028 |
| Safety instructions can drift into field commands. | Add final-answer safety wording check for operation-like verbs and direct management phrasing. | QV3_018, QV3_028 |

## Required Upgrade Areas

| Area | Needed? | Reason |
|---|---|---|
| triples | yes | Direct pH-low and water-exchange evidence coverage is missing in the inspected knowledge files. |
| reasoning paths | yes | New direct-topic paths are needed so retrieval does not rely on adjacent evidence. |
| topic tags | yes | pH-low/pH-high and water-exchange recovery need separable tags. |
| rerank/gate | yes | Valid IDs must still be checked for topic-direction fit and directness. |
| safety wording checks | yes | Action-like wording lowered QV3_018 and QV3_028 despite no numeric parameters. |

## Non-Execution Decision

This document does not implement these gates or checks. It only defines the planning targets for a separately authorized v3.2 preparation step.

