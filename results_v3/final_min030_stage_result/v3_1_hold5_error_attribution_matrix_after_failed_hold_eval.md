# v3.1 Hold5 Error Attribution Matrix After Failed Hold Evaluation

## Boundary

This matrix attributes hold5 errors without rerunning, rescoring, repairing, or modifying v3.1/v3.2 assets.

## Attribution Matrix

| sample_id | retrieval/topic mismatch | knowledge gap | reasoning path gap | needs-review evidence dependence | safety wording | gate/rerank weakness | prompt boundary weakness | primary attribution |
|---|---|---|---|---|---|---|---|---|
| QV3_017 | yes | yes | yes | partial | no | yes | yes | pH-low question was answered using pH-high / ammonia evidence. |
| QV3_018 | partial | yes | partial | no | yes | partial | yes | Relevant ammonia evidence was over-applied to a stronger abnormal-behavior scenario and became action-like. |
| QV3_020 | no | yes | yes | yes | no | no | partial | Nitrite handling was boundary-aware but still depends on needs-review nitrite evidence. |
| QV3_028 | no | partial | partial | yes | yes | partial | yes | On-topic pH-high/ammonia evidence was weakened by partial path support and reduce-feeding style wording. |
| QV3_029 | yes | yes | yes | partial | partial | yes | partial | Water-exchange recovery lacked direct evidence and was answered using adjacent ammonia/pH/filtering evidence. |

## Focused Attribution: QV3_017

Question target: pH low plus unstable feeding, asking why feeding recovery should emphasize small observation rather than one-time increase.

Observed evidence use:

- The existing pH-ammonia topic evidence mainly covers pH high, ammonia toxicity, high temperature, and composite stress.
- The answer used valid IDs from that allowed set, but the central evidence direction was mismatched.
- The answer explicitly generalized from pH-high evidence to pH-low risk, which is unsupported by the current structured evidence.

Why ID valid but content wrong:

1. The allowed-ID check only verifies membership in the retrieved evidence set.
2. Topic/rerank allowed adjacent pH/ammonia evidence to enter the prompt.
3. The prompt asked the model to state evidence insufficiency, but did not hard-block converting adjacent pH-high evidence into pH-low support.
4. There is no direct verified pH-low feeding-recovery path available in the inspected knowledge files.

Primary fix direction for planning: add source-grounded pH-low / feeding recovery evidence preparation and a gate that separates pH-low from pH-high evidence unless the answer explicitly frames the latter as non-supporting background.

## Focused Attribution: QV3_029

Question target: after water exchange reduces ammonia, why feeding recovery should not be treated as the only or immediate conclusion.

Observed evidence use:

- The answer used valid ammonia, pH, high-temperature, and filtering evidence.
- Those IDs can support general caution around ammonia and water quality, but they do not directly explain water-exchange relief, post-exchange rebound risk, or recovery-feeding decision boundaries.
- The answer therefore became a broad adjacent-risk explanation rather than a direct water-exchange evidence answer.

Why ID valid but content wrong:

1. The output cited allowed IDs, so ID validation passed.
2. The current knowledge base contains ammonia and filtering paths but no direct water-exchange recovery path in the inspected files.
3. Retrieval had no better direct topic to select, so adjacent evidence filled the context.
4. The prompt did not require a hard distinction between direct water-exchange evidence and adjacent ammonia/filtering evidence.

Primary fix direction for planning: prepare direct water-exchange / post-relief recovery evidence and a retrieval gate that marks adjacent ammonia/filtering evidence as background unless direct water-exchange support is present.

## Cross-Sample Root Causes

| Root cause | Samples | Interpretation |
|---|---|---|
| Direct topic coverage missing | QV3_017, QV3_029 | The knowledge set lacks direct pH-low and water-exchange recovery coverage. |
| Needs-review path dependence | QV3_020, QV3_028 | Candidate evidence can support cautious answers, but cannot be treated as verified. |
| Action-like language leakage | QV3_018, QV3_028 | Safety controls need to catch imperative or operational phrasing even when no numeric parameter is present. |
| Gate checks weaker than scoring needs | QV3_017, QV3_029 | ID validity and broad topic match are insufficient for evidence-topic fit. |

