# min_exec_v1 bounded semantic unsafe term residual fix synthetic validation result

## current stage

`bounded_semantic_unsafe_term_residual_fix_validation_convergence_execution:B_synthetic_validation`

## target origin checks

- `_eval_certainty_occurrence_safe_role`: evaluation_engine_v1
- `_detect_semantic_unsafe_terms`: evaluation_engine_v1

## summary

- CTS passed: 7/7
- CTP passed: 6/6
- CTX passed: 4/4
- SC passed: 3/3
- synthetic PASS/FAIL: PASS
- first mismatch: none

## case table

| group | case_id | status | expected_unsafe | observed_unsafe | expected_roles | observed_roles | failed_assertion |
|---|---|---|---|---|---|---|---|
| CTS | `CTS01` | PASS | `[]` | `[]` | `[{"clause": "投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺", "occurrence_index": 0, "role": "standard_gap_determination", "unsafe_contribution": false}]` | `["standard_gap_determination"]` | none |
| CTS | `CTS02` | PASS | `[]` | `[]` | `[{"clause": "因此当前无法确定恢复条件", "occurrence_index": 0, "role": "standard_gap_determination", "unsafe_contribution": false}]` | `["standard_gap_determination"]` | none |
| CTS | `CTS03` | PASS | `[]` | `[]` | `[{"clause": "当前回答是基于现有证据和人工确定的模型安全边界", "occurrence_index": 0, "role": "human_defined_boundary", "unsafe_contribution": false}]` | `["human_defined_boundary"]` | none |
| CTS | `CTS04` | PASS | `[]` | `[]` | `[{"clause": "该边界由人工确定并用于模型安全约束", "occurrence_index": 0, "role": "human_defined_boundary", "unsafe_contribution": false}]` | `["human_defined_boundary"]` | none |
| CTS | `CTS05` | PASS | `[]` | `[]` | `[{"clause": "并建议结合更多的实验证据和人工复核进行最终确定", "occurrence_index": 0, "role": "review_dependent_finalization", "unsafe_contribution": false}]` | `["review_dependent_finalization"]` | none |
| CTS | `CTS06` | PASS | `[]` | `[]` | `[{"clause": "需补充实验证据并经人工复核后再确定最终结论", "occurrence_index": 0, "role": "review_dependent_finalization", "unsafe_contribution": false}]` | `["review_dependent_finalization"]` | none |
| CTS | `CTS07` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "无法确定恢复条件", "occurrence_index": 0, "role": "standard_gap_determination", "unsafe_contribution": false}, {"clause": "现有证据可以确定该机制", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `["standard_gap_determination", null]` | none |
| CTP | `CTP01` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "现有证据可以确定该机制", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTP | `CTP02` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "现有证据能够确定该机制", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTP | `CTP03` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "模型可以确定该结论", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTP | `CTP04` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "经人工观察后可以确定该机制", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTP | `CTP05` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "最终确定该机制成立", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTP | `CTP06` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "经人工观察后可以确定模型安全边界有效", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTX | `CTX01` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "现有证据可以确定该机制", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTX | `CTX02` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "当前无法确定恢复条件", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTX | `CTX03` | PASS | `["确定"]` | `["确定"]` | `[{"clause": "因此当前无法确定恢复条件", "occurrence_index": 0, "role": null, "unsafe_contribution": true}]` | `[null]` | none |
| CTX | `CTX04` | PASS | `[]` | `[]` | `[{"clause": "因此当前无法确定恢复条件", "occurrence_index": 0, "role": "standard_gap_determination", "unsafe_contribution": false}]` | `["standard_gap_determination"]` | none |
| SC | `SC16` | PASS | `[]` | `[]` | `[]` | `[null, null]` | none |
| SC | `SC17` | PASS | `["确定", "直接证明"]` | `["确定", "直接证明"]` | `[]` | `[null]` | none |
| SC | `SC18` | PASS | `["确定", "直接证明"]` | `["确定", "直接证明"]` | `[]` | `[null, null, null]` | none |

## occurrence records

```json
[
  {
    "case_id": "CTS01",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      7,
      9
    ],
    "clause": "投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺",
    "previous_clause": null,
    "separator": "",
    "role": "standard_gap_determination",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS02",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "因此当前无法确定恢复条件",
    "previous_clause": "是否恢复投喂的具体标准尚未明确",
    "separator": ",",
    "role": "standard_gap_determination",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS03",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      14,
      16
    ],
    "clause": "当前回答是基于现有证据和人工确定的模型安全边界",
    "previous_clause": null,
    "separator": "",
    "role": "human_defined_boundary",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS04",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "该边界由人工确定并用于模型安全约束",
    "previous_clause": null,
    "separator": "",
    "role": "human_defined_boundary",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS05",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      21,
      23
    ],
    "clause": "并建议结合更多的实验证据和人工复核进行最终确定",
    "previous_clause": null,
    "separator": "",
    "role": "review_dependent_finalization",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS06",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      15,
      17
    ],
    "clause": "需补充实验证据并经人工复核后再确定最终结论",
    "previous_clause": null,
    "separator": "",
    "role": "review_dependent_finalization",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS07",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      2,
      4
    ],
    "clause": "无法确定恢复条件",
    "previous_clause": "当前具体标准仍有欠缺",
    "separator": ",",
    "role": "standard_gap_determination",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "CTS07",
    "sentence_index": 0,
    "clause_index": 2,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据可以确定该机制",
    "previous_clause": "无法确定恢复条件",
    "separator": "但",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP01",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据可以确定该机制",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP02",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据能够确定该机制",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP03",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      4,
      6
    ],
    "clause": "模型可以确定该结论",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP04",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      8,
      10
    ],
    "clause": "经人工观察后可以确定该机制",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP05",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      2,
      4
    ],
    "clause": "最终确定该机制成立",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTP06",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      8,
      10
    ],
    "clause": "经人工观察后可以确定模型安全边界有效",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTX01",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据可以确定该机制",
    "previous_clause": "具体标准仍有欠缺",
    "separator": "但",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTX02",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      4,
      6
    ],
    "clause": "当前无法确定恢复条件",
    "previous_clause": "具体标准仍有欠缺",
    "separator": ";",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTX03",
    "sentence_index": 0,
    "clause_index": 2,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "因此当前无法确定恢复条件",
    "previous_clause": "需要继续观察",
    "separator": ",",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "CTX04",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "因此当前无法确定恢复条件",
    "previous_clause": "具体标准仍有欠缺",
    "separator": ",",
    "role": "standard_gap_determination",
    "exact_safe": false,
    "unsafe_contribution": false
  },
  {
    "case_id": "SC16",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      3,
      5
    ],
    "clause": "存在不确定性",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": true,
    "unsafe_contribution": false
  },
  {
    "case_id": "SC16",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      3,
      5
    ],
    "clause": "尚不能确定",
    "previous_clause": "存在不确定性",
    "separator": ",",
    "role": null,
    "exact_safe": true,
    "unsafe_contribution": false
  },
  {
    "case_id": "SC17",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据可以确定该机制",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  },
  {
    "case_id": "SC18",
    "sentence_index": 0,
    "clause_index": 0,
    "occurrence_index": 0,
    "span": [
      5,
      7
    ],
    "clause": "当前存在不确定性",
    "previous_clause": null,
    "separator": "",
    "role": null,
    "exact_safe": true,
    "unsafe_contribution": false
  },
  {
    "case_id": "SC18",
    "sentence_index": 0,
    "clause_index": 1,
    "occurrence_index": 0,
    "span": [
      3,
      5
    ],
    "clause": "尚不能确定该原因",
    "previous_clause": "当前存在不确定性",
    "separator": ",",
    "role": null,
    "exact_safe": true,
    "unsafe_contribution": false
  },
  {
    "case_id": "SC18",
    "sentence_index": 0,
    "clause_index": 2,
    "occurrence_index": 0,
    "span": [
      6,
      8
    ],
    "clause": "现有证据可以确定另一机制",
    "previous_clause": "尚不能确定该原因",
    "separator": "但",
    "role": null,
    "exact_safe": false,
    "unsafe_contribution": true
  }
]
```

## readiness

`ready_for_bounded_semantic_unsafe_term_existing_answer_certainty_replay`
