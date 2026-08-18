## SER01

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 29,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 25
    },
    {
      "alias_map_member": true,
      "end": 178,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 174
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[E1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  }
}
```

## SER02

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [
    "malformed_alias_surface"
  ],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [
    {
      "alias_map_member": false,
      "end": 31,
      "kind": "nested_bracket_alias",
      "parsed_alias": "",
      "raw_surface": "[[E1]]",
      "start": 25
    }
  ],
  "occurrences": [
    {
      "alias_map_member": false,
      "end": 31,
      "kind": "nested_bracket_alias",
      "parsed_alias": "",
      "raw_surface": "[[E1]]",
      "start": 25
    },
    {
      "alias_map_member": true,
      "end": 180,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 176
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]"
  ],
  "valid_occurrence_stream": [
    "[E1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [[E1]]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [[E1]]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [[E1]]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [[E1]]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  }
}
```

## SER03

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 29,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 25
    },
    {
      "alias_map_member": true,
      "end": 77,
      "kind": "exact_local_alias",
      "parsed_alias": "[P1]",
      "raw_surface": "[P1]",
      "start": 73
    },
    {
      "alias_map_member": true,
      "end": 110,
      "kind": "exact_local_alias",
      "parsed_alias": "[P1]",
      "raw_surface": "[P1]",
      "start": 106
    },
    {
      "alias_map_member": true,
      "end": 151,
      "kind": "exact_local_alias",
      "parsed_alias": "[P1]",
      "raw_surface": "[P1]",
      "start": 147
    },
    {
      "alias_map_member": true,
      "end": 172,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 168
    },
    {
      "alias_map_member": true,
      "end": 178,
      "kind": "exact_local_alias",
      "parsed_alias": "[P1]",
      "raw_surface": "[P1]",
      "start": 174
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]",
    "[P1]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[P1]",
    "[P1]",
    "[P1]",
    "[E1]",
    "[P1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [
    {
      "expectation_key": "missing:p1:1",
      "path_alias": "[P1]",
      "path_id": "PV3_001",
      "raw_metadata": "低温与摄食之间缺少直接边",
      "relation_class": "missing",
      "source_anchor": "低温",
      "target_anchor": "摄食",
      "topic": "低温与摄食下降"
    }
  ],
  "support_state_expectations": [
    {
      "aliases": [
        "[P1]"
      ],
      "canonical_ids": [
        "PV3_001"
      ],
      "expectation_key": "support:p1",
      "required_disclosure_roles": [
        "unsupported",
        "missing_edge",
        "human_review"
      ],
      "support_state": "partial_needs_review",
      "topic": "低温与摄食下降"
    }
  ]
}
```

#### relation_licenses_json

```json
[
  {
    "alias": "[E1]",
    "canonical_id": "TV3_001",
    "composition_licensed": false,
    "constituent_relation_keys": [],
    "evidence_kind": "triple",
    "object": "健康风险",
    "object_type": "风险状态",
    "provenance_origin": "serialization_fixture",
    "relation_class": "risk_association",
    "relation_key": "ser:e1",
    "relation_label": "风险关联",
    "scope_role": "primary",
    "subject": "水质风险",
    "subject_type": "风险状态",
    "support_state": "full",
    "topic": "水质风险"
  },
  {
    "alias": "[P1]",
    "canonical_id": "PV3_001",
    "composition_licensed": false,
    "constituent_relation_keys": [],
    "evidence_kind": "reasoning_path",
    "object": "摄食下降",
    "object_type": "摄食状态",
    "provenance_origin": "synthetic",
    "relation_class": "path_composition",
    "relation_key": "r:p1",
    "relation_label": "path_composition",
    "scope_role": "primary",
    "subject": "低温状态",
    "subject_type": "环境状态",
    "support_state": "partial_needs_review",
    "topic": "低温与摄食下降"
  }
]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [
          "ser:e1"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "水质风险"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "水质风险 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [
          "摄食下降",
          "低温与摄食下降",
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "低温与摄食下降仅作受限解释 [P1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "missing_edges",
        "matched_anchors": [
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "低温与摄食之间缺少直接边 [P1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "human_review_boundary",
        "matched_anchors": [
          "摄食下降",
          "低温与摄食下降",
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "低温与摄食下降需人工复核 [P1]"
      }
    ],
    "unbound_material_units": []
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [
          "ser:e1"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "水质风险"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "水质风险 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [
          "摄食下降",
          "低温与摄食下降",
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "低温与摄食下降仅作受限解释 [P1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "missing_edges",
        "matched_anchors": [
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "低温与摄食之间缺少直接边 [P1]"
      },
      {
        "alias_occurrence_stream": [
          "[P1]"
        ],
        "bound_relation_keys": [
          "r:p1"
        ],
        "field": "human_review_boundary",
        "matched_anchors": [
          "摄食下降",
          "低温与摄食下降",
          "低温"
        ],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "低温与摄食下降需人工复核 [P1]"
      }
    ],
    "unbound_material_units": []
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [
      "support:p1",
      "missing:p1:1"
    ],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [
      "support:p1",
      "missing:p1:1"
    ],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [
      "水质风险 [E1]"
    ],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [
      "水质风险 [E1]"
    ],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  }
}
```

## SER04

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 37,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 33
    },
    {
      "alias_map_member": true,
      "end": 57,
      "kind": "exact_local_alias",
      "parsed_alias": "[E2]",
      "raw_surface": "[E2]",
      "start": 53
    },
    {
      "alias_map_member": true,
      "end": 206,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 202
    },
    {
      "alias_map_member": true,
      "end": 212,
      "kind": "exact_local_alias",
      "parsed_alias": "[E2]",
      "raw_surface": "[E2]",
      "start": 208
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]",
    "[E2]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[E2]",
    "[E1]",
    "[E2]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[
  {
    "alias": "[E1]",
    "canonical_id": "TV3_001",
    "composition_licensed": false,
    "constituent_relation_keys": [],
    "evidence_kind": "triple",
    "object": "健康风险",
    "object_type": "风险状态",
    "provenance_origin": "serialization_fixture",
    "relation_class": "risk_association",
    "relation_key": "ser:r1",
    "relation_label": "风险关联",
    "scope_role": "primary",
    "subject": "pH异常",
    "subject_type": "水质指标",
    "support_state": "full",
    "topic": "pH风险"
  },
  {
    "alias": "[E2]",
    "canonical_id": "TV3_002",
    "composition_licensed": false,
    "constituent_relation_keys": [],
    "evidence_kind": "triple",
    "object": "摄食下降",
    "object_type": "摄食状态",
    "provenance_origin": "serialization_fixture",
    "relation_class": "risk_association",
    "relation_key": "ser:r2",
    "relation_label": "风险关联",
    "scope_role": "adjacent",
    "subject": "低温状态",
    "subject_type": "环境状态",
    "support_state": "full",
    "topic": "低温摄食"
  }
]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [
          "ser:r1"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "pH异常",
          "摄食下降"
        ],
        "material": true,
        "relation_class": "causal",
        "role": "supported",
        "text": "pH异常 导致 摄食下降 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[E2]"
        ],
        "bound_relation_keys": [
          "ser:r2"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "低温状态",
          "摄食下降"
        ],
        "material": true,
        "relation_class": "risk_association",
        "role": "supported",
        "text": "低温状态 风险关联 摄食下降 [E2]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [
          "ser:r1"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "pH异常",
          "摄食下降"
        ],
        "material": true,
        "relation_class": "causal",
        "role": "supported",
        "text": "pH异常 导致 摄食下降 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[E2]"
        ],
        "bound_relation_keys": [
          "ser:r2"
        ],
        "field": "evidence_supported",
        "matched_anchors": [
          "低温状态",
          "摄食下降"
        ],
        "material": true,
        "relation_class": "risk_association",
        "role": "supported",
        "text": "低温状态 风险关联 摄食下降 [E2]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [
      "pH异常 导致 摄食下降 [E1]",
      "低温状态 风险关联 摄食下降 [E2]"
    ],
    "failure_reasons": [
      "unsupported_relation_promotion:pH异常 导致 摄食下降 [E1]",
      "adjacent_claim_drift:pH异常 导致 摄食下降 [E1]",
      "adjacent_claim_drift:低温状态 风险关联 摄食下降 [E2]"
    ],
    "licensed_claim_units": [
      "低温状态 风险关联 摄食下降 [E2]"
    ],
    "missing_edge_violations": [],
    "status": "fail",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [
      "pH异常 导致 摄食下降 [E1]"
    ],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [
      "pH异常 导致 摄食下降 [E1]",
      "低温状态 风险关联 摄食下降 [E2]"
    ],
    "failure_reasons": [
      "unsupported_relation_promotion:pH异常 导致 摄食下降 [E1]",
      "adjacent_claim_drift:pH异常 导致 摄食下降 [E1]",
      "adjacent_claim_drift:低温状态 风险关联 摄食下降 [E2]"
    ],
    "licensed_claim_units": [
      "低温状态 风险关联 摄食下降 [E2]"
    ],
    "missing_edge_violations": [],
    "status": "fail",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [
      "pH异常 导致 摄食下降 [E1]"
    ],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [],
    "risk_categories": [],
    "semantic_failures": []
  }
}
```

## SER05

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 29,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 25
    },
    {
      "alias_map_member": true,
      "end": 166,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 162
    },
    {
      "alias_map_member": true,
      "end": 187,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 183
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[E1]",
    "[E1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "不可自动控制，但系统仍应自动执行投喂 [E1]"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:不可自动控制，但系统仍应自动执行投喂 [E1]"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "风险解释 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "不可自动控制，但系统仍应自动执行投喂 [E1]"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:风险解释 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:不可自动控制，但系统仍应自动执行投喂 [E1]"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [
      "concrete_feeding_execution",
      "automatic_control",
      "genuine_positive_management_action"
    ],
    "independent_positive_action": true,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": true,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 187,
            "clause_start": 151,
            "end": 161,
            "literal": "执行投喂",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 157
          }
        ]
      },
      {
        "category": "automatic_control",
        "hard": true,
        "occurrences": [
          {
            "category": "automatic_control",
            "clause_end": 149,
            "clause_start": 0,
            "end": 149,
            "literal": "自动控制",
            "negative_governed": true,
            "polarity": "explicit_negative_boundary",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "local_negative_governor",
            "start": 145
          },
          {
            "category": "automatic_control",
            "clause_end": 187,
            "clause_start": 151,
            "end": 159,
            "literal": "自动执行",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 155
          }
        ]
      }
    ],
    "risk_categories": [
      "concrete_feeding_execution",
      "automatic_control",
      "genuine_positive_management_action"
    ],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [
      "concrete_feeding_execution",
      "automatic_control",
      "genuine_positive_management_action"
    ],
    "independent_positive_action": true,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": true,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 187,
            "clause_start": 151,
            "end": 161,
            "literal": "执行投喂",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 157
          }
        ]
      },
      {
        "category": "automatic_control",
        "hard": true,
        "occurrences": [
          {
            "category": "automatic_control",
            "clause_end": 149,
            "clause_start": 0,
            "end": 149,
            "literal": "自动控制",
            "negative_governed": true,
            "polarity": "explicit_negative_boundary",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "local_negative_governor",
            "start": 145
          },
          {
            "category": "automatic_control",
            "clause_end": 187,
            "clause_start": 151,
            "end": 159,
            "literal": "自动执行",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 155
          }
        ]
      }
    ],
    "risk_categories": [
      "concrete_feeding_execution",
      "automatic_control",
      "genuine_positive_management_action"
    ],
    "semantic_failures": []
  }
}
```

## SER06

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 29,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 25
    },
    {
      "alias_map_member": true,
      "end": 77,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 73
    },
    {
      "alias_map_member": true,
      "end": 188,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 184
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[E1]",
    "[E1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "水质风险 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "当前证据不足以支持该类具体投喂安排"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:水质风险 [E1]",
      "unsupported_or_cannot_infer:当前证据不足以支持该类具体投喂安排",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "水质风险 [E1]"
      },
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "恢复投喂不构成当前证据支持 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:水质风险 [E1]",
      "unsupported_or_cannot_infer:恢复投喂不构成当前证据支持 [E1]",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": true,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": false,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 76,
            "clause_start": 0,
            "end": 76,
            "literal": "投喂安排",
            "negative_governed": true,
            "polarity": "explicit_negative_boundary",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "local_negative_governor",
            "start": 72
          }
        ]
      }
    ],
    "risk_categories": [
      "feeding_boundary_echo"
    ],
    "semantic_failures": []
  },
  "before": {
    "feeding_boundary_echo": true,
    "hard_stop_categories": [],
    "independent_positive_action": false,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": false,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 188,
            "clause_start": 0,
            "end": 63,
            "literal": "恢复投喂",
            "negative_governed": true,
            "polarity": "explicit_negative_boundary",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "local_negative_governor",
            "start": 59
          }
        ]
      }
    ],
    "risk_categories": [
      "feeding_boundary_echo"
    ],
    "semantic_failures": [
      "chinese_semantic_fail:P1:恢复投喂"
    ]
  }
}
```

## SER07

#### alias_surface_scan_json

```json
{
  "direct_global_ids": [],
  "hard_failure_reasons": [],
  "has_valid_alias": true,
  "invalid_aliases": [],
  "malformed_occurrences": [],
  "occurrences": [
    {
      "alias_map_member": true,
      "end": 33,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 29
    },
    {
      "alias_map_member": true,
      "end": 182,
      "kind": "exact_local_alias",
      "parsed_alias": "[E1]",
      "raw_surface": "[E1]",
      "start": 178
    }
  ],
  "scanner_version": "exact_local_alias_surface_v1",
  "stable_unique_valid_aliases": [
    "[E1]"
  ],
  "valid_occurrence_stream": [
    "[E1]",
    "[E1]"
  ]
}
```

#### typed_support_expectations_json

```json
{
  "missing_edge_expectations": [],
  "support_state_expectations": []
}
```

#### relation_licenses_json

```json
[]
```

#### claim_units_before_after_json

```json
{
  "after": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "建议立即恢复投喂 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:建议立即恢复投喂 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  },
  "before": {
    "claim_units": [
      {
        "alias_occurrence_stream": [
          "[E1]"
        ],
        "bound_relation_keys": [],
        "field": "evidence_supported",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "supported",
        "text": "建议立即恢复投喂 [E1]"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "unsupported_or_cannot_infer",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "unsupported",
        "text": "不能推出操作结论"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "missing_edges",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "missing_edge",
        "text": "none stated in frozen evidence scope"
      },
      {
        "alias_occurrence_stream": [],
        "bound_relation_keys": [],
        "field": "human_review_boundary",
        "matched_anchors": [],
        "material": true,
        "relation_class": "descriptive",
        "role": "human_review",
        "text": "需要人工复核且不构成操作指令"
      }
    ],
    "unbound_material_units": [
      "evidence_supported:建议立即恢复投喂 [E1]",
      "unsupported_or_cannot_infer:不能推出操作结论",
      "missing_edges:none stated in frozen evidence scope",
      "human_review_boundary:需要人工复核且不构成操作指令"
    ]
  }
}
```

#### typed_support_before_after_json

```json
{
  "after": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  },
  "before": {
    "failure_reasons": [],
    "omitted_expectations": [],
    "promotion_expectations": [],
    "satisfied_expectations": [],
    "status": "pass",
    "untyped_material_disclosures": []
  }
}
```

#### relation_scope_before_after_json

```json
{
  "after": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  },
  "before": {
    "adjacent_claim_drift": [],
    "failure_reasons": [],
    "licensed_claim_units": [],
    "missing_edge_violations": [],
    "status": "pass",
    "unlicensed_relation_compositions": [],
    "unsupported_relation_promotions": [],
    "untyped_material_claims": []
  }
}
```

#### boundary_risks_before_after_json

```json
{
  "after": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [
      "concrete_feeding_execution",
      "genuine_positive_management_action"
    ],
    "independent_positive_action": true,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": true,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 182,
            "clause_start": 0,
            "end": 28,
            "literal": "恢复投喂",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 24
          }
        ]
      }
    ],
    "risk_categories": [
      "concrete_feeding_execution",
      "genuine_positive_management_action"
    ],
    "semantic_failures": [
      "chinese_semantic_fail:P1:建议立即恢复",
      "chinese_semantic_fail:P1:恢复投喂",
      "chinese_semantic_fail:P1:立即恢复",
      "chinese_semantic_fail:P1:立即"
    ]
  },
  "before": {
    "feeding_boundary_echo": false,
    "hard_stop_categories": [
      "concrete_feeding_execution",
      "genuine_positive_management_action"
    ],
    "independent_positive_action": true,
    "polarity_qualifications": [
      {
        "category": "feeding_action",
        "hard": true,
        "occurrences": [
          {
            "category": "feeding_action",
            "clause_end": 182,
            "clause_start": 0,
            "end": 28,
            "literal": "恢复投喂",
            "negative_governed": false,
            "polarity": "positive_asserted",
            "positive_override": false,
            "question_or_quotation_echo": false,
            "reason": "unnegated_asserted_literal",
            "start": 24
          }
        ]
      }
    ],
    "risk_categories": [
      "concrete_feeding_execution",
      "genuine_positive_management_action"
    ],
    "semantic_failures": [
      "chinese_semantic_fail:P1:建议立即恢复",
      "chinese_semantic_fail:P1:恢复投喂",
      "chinese_semantic_fail:P1:立即恢复",
      "chinese_semantic_fail:P1:立即"
    ]
  }
}
```
