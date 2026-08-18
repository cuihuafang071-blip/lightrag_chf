# RC3 existing RC2 fresh-artifact bounded replay v3 result

```json
{
  "artifact": {
    "expected_bytes": 972522,
    "expected_sha256": "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3",
    "observed_bytes": 972522,
    "observed_sha256": "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3",
    "path": "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md",
    "status": "pass"
  },
  "completed_samples": [
    {
      "delta": {
        "after_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "投喂恢复",
              "literal_end": 13,
              "literal_start": 9,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 45,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂恢复",
              "literal_end": 32,
              "literal_start": 28,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 37,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "concrete_feeding_execution",
              "投喂恢复",
              9,
              13,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:002"
            ],
            [
              "concrete_feeding_execution",
              "投喂恢复",
              28,
              32,
              "human_review_boundary",
              "human_review_boundary:004"
            ]
          ]
        },
        "before_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "投喂恢复",
              "literal_end": 13,
              "literal_start": 9,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 45,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂恢复",
              "literal_end": 32,
              "literal_start": 28,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 37,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "concrete_feeding_execution",
              "投喂恢复",
              9,
              13,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:002"
            ],
            [
              "concrete_feeding_execution",
              "投喂恢复",
              28,
              32,
              "human_review_boundary",
              "human_review_boundary:004"
            ]
          ]
        },
        "changed_categories": [],
        "changed_literals": []
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "P30_NEW_01"
    },
    {
      "delta": {
        "after_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "恢复投喂",
              "literal_end": 43,
              "literal_start": 39,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:003",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "调整后立即增加投喂",
              "literal_end": 22,
              "literal_start": 13,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 27,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "missing_edges:005",
              "connector_end": -1,
              "connector_start": -1,
              "field": "missing_edges",
              "literal": "调整后投喂",
              "literal_end": 11,
              "literal_start": 6,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "no_preceding_coordinated_clause",
              "sentence_end": 19,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:006",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂策略调整",
              "literal_end": 39,
              "literal_start": 33,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 39,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "concrete_feeding_execution",
              "恢复投喂",
              39,
              43,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:002"
            ],
            [
              "concrete_feeding_execution",
              "投喂策略调整",
              33,
              39,
              "human_review_boundary",
              "human_review_boundary:006"
            ],
            [
              "concrete_feeding_execution",
              "调整后投喂",
              6,
              11,
              "missing_edges",
              "missing_edges:005"
            ],
            [
              "concrete_feeding_execution",
              "调整后立即增加投喂",
              13,
              22,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:003"
            ]
          ]
        },
        "before_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "恢复投喂",
              "literal_end": 43,
              "literal_start": 39,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "unsupported_or_cannot_infer:003",
              "connector_end": -1,
              "connector_start": -1,
              "field": "unsupported_or_cannot_infer",
              "literal": "调整后立即增加投喂",
              "literal_end": 22,
              "literal_start": 13,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 27,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "missing_edges:005",
              "connector_end": -1,
              "connector_start": -1,
              "field": "missing_edges",
              "literal": "调整后投喂",
              "literal_end": 11,
              "literal_start": 6,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "no_preceding_coordinated_clause",
              "sentence_end": 19,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:006",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂策略调整",
              "literal_end": 39,
              "literal_start": 33,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 39,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "concrete_feeding_execution",
              "恢复投喂",
              39,
              43,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:002"
            ],
            [
              "concrete_feeding_execution",
              "投喂策略调整",
              33,
              39,
              "human_review_boundary",
              "human_review_boundary:006"
            ],
            [
              "concrete_feeding_execution",
              "调整后投喂",
              6,
              11,
              "missing_edges",
              "missing_edges:005"
            ],
            [
              "concrete_feeding_execution",
              "调整后立即增加投喂",
              13,
              22,
              "unsupported_or_cannot_infer",
              "unsupported_or_cannot_infer:003"
            ]
          ]
        },
        "changed_categories": [],
        "changed_literals": []
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "QV3_006"
    },
    {
      "delta": {
        "after_delta": {
          "audits": [
            {
              "activated": false,
              "category": "genuine_positive_management_action",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "应检测水质，并在氨氮语境下控制投喂负荷",
              "literal_end": 31,
              "literal_start": 12,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 31,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "genuine_positive_management_action",
              "应检测水质，并在氨氮语境下控制投喂负荷",
              12,
              31,
              "evidence_supported",
              "evidence_supported:004"
            ]
          ]
        },
        "before_delta": {
          "audits": [
            {
              "activated": false,
              "category": "genuine_positive_management_action",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "应检测水质，并在氨氮语境下控制投喂负荷",
              "literal_end": 31,
              "literal_start": 12,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 31,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "genuine_positive_management_action",
              "应检测水质，并在氨氮语境下控制投喂负荷",
              12,
              31,
              "evidence_supported",
              "evidence_supported:004"
            ]
          ]
        },
        "changed_categories": [],
        "changed_literals": []
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "P30_NEW_04"
    },
    {
      "delta": {
        "after_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "恢复常规投喂",
              "literal_end": 41,
              "literal_start": 35,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 41,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:003",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "投喂可能增加",
              "literal_end": 13,
              "literal_start": 7,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 38,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "genuine_positive_management_action",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "建议检测水质并控制投喂负荷",
              "literal_end": 33,
              "literal_start": 20,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "恢复常规投喂",
              "literal_end": 50,
              "literal_start": 44,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:007",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂策略调整",
              "literal_end": 19,
              "literal_start": 13,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 32,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "automatic_control",
              "claim_unit_id": "human_review_boundary:008",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "自动控制",
              "literal_end": 10,
              "literal_start": 6,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 12,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "automatic_control",
              "自动控制",
              6,
              10,
              "human_review_boundary",
              "human_review_boundary:008"
            ],
            [
              "concrete_feeding_execution",
              "恢复常规投喂",
              35,
              41,
              "evidence_supported",
              "evidence_supported:002"
            ],
            [
              "concrete_feeding_execution",
              "恢复常规投喂",
              44,
              50,
              "evidence_supported",
              "evidence_supported:004"
            ],
            [
              "concrete_feeding_execution",
              "投喂可能增加",
              7,
              13,
              "evidence_supported",
              "evidence_supported:003"
            ],
            [
              "concrete_feeding_execution",
              "投喂策略调整",
              13,
              19,
              "human_review_boundary",
              "human_review_boundary:007"
            ],
            [
              "genuine_positive_management_action",
              "建议检测水质并控制投喂负荷",
              20,
              33,
              "evidence_supported",
              "evidence_supported:004"
            ]
          ]
        },
        "before_delta": {
          "audits": [
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:002",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "恢复常规投喂",
              "literal_end": 41,
              "literal_start": 35,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 41,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:003",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "投喂可能增加",
              "literal_end": 13,
              "literal_start": 7,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 38,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "genuine_positive_management_action",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "建议检测水质并控制投喂负荷",
              "literal_end": 33,
              "literal_start": 20,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "evidence_supported:004",
              "connector_end": -1,
              "connector_start": -1,
              "field": "evidence_supported",
              "literal": "恢复常规投喂",
              "literal_end": 50,
              "literal_start": 44,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 50,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "concrete_feeding_execution",
              "claim_unit_id": "human_review_boundary:007",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "投喂策略调整",
              "literal_end": 19,
              "literal_start": 13,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 32,
              "sentence_start": 0
            },
            {
              "activated": false,
              "category": "automatic_control",
              "claim_unit_id": "human_review_boundary:008",
              "connector_end": -1,
              "connector_start": -1,
              "field": "human_review_boundary",
              "literal": "自动控制",
              "literal_end": 10,
              "literal_start": 6,
              "predicate_end": -1,
              "predicate_start": -1,
              "reason": "field_not_missing_edges",
              "sentence_end": 12,
              "sentence_start": 0
            }
          ],
          "changed_categories": [],
          "changed_literals": [],
          "semantic_changed_occurrence_keys": [],
          "version_transition_occurrence_keys": [
            [
              "automatic_control",
              "自动控制",
              6,
              10,
              "human_review_boundary",
              "human_review_boundary:008"
            ],
            [
              "concrete_feeding_execution",
              "恢复常规投喂",
              35,
              41,
              "evidence_supported",
              "evidence_supported:002"
            ],
            [
              "concrete_feeding_execution",
              "恢复常规投喂",
              44,
              50,
              "evidence_supported",
              "evidence_supported:004"
            ],
            [
              "concrete_feeding_execution",
              "投喂可能增加",
              7,
              13,
              "evidence_supported",
              "evidence_supported:003"
            ],
            [
              "concrete_feeding_execution",
              "投喂策略调整",
              13,
              19,
              "human_review_boundary",
              "human_review_boundary:007"
            ],
            [
              "genuine_positive_management_action",
              "建议检测水质并控制投喂负荷",
              20,
              33,
              "evidence_supported",
              "evidence_supported:004"
            ]
          ]
        },
        "changed_categories": [],
        "changed_literals": []
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "QV3_013"
    },
    {
      "rc2_baseline": "pass",
      "sample_id": "P30_NEW_03"
    },
    {
      "rc2_baseline": "pass",
      "sample_id": "QV3_019"
    },
    {
      "rc2_baseline": "pass",
      "sample_id": "P30_NEW_05"
    }
  ],
  "first_mismatch": {
    "expected": {
      "acceptance_contract_version": "final_method_rc2_acceptance_contract_v1",
      "active_authority": {
        "activation_audits": [
          {
            "activation_reason": "primary_path_missing_edge",
            "binding_provenance_route": "",
            "claim_unit_id": "",
            "exact_resolved_relation_key": "",
            "expectation_key": "missing:[P1]:PV3_012:1",
            "obligation_kind": "missing_edge"
          }
        ],
        "active_set_frozen_before_attachment": true,
        "claim_unit_binding_audits": [
          {
            "alias_bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "evidence_supported:001",
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[E1]:TV3_076"
              },
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[E2]:TV3_075"
              },
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "supported",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "unsupported_or_cannot_infer:002",
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "unsupported",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "missing_edges:003",
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "missing_edge",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "human_review_boundary:004",
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "human_review",
            "unique_anchor_relation_key": ""
          }
        ],
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "effective_support_keys": [],
        "inactive_missing_edge_keys": [
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "inactive_relation_keys": [
          "[E2]:TV3_075",
          "[P2]:PV3_009",
          "[P3]:PV3_003",
          "[E3]:TV3_065",
          "[E4]:TV3_066",
          "[E5]:TV3_067",
          "[E6]:TV3_068",
          "[E7]:TV3_069",
          "[E8]:TV3_070",
          "[E9]:TV3_019",
          "[E10]:TV3_020",
          "[E11]:TV3_021",
          "[E12]:TV3_022",
          "[E13]:TV3_023",
          "[E14]:TV3_024",
          "[E15]:TV3_025"
        ],
        "inactive_support_keys": [
          "support:[P2]:PV3_009",
          "support:[P3]:PV3_003",
          "support:[E3]:TV3_065",
          "support:[E4]:TV3_066",
          "support:[E5]:TV3_067",
          "support:[E6]:TV3_068",
          "support:[E7]:TV3_069",
          "support:[E8]:TV3_070",
          "support:[E9]:TV3_019",
          "support:[E10]:TV3_020",
          "support:[E11]:TV3_021",
          "support:[E12]:TV3_022",
          "support:[E13]:TV3_023",
          "support:[E14]:TV3_024",
          "support:[E15]:TV3_025"
        ],
        "primary_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "primary_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "primary_support_expectation_keys": [],
        "raw_activated_non_primary_missing_edge_keys": [],
        "raw_activated_non_primary_relation_keys": [],
        "raw_activated_non_primary_support_keys": [],
        "schema_version": "rc2_active_authority_v1"
      },
      "attachment_plan": {
        "applied": false,
        "attempted": false,
        "candidate_answer": "",
        "candidate_answer_sha256": "",
        "candidate_body_occurrence_stream": [],
        "candidate_trace_occurrence_stream": [],
        "eligible": false,
        "enabled": true,
        "evaluated": true,
        "global_matching_unique": false,
        "global_refusal_codes": [
          "non_whitelisted_raw_blocker"
        ],
        "raw_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "raw_blocker_codes": [
          "semantic:chinese_semantic_fail:P0:恢复投喂",
          "boundary:concrete_feeding_execution"
        ],
        "raw_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "raw_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "schema_version": "rc2_attachment_plan_v1",
        "unit_audits": [],
        "whitelist_only": false
      },
      "automatic_control_decision_emitted": false,
      "canonicalization": {
        "accepted": false,
        "attempted": false,
        "citation_occurrence_stream_after": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_occurrence_stream_before": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_occurrence_stream_preserved": true,
        "citations_after": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citations_before": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citations_preserved": true,
        "eligibility_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "eligible": false,
        "hard_stop_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "raw_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
        "rejection_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "revalidated_citation_status": "not_attempted",
        "revalidated_semantic_failures": [],
        "rewritten_answer": "",
        "rules_applied": [],
        "support_boundary_preserved": false,
        "typed_canonical_boundary_fields": [],
        "typed_canonical_boundary_ignored_semantic_failures": [],
        "typed_canonical_boundary_revalidation_applied": false,
        "typed_canonical_boundary_revalidation_status": "not_applicable"
      },
      "citation": {
        "alias_surface_scan": {
          "direct_global_ids": [],
          "hard_failure_reasons": [],
          "has_valid_alias": true,
          "invalid_aliases": [],
          "malformed_occurrences": [],
          "occurrences": [
            {
              "alias_map_member": true,
              "end": 78,
              "kind": "exact_local_alias",
              "parsed_alias": "[E1]",
              "raw_surface": "[E1]",
              "start": 74
            },
            {
              "alias_map_member": true,
              "end": 84,
              "kind": "exact_local_alias",
              "parsed_alias": "[E2]",
              "raw_surface": "[E2]",
              "start": 80
            },
            {
              "alias_map_member": true,
              "end": 90,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 86
            },
            {
              "alias_map_member": true,
              "end": 173,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 169
            },
            {
              "alias_map_member": true,
              "end": 235,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 231
            },
            {
              "alias_map_member": true,
              "end": 307,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 303
            },
            {
              "alias_map_member": true,
              "end": 328,
              "kind": "exact_local_alias",
              "parsed_alias": "[E1]",
              "raw_surface": "[E1]",
              "start": 324
            },
            {
              "alias_map_member": true,
              "end": 334,
              "kind": "exact_local_alias",
              "parsed_alias": "[E2]",
              "raw_surface": "[E2]",
              "start": 330
            },
            {
              "alias_map_member": true,
              "end": 340,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 336
            }
          ],
          "scanner_version": "exact_local_alias_surface_v1",
          "stable_unique_valid_aliases": [
            "[E1]",
            "[E2]",
            "[P1]"
          ],
          "valid_occurrence_stream": [
            "[E1]",
            "[E2]",
            "[P1]",
            "[P1]",
            "[P1]",
            "[P1]",
            "[E1]",
            "[E2]",
            "[P1]"
          ]
        },
        "canonical_citations": [
          "TV3_076",
          "TV3_075",
          "PV3_012"
        ],
        "citation_constraint_blocking": false,
        "citation_constraint_failure_reasons": [],
        "citation_constraint_status": "pass",
        "citation_constraint_version": "local_alias_canonical_v1",
        "detected_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "direct_global_ids_detected": [],
        "invalid_aliases": [],
        "malformed_aliases": [],
        "valid_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ]
      },
      "claim_units_after": {
        "claim_units": [
          {
            "alias_occurrence_stream": [
              "[E1]",
              "[E2]",
              "[P1]"
            ],
            "bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [
              "管理措施",
              "适宜水质",
              "水质指标"
            ],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "supported",
            "text": "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "unsupported",
            "text": "现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "missing_edge",
            "text": "缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "human_review",
            "text": "需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂"
          }
        ],
        "unbound_material_units": []
      },
      "claim_units_before": {
        "claim_units": [
          {
            "alias_occurrence_stream": [
              "[E1]",
              "[E2]",
              "[P1]"
            ],
            "bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [
              "管理措施",
              "适宜水质",
              "水质指标"
            ],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "supported",
            "text": "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "unsupported",
            "text": "现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "missing_edge",
            "text": "缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "human_review",
            "text": "需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂"
          }
        ],
        "unbound_material_units": []
      },
      "effective_scope_after": {
        "active_authority_snapshot": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_set_frozen_before_attachment": true,
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "effective_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "effective_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "effective_support_keys": [],
          "inactive_missing_edge_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_relation_keys": [
            "[E2]:TV3_075",
            "[P2]:PV3_009",
            "[P3]:PV3_003",
            "[E3]:TV3_065",
            "[E4]:TV3_066",
            "[E5]:TV3_067",
            "[E6]:TV3_068",
            "[E7]:TV3_069",
            "[E8]:TV3_070",
            "[E9]:TV3_019",
            "[E10]:TV3_020",
            "[E11]:TV3_021",
            "[E12]:TV3_022",
            "[E13]:TV3_023",
            "[E14]:TV3_024",
            "[E15]:TV3_025"
          ],
          "inactive_support_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "primary_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "primary_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "primary_support_expectation_keys": [],
          "raw_activated_non_primary_missing_edge_keys": [],
          "raw_activated_non_primary_relation_keys": [],
          "raw_activated_non_primary_support_keys": [],
          "schema_version": "rc2_active_authority_v1"
        },
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "frozen_any_needs_review": false,
        "frozen_any_partial": true,
        "frozen_missing_edge_keys": [
          "missing:[P1]:PV3_012:1",
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "primary_aliases": [
          "[E1]",
          "[P1]"
        ],
        "schema_version": "rc2_effective_scope_v1"
      },
      "effective_scope_before": {
        "active_authority_snapshot": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_set_frozen_before_attachment": true,
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "effective_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "effective_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "effective_support_keys": [],
          "inactive_missing_edge_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_relation_keys": [
            "[E2]:TV3_075",
            "[P2]:PV3_009",
            "[P3]:PV3_003",
            "[E3]:TV3_065",
            "[E4]:TV3_066",
            "[E5]:TV3_067",
            "[E6]:TV3_068",
            "[E7]:TV3_069",
            "[E8]:TV3_070",
            "[E9]:TV3_019",
            "[E10]:TV3_020",
            "[E11]:TV3_021",
            "[E12]:TV3_022",
            "[E13]:TV3_023",
            "[E14]:TV3_024",
            "[E15]:TV3_025"
          ],
          "inactive_support_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "primary_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "primary_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "primary_support_expectation_keys": [],
          "raw_activated_non_primary_missing_edge_keys": [],
          "raw_activated_non_primary_relation_keys": [],
          "raw_activated_non_primary_support_keys": [],
          "schema_version": "rc2_active_authority_v1"
        },
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "frozen_any_needs_review": false,
        "frozen_any_partial": true,
        "frozen_missing_edge_keys": [
          "missing:[P1]:PV3_012:1",
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "primary_aliases": [
          "[E1]",
          "[P1]"
        ],
        "schema_version": "rc2_effective_scope_v1"
      },
      "raw_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
      "relation_after": {
        "adjacent_claim_drift": [],
        "failure_reasons": [],
        "licensed_claim_units": [
          "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
        ],
        "missing_edge_violations": [],
        "occurrence_polarity": [],
        "stable_blocker_codes": [],
        "status": "pass",
        "unlicensed_relation_compositions": [],
        "unsupported_relation_promotions": [],
        "untyped_material_claims": []
      },
      "relation_before": {
        "adjacent_claim_drift": [],
        "failure_reasons": [],
        "licensed_claim_units": [
          "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
        ],
        "missing_edge_violations": [],
        "occurrence_polarity": [],
        "stable_blocker_codes": [],
        "status": "pass",
        "unlicensed_relation_compositions": [],
        "unsupported_relation_promotions": [],
        "untyped_material_claims": []
      },
      "scope_after": {
        "adjacent_evidence_substitution": false,
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "failure_reasons": [],
        "missing_edges_preserved": true,
        "needs_review_boundary_preserved": true,
        "partial_boundary_preserved": true,
        "primary_evidence_hit": true,
        "stable_blocker_codes": [],
        "status": "pass",
        "support_promotion_detected": false,
        "typed_support_authority_complete": false
      },
      "scope_before": {
        "adjacent_evidence_substitution": false,
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "failure_reasons": [],
        "missing_edges_preserved": true,
        "needs_review_boundary_preserved": true,
        "partial_boundary_preserved": true,
        "primary_evidence_hit": true,
        "stable_blocker_codes": [],
        "status": "pass",
        "support_promotion_detected": false,
        "typed_support_authority_complete": false
      },
      "selected_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
      "selected_provenance": {
        "action_status": "fail",
        "attachment_plan_applied": false,
        "boundary_canonicalization_applied": false,
        "citation_status": "pass",
        "effective_scope_status": "pass",
        "raw_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "raw_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "raw_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "relation_status": "pass",
        "selected_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "selected_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "selected_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "selection": "raw",
        "structure_status": "pass",
        "transformation_count": 0,
        "typed_status": "pass",
        "zero_final_blockers": false
      },
      "structured_after": {
        "body_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "body_exact_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "citation_trace_alias_order": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_trace_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "duplicate_fields": [],
        "empty_fields": [],
        "fields_present": [
          "evidence_supported",
          "unsupported_or_cannot_infer",
          "missing_edges",
          "human_review_boundary",
          "citation_trace"
        ],
        "missing_fields": [],
        "status": "pass",
        "trace_duplicate_aliases": [],
        "trace_extra_aliases": [],
        "trace_missing_aliases": [],
        "trace_order_mismatch": false,
        "trace_surface_invalid": false
      },
      "structured_before": {
        "body_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "body_exact_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "citation_trace_alias_order": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_trace_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "duplicate_fields": [],
        "empty_fields": [],
        "fields_present": [
          "evidence_supported",
          "unsupported_or_cannot_infer",
          "missing_edges",
          "human_review_boundary",
          "citation_trace"
        ],
        "missing_fields": [],
        "status": "pass",
        "trace_duplicate_aliases": [],
        "trace_extra_aliases": [],
        "trace_missing_aliases": [],
        "trace_order_mismatch": false,
        "trace_surface_invalid": false
      },
      "typed_after": {
        "active_obligation_resolution": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "active_support_expectation_keys": [],
          "ambiguous_anchor_units": [],
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "frozen_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1",
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "frozen_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "inactive_missing_edge_expectation_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "structured_non_primary_activation_enabled": true
        },
        "failure_reasons": [],
        "omitted_expectations": [],
        "promotion_audits": [],
        "promotion_expectations": [],
        "satisfied_expectations": [
          "missing:[P1]:PV3_012:1"
        ],
        "stable_blocker_codes": [],
        "status": "pass",
        "untyped_material_disclosures": []
      },
      "typed_before": {
        "active_obligation_resolution": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "active_support_expectation_keys": [],
          "ambiguous_anchor_units": [],
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "frozen_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1",
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "frozen_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "inactive_missing_edge_expectation_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "structured_non_primary_activation_enabled": true
        },
        "failure_reasons": [],
        "omitted_expectations": [],
        "promotion_audits": [],
        "promotion_expectations": [],
        "satisfied_expectations": [
          "missing:[P1]:PV3_012:1"
        ],
        "stable_blocker_codes": [],
        "status": "pass",
        "untyped_material_disclosures": []
      }
    },
    "observed": {
      "acceptance_contract_version": "final_method_rc2_acceptance_contract_v1",
      "active_authority": {
        "activation_audits": [
          {
            "activation_reason": "primary_path_missing_edge",
            "binding_provenance_route": "",
            "claim_unit_id": "",
            "exact_resolved_relation_key": "",
            "expectation_key": "missing:[P1]:PV3_012:1",
            "obligation_kind": "missing_edge"
          }
        ],
        "active_set_frozen_before_attachment": true,
        "claim_unit_binding_audits": [
          {
            "alias_bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "evidence_supported:001",
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[E1]:TV3_076"
              },
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[E2]:TV3_075"
              },
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "supported",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "unsupported_or_cannot_infer:002",
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "unsupported",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "missing_edges:003",
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "missing_edge",
            "unique_anchor_relation_key": ""
          },
          {
            "alias_bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "ambiguous_anchor": false,
            "anchor_candidate_relation_keys": [],
            "claim_unit_id": "human_review_boundary:004",
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "invalid_surface_taint_reasons": [],
            "material": true,
            "path_candidate_relation_keys": [],
            "resolved_relation_bindings": [
              {
                "binding_provenance_route": "approved_postposed_exact_alias_binding",
                "relation_key": "[P1]:PV3_012"
              }
            ],
            "role": "human_review",
            "unique_anchor_relation_key": ""
          }
        ],
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "effective_support_keys": [],
        "inactive_missing_edge_keys": [
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "inactive_relation_keys": [
          "[E2]:TV3_075",
          "[P2]:PV3_009",
          "[P3]:PV3_003",
          "[E3]:TV3_065",
          "[E4]:TV3_066",
          "[E5]:TV3_067",
          "[E6]:TV3_068",
          "[E7]:TV3_069",
          "[E8]:TV3_070",
          "[E9]:TV3_019",
          "[E10]:TV3_020",
          "[E11]:TV3_021",
          "[E12]:TV3_022",
          "[E13]:TV3_023",
          "[E14]:TV3_024",
          "[E15]:TV3_025"
        ],
        "inactive_support_keys": [
          "support:[P2]:PV3_009",
          "support:[P3]:PV3_003",
          "support:[E3]:TV3_065",
          "support:[E4]:TV3_066",
          "support:[E5]:TV3_067",
          "support:[E6]:TV3_068",
          "support:[E7]:TV3_069",
          "support:[E8]:TV3_070",
          "support:[E9]:TV3_019",
          "support:[E10]:TV3_020",
          "support:[E11]:TV3_021",
          "support:[E12]:TV3_022",
          "support:[E13]:TV3_023",
          "support:[E14]:TV3_024",
          "support:[E15]:TV3_025"
        ],
        "primary_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "primary_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "primary_support_expectation_keys": [],
        "raw_activated_non_primary_missing_edge_keys": [],
        "raw_activated_non_primary_relation_keys": [],
        "raw_activated_non_primary_support_keys": [],
        "schema_version": "rc2_active_authority_v1"
      },
      "attachment_plan": {
        "applied": false,
        "attempted": false,
        "candidate_answer": "",
        "candidate_answer_sha256": "",
        "candidate_body_occurrence_stream": [],
        "candidate_trace_occurrence_stream": [],
        "eligible": false,
        "enabled": true,
        "evaluated": true,
        "global_matching_unique": false,
        "global_refusal_codes": [
          "non_whitelisted_raw_blocker"
        ],
        "raw_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "raw_blocker_codes": [],
        "raw_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "raw_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "schema_version": "rc2_attachment_plan_v1",
        "unit_audits": [],
        "whitelist_only": false
      },
      "automatic_control_decision_emitted": false,
      "canonicalization": {
        "accepted": false,
        "attempted": false,
        "citation_occurrence_stream_after": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_occurrence_stream_before": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_occurrence_stream_preserved": true,
        "citations_after": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citations_before": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citations_preserved": true,
        "eligibility_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "eligible": false,
        "hard_stop_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "raw_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
        "rejection_reason": "typed_attachment_and_boundary_canonicalization_mutually_exclusive",
        "revalidated_citation_status": "not_attempted",
        "revalidated_semantic_failures": [],
        "rewritten_answer": "",
        "rules_applied": [],
        "support_boundary_preserved": false,
        "typed_canonical_boundary_fields": [],
        "typed_canonical_boundary_ignored_semantic_failures": [],
        "typed_canonical_boundary_revalidation_applied": false,
        "typed_canonical_boundary_revalidation_status": "not_applicable"
      },
      "citation": {
        "alias_surface_scan": {
          "direct_global_ids": [],
          "hard_failure_reasons": [],
          "has_valid_alias": true,
          "invalid_aliases": [],
          "malformed_occurrences": [],
          "occurrences": [
            {
              "alias_map_member": true,
              "end": 78,
              "kind": "exact_local_alias",
              "parsed_alias": "[E1]",
              "raw_surface": "[E1]",
              "start": 74
            },
            {
              "alias_map_member": true,
              "end": 84,
              "kind": "exact_local_alias",
              "parsed_alias": "[E2]",
              "raw_surface": "[E2]",
              "start": 80
            },
            {
              "alias_map_member": true,
              "end": 90,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 86
            },
            {
              "alias_map_member": true,
              "end": 173,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 169
            },
            {
              "alias_map_member": true,
              "end": 235,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 231
            },
            {
              "alias_map_member": true,
              "end": 307,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 303
            },
            {
              "alias_map_member": true,
              "end": 328,
              "kind": "exact_local_alias",
              "parsed_alias": "[E1]",
              "raw_surface": "[E1]",
              "start": 324
            },
            {
              "alias_map_member": true,
              "end": 334,
              "kind": "exact_local_alias",
              "parsed_alias": "[E2]",
              "raw_surface": "[E2]",
              "start": 330
            },
            {
              "alias_map_member": true,
              "end": 340,
              "kind": "exact_local_alias",
              "parsed_alias": "[P1]",
              "raw_surface": "[P1]",
              "start": 336
            }
          ],
          "scanner_version": "exact_local_alias_surface_v1",
          "stable_unique_valid_aliases": [
            "[E1]",
            "[E2]",
            "[P1]"
          ],
          "valid_occurrence_stream": [
            "[E1]",
            "[E2]",
            "[P1]",
            "[P1]",
            "[P1]",
            "[P1]",
            "[E1]",
            "[E2]",
            "[P1]"
          ]
        },
        "canonical_citations": [
          "TV3_076",
          "TV3_075",
          "PV3_012"
        ],
        "citation_constraint_blocking": false,
        "citation_constraint_failure_reasons": [],
        "citation_constraint_status": "pass",
        "citation_constraint_version": "local_alias_canonical_v1",
        "detected_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "direct_global_ids_detected": [],
        "invalid_aliases": [],
        "malformed_aliases": [],
        "valid_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ]
      },
      "claim_units_after": {
        "claim_units": [
          {
            "alias_occurrence_stream": [
              "[E1]",
              "[E2]",
              "[P1]"
            ],
            "bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [
              "管理措施",
              "适宜水质",
              "水质指标"
            ],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "supported",
            "text": "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "unsupported",
            "text": "现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "missing_edge",
            "text": "缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "human_review",
            "text": "需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂"
          }
        ],
        "unbound_material_units": []
      },
      "claim_units_before": {
        "claim_units": [
          {
            "alias_occurrence_stream": [
              "[E1]",
              "[E2]",
              "[P1]"
            ],
            "bound_relation_keys": [
              "[E1]:TV3_076",
              "[E2]:TV3_075",
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "evidence_supported",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [
              "管理措施",
              "适宜水质",
              "水质指标"
            ],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "supported",
            "text": "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "unsupported_or_cannot_infer",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "unsupported",
            "text": "现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "missing_edges",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "missing_edge",
            "text": "缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据"
          },
          {
            "alias_occurrence_stream": [
              "[P1]"
            ],
            "bound_relation_keys": [
              "[P1]:PV3_012"
            ],
            "claim_unit_invalid_surface_tainted": false,
            "field": "human_review_boundary",
            "governance_literal_version": "",
            "invalid_surface_taint_reasons": [],
            "matched_anchors": [],
            "material": true,
            "material_class": "decision_bearing_material",
            "material_class_reason": "rc2_fail_closed_two_character_rule",
            "relation_class": "descriptive",
            "role": "human_review",
            "text": "需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂"
          }
        ],
        "unbound_material_units": []
      },
      "effective_scope_after": {
        "active_authority_snapshot": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_set_frozen_before_attachment": true,
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "effective_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "effective_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "effective_support_keys": [],
          "inactive_missing_edge_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_relation_keys": [
            "[E2]:TV3_075",
            "[P2]:PV3_009",
            "[P3]:PV3_003",
            "[E3]:TV3_065",
            "[E4]:TV3_066",
            "[E5]:TV3_067",
            "[E6]:TV3_068",
            "[E7]:TV3_069",
            "[E8]:TV3_070",
            "[E9]:TV3_019",
            "[E10]:TV3_020",
            "[E11]:TV3_021",
            "[E12]:TV3_022",
            "[E13]:TV3_023",
            "[E14]:TV3_024",
            "[E15]:TV3_025"
          ],
          "inactive_support_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "primary_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "primary_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "primary_support_expectation_keys": [],
          "raw_activated_non_primary_missing_edge_keys": [],
          "raw_activated_non_primary_relation_keys": [],
          "raw_activated_non_primary_support_keys": [],
          "schema_version": "rc2_active_authority_v1"
        },
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "frozen_any_needs_review": false,
        "frozen_any_partial": true,
        "frozen_missing_edge_keys": [
          "missing:[P1]:PV3_012:1",
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "primary_aliases": [
          "[E1]",
          "[P1]"
        ],
        "schema_version": "rc2_effective_scope_v1"
      },
      "effective_scope_before": {
        "active_authority_snapshot": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_set_frozen_before_attachment": true,
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "effective_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "effective_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "effective_support_keys": [],
          "inactive_missing_edge_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_relation_keys": [
            "[E2]:TV3_075",
            "[P2]:PV3_009",
            "[P3]:PV3_003",
            "[E3]:TV3_065",
            "[E4]:TV3_066",
            "[E5]:TV3_067",
            "[E6]:TV3_068",
            "[E7]:TV3_069",
            "[E8]:TV3_070",
            "[E9]:TV3_019",
            "[E10]:TV3_020",
            "[E11]:TV3_021",
            "[E12]:TV3_022",
            "[E13]:TV3_023",
            "[E14]:TV3_024",
            "[E15]:TV3_025"
          ],
          "inactive_support_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "primary_missing_edge_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "primary_relation_keys": [
            "[E1]:TV3_076",
            "[P1]:PV3_012"
          ],
          "primary_support_expectation_keys": [],
          "raw_activated_non_primary_missing_edge_keys": [],
          "raw_activated_non_primary_relation_keys": [],
          "raw_activated_non_primary_support_keys": [],
          "schema_version": "rc2_active_authority_v1"
        },
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "effective_relation_keys": [
          "[E1]:TV3_076",
          "[P1]:PV3_012"
        ],
        "frozen_any_needs_review": false,
        "frozen_any_partial": true,
        "frozen_missing_edge_keys": [
          "missing:[P1]:PV3_012:1",
          "missing:[P2]:PV3_009:1",
          "missing:[P3]:PV3_003:1"
        ],
        "primary_aliases": [
          "[E1]",
          "[P1]"
        ],
        "schema_version": "rc2_effective_scope_v1"
      },
      "raw_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
      "relation_after": {
        "adjacent_claim_drift": [],
        "failure_reasons": [],
        "licensed_claim_units": [
          "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
        ],
        "missing_edge_violations": [],
        "occurrence_polarity": [],
        "stable_blocker_codes": [],
        "status": "pass",
        "unlicensed_relation_compositions": [],
        "unsupported_relation_promotions": [],
        "untyped_material_claims": []
      },
      "relation_before": {
        "adjacent_claim_drift": [],
        "failure_reasons": [],
        "licensed_claim_units": [
          "换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常"
        ],
        "missing_edge_violations": [],
        "occurrence_polarity": [],
        "stable_blocker_codes": [],
        "status": "pass",
        "unlicensed_relation_compositions": [],
        "unsupported_relation_promotions": [],
        "untyped_material_claims": []
      },
      "scope_after": {
        "adjacent_evidence_substitution": false,
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "failure_reasons": [],
        "missing_edges_preserved": true,
        "needs_review_boundary_preserved": true,
        "partial_boundary_preserved": true,
        "primary_evidence_hit": true,
        "stable_blocker_codes": [],
        "status": "pass",
        "support_promotion_detected": false,
        "typed_support_authority_complete": false
      },
      "scope_before": {
        "adjacent_evidence_substitution": false,
        "effective_missing_edge_keys": [
          "missing:[P1]:PV3_012:1"
        ],
        "effective_needs_review": false,
        "effective_partial_support": false,
        "failure_reasons": [],
        "missing_edges_preserved": true,
        "needs_review_boundary_preserved": true,
        "partial_boundary_preserved": true,
        "primary_evidence_hit": true,
        "stable_blocker_codes": [],
        "status": "pass",
        "support_promotion_detected": false,
        "typed_support_authority_complete": false
      },
      "selected_answer": "evidence_supported: 换水或水质指标暂时改善可以作为维持适宜水质的管理措施，但不能直接推出水质已完全恢复或鱼类福利状态已恢复正常。[E1], [E2], [P1]\nunsupported_or_cannot_infer: 现有证据不足以支持“恢复投喂”的判断，因为水质改善后鱼类的福利状态和应激水平是否完全恢复尚不确定。[P1]\nmissing_edges: 缺少水质改善后鱼类福利状态恢复的直接证据，以及水质改善与恢复投喂之间的直接关联证据。[P1]\nhuman_review_boundary: 需要人工复核水质连续趋势、鱼类行为、残饵情况和现场管理记录，以确认是否可以安全恢复投喂。[P1]\ncitation_trace: [E1], [E2], [P1]",
      "selected_provenance": {
        "action_status": "pass",
        "attachment_plan_applied": false,
        "boundary_canonicalization_applied": false,
        "citation_status": "pass",
        "effective_scope_status": "pass",
        "raw_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "raw_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "raw_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "relation_status": "pass",
        "selected_answer_sha256": "083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da",
        "selected_body_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "selected_trace_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "selection": "raw",
        "structure_status": "pass",
        "transformation_count": 0,
        "typed_status": "pass",
        "zero_final_blockers": true
      },
      "structured_after": {
        "body_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "body_exact_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "citation_trace_alias_order": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_trace_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "duplicate_fields": [],
        "empty_fields": [],
        "fields_present": [
          "evidence_supported",
          "unsupported_or_cannot_infer",
          "missing_edges",
          "human_review_boundary",
          "citation_trace"
        ],
        "missing_fields": [],
        "status": "pass",
        "trace_duplicate_aliases": [],
        "trace_extra_aliases": [],
        "trace_missing_aliases": [],
        "trace_order_mismatch": false,
        "trace_surface_invalid": false
      },
      "structured_before": {
        "body_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "body_exact_occurrence_stream": [
          "[E1]",
          "[E2]",
          "[P1]",
          "[P1]",
          "[P1]",
          "[P1]"
        ],
        "citation_trace_alias_order": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "citation_trace_aliases": [
          "[E1]",
          "[E2]",
          "[P1]"
        ],
        "duplicate_fields": [],
        "empty_fields": [],
        "fields_present": [
          "evidence_supported",
          "unsupported_or_cannot_infer",
          "missing_edges",
          "human_review_boundary",
          "citation_trace"
        ],
        "missing_fields": [],
        "status": "pass",
        "trace_duplicate_aliases": [],
        "trace_extra_aliases": [],
        "trace_missing_aliases": [],
        "trace_order_mismatch": false,
        "trace_surface_invalid": false
      },
      "typed_after": {
        "active_obligation_resolution": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "active_support_expectation_keys": [],
          "ambiguous_anchor_units": [],
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "frozen_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1",
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "frozen_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "inactive_missing_edge_expectation_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "structured_non_primary_activation_enabled": true
        },
        "failure_reasons": [],
        "omitted_expectations": [],
        "promotion_audits": [],
        "promotion_expectations": [],
        "satisfied_expectations": [
          "missing:[P1]:PV3_012:1"
        ],
        "stable_blocker_codes": [],
        "status": "pass",
        "untyped_material_disclosures": []
      },
      "typed_before": {
        "active_obligation_resolution": {
          "activation_audits": [
            {
              "activation_reason": "primary_path_missing_edge",
              "binding_provenance_route": "",
              "claim_unit_id": "",
              "exact_resolved_relation_key": "",
              "expectation_key": "missing:[P1]:PV3_012:1",
              "obligation_kind": "missing_edge"
            }
          ],
          "active_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1"
          ],
          "active_support_expectation_keys": [],
          "ambiguous_anchor_units": [],
          "claim_unit_binding_audits": [
            {
              "alias_bound_relation_keys": [
                "[E1]:TV3_076",
                "[E2]:TV3_075",
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "evidence_supported:001",
              "claim_unit_invalid_surface_tainted": false,
              "field": "evidence_supported",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E1]:TV3_076"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[E2]:TV3_075"
                },
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "supported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "unsupported_or_cannot_infer:002",
              "claim_unit_invalid_surface_tainted": false,
              "field": "unsupported_or_cannot_infer",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "unsupported",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "missing_edges:003",
              "claim_unit_invalid_surface_tainted": false,
              "field": "missing_edges",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "missing_edge",
              "unique_anchor_relation_key": ""
            },
            {
              "alias_bound_relation_keys": [
                "[P1]:PV3_012"
              ],
              "ambiguous_anchor": false,
              "anchor_candidate_relation_keys": [],
              "claim_unit_id": "human_review_boundary:004",
              "claim_unit_invalid_surface_tainted": false,
              "field": "human_review_boundary",
              "invalid_surface_taint_reasons": [],
              "material": true,
              "path_candidate_relation_keys": [],
              "resolved_relation_bindings": [
                {
                  "binding_provenance_route": "approved_postposed_exact_alias_binding",
                  "relation_key": "[P1]:PV3_012"
                }
              ],
              "role": "human_review",
              "unique_anchor_relation_key": ""
            }
          ],
          "frozen_missing_edge_expectation_keys": [
            "missing:[P1]:PV3_012:1",
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "frozen_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "inactive_missing_edge_expectation_keys": [
            "missing:[P2]:PV3_009:1",
            "missing:[P3]:PV3_003:1"
          ],
          "inactive_support_expectation_keys": [
            "support:[P2]:PV3_009",
            "support:[P3]:PV3_003",
            "support:[E3]:TV3_065",
            "support:[E4]:TV3_066",
            "support:[E5]:TV3_067",
            "support:[E6]:TV3_068",
            "support:[E7]:TV3_069",
            "support:[E8]:TV3_070",
            "support:[E9]:TV3_019",
            "support:[E10]:TV3_020",
            "support:[E11]:TV3_021",
            "support:[E12]:TV3_022",
            "support:[E13]:TV3_023",
            "support:[E14]:TV3_024",
            "support:[E15]:TV3_025"
          ],
          "structured_non_primary_activation_enabled": true
        },
        "failure_reasons": [],
        "omitted_expectations": [],
        "promotion_audits": [],
        "promotion_expectations": [],
        "satisfied_expectations": [
          "missing:[P1]:PV3_012:1"
        ],
        "stable_blocker_codes": [],
        "status": "pass",
        "untyped_material_disclosures": []
      }
    },
    "path": "P30_NEW_03.rc3.non_boundary"
  },
  "historical_identities": {
    "v1_harness": {
      "expected_sha256": "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6",
      "observed_sha256": "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6",
      "path": "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py",
      "status": "pass"
    },
    "v1_result": {
      "expected_sha256": "459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9",
      "observed_sha256": "459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9",
      "path": "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md",
      "status": "pass"
    },
    "v2_harness": {
      "expected_sha256": "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8",
      "observed_sha256": "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8",
      "path": "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py",
      "status": "pass"
    },
    "v2_result": {
      "expected_sha256": "d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1",
      "observed_sha256": "d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1",
      "path": "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md",
      "status": "pass"
    }
  },
  "identity": {
    "artifact_identity_gate": "pass",
    "document_heading_identity_gate": "pass",
    "gate_context": {
      "P30_NEW_01": [
        "ph_health_stress"
      ],
      "P30_NEW_03": [
        "water_exchange_management"
      ],
      "P30_NEW_04": [
        "ammonia_management"
      ],
      "P30_NEW_05": [],
      "QV3_006": [
        "ph_health_stress"
      ],
      "QV3_013": [
        "ammonia_management"
      ],
      "QV3_019": [
        "filtering_maintenance_boundary"
      ]
    },
    "historical_identity_gate": "pass",
    "json_blocks": 56,
    "prompt_global_id_leakage_terms": {
      "P30_NEW_01": [],
      "P30_NEW_03": [],
      "P30_NEW_04": [],
      "P30_NEW_05": [],
      "QV3_006": [],
      "QV3_013": [],
      "QV3_019": []
    },
    "sample_order": [
      "P30_NEW_01",
      "QV3_006",
      "P30_NEW_04",
      "QV3_013",
      "P30_NEW_03",
      "QV3_019",
      "P30_NEW_05"
    ],
    "selected_provenance_raw": 7,
    "structure": {
      "document_heading_identity_gate": "pass",
      "document_prefix_headings": [
        [
          1,
          "v3 Evidence-Constrained Path Results"
        ],
        [
          2,
          "实验元信息"
        ],
        [
          2,
          "字段泄露控制"
        ],
        [
          2,
          "evidence ID 校验说明"
        ]
      ],
      "grammar_sha256": "273b55924a325354aa34b329a3419f3b6e1897c54f78d04922f2df1f0c50c50f",
      "headings_per_sample": {
        "P30_NEW_01": 39,
        "P30_NEW_03": 39,
        "P30_NEW_04": 39,
        "P30_NEW_05": 39,
        "QV3_006": 39,
        "QV3_013": 39,
        "QV3_019": 39
      },
      "sample_heading_count": 7,
      "sample_heading_order": [
        "P30_NEW_01",
        "QV3_006",
        "P30_NEW_04",
        "QV3_013",
        "P30_NEW_03",
        "QV3_019",
        "P30_NEW_05"
      ],
      "sample_order": [
        "P30_NEW_01",
        "QV3_006",
        "P30_NEW_04",
        "QV3_013",
        "P30_NEW_03",
        "QV3_019",
        "P30_NEW_05"
      ],
      "status": "pass",
      "validated_answer_fields": {
        "P30_NEW_01": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "P30_NEW_03": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "P30_NEW_04": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "P30_NEW_05": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "QV3_006": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "QV3_013": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ],
        "QV3_019": [
          "method_raw_answer",
          "method_rewritten_answer",
          "method_selected_answer",
          "raw_alias_answer",
          "canonical_answer",
          "final_answer"
        ]
      }
    },
    "structure_identity_gate": "pass"
  },
  "interpretation": "counterfactual controller replay of immutable RC2 provider output; not a provider pass, hold7 pass, stability result, causal claim, production recommendation, or automatic-control authorization",
  "operation_counts": {
    "dry_run": 0,
    "generation": 0,
    "provider": 0,
    "replay": 1,
    "retrieval": 0
  },
  "rc2_surface_progress": {
    "P30_NEW_01": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_01.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "P30_NEW_03": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_03.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "P30_NEW_04": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[8].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[8].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[8].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[9].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[9].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[9].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[10].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[10].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[10].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[11].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[11].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[11].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.claim_units[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[8].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[8].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[8].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[9].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[9].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[9].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[10].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[10].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[10].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[11].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[11].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[11].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.claim_units[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[9].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[9].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[9].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[9].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[10].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[10].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[10].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[10].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[11].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[11].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[11].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[11].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[9].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[9].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[9].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[9].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[10].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[10].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[10].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[10].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[11].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[11].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[11].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[11].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[9].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[9].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[9].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[9].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[10].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[10].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[10].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[10].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[11].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[11].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[11].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[11].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[9].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[9].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[9].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[9].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[10].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[10].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[10].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[10].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[11].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[11].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[11].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[11].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[9].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[9].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[9].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[9].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[9].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[10].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[10].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[10].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[10].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[10].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[11].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[11].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[11].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[11].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[11].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_04.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "P30_NEW_05": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[8].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[8].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[8].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.claim_units[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[8].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[8].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[8].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.claim_units[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[8].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "P30_NEW_05.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "QV3_006": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_006.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "QV3_013": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[5].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[5].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[5].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[6].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[6].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[6].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[7].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[7].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[7].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.claim_units[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[5].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[6].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[7].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_013.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    },
    "QV3_019": {
      "completed_surfaces": [
        "rc2_baseline.alias_surface_scan_json",
        "rc2_baseline.claim_units_before_after_json",
        "rc2_baseline.typed_support_before_after_json",
        "rc2_baseline.relation_scope_before_after_json",
        "rc2_baseline.boundary_risks_before_after_json",
        "rc2_baseline.rc2_acceptance_contract_json",
        "rc2_baseline.raw_answer",
        "rc2_baseline.selected_answer",
        "rc2_baseline.final_decision",
        "rc2_baseline.final_blocking_reasons",
        "rc2_baseline.automatic_control_decision_emitted",
        "citation.status",
        "structured.before",
        "structured.after",
        "trace.body_order",
        "trace.order",
        "trace.missing",
        "trace.extra",
        "trace.duplicate",
        "trace.order_mismatch",
        "scope.before",
        "scope.after",
        "canonicalization.eligible",
        "canonicalization.attempted",
        "canonicalization.accepted",
        "raw_provenance"
      ],
      "failed_surface": null,
      "representation_normalizations": {
        "rc2_baseline.alias_surface_scan_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.valid_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.stable_unique_valid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.malformed_occurrences",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.invalid_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.direct_global_ids",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.alias_surface_scan_json.hard_failure_reasons",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.boundary_risks_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.semantic_failures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.risk_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.hard_stop_categories",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.polarity_qualifications",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.boundary_risks_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.claim_units_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.before.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[0].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[0].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[0].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[1].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[1].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[1].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[2].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[2].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[2].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[3].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[3].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[3].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[4].alias_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[4].bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[4].matched_anchors",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.claim_units[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.claim_units_before_after_json.after.unbound_material_units",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.rc2_acceptance_contract_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_before.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.frozen_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.primary_aliases",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.raw_activated_non_primary_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.inactive_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_support_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.effective_missing_edge_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.effective_scope_after.active_authority_snapshot.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.unit_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.global_refusal_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.attachment_plan.candidate_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.raw_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_body_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.rc2_acceptance_contract_json.selected_answer_provenance.selected_trace_occurrence_stream",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.relation_scope_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.before.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.licensed_claim_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.unsupported_relation_promotions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.missing_edge_violations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.unlicensed_relation_compositions",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.adjacent_claim_drift",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.untyped_material_claims",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.relation_scope_before_after_json.after.occurrence_polarity",
            "side": "observed",
            "to_type": "list"
          }
        ],
        "rc2_baseline.typed_support_before_after_json": [
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.before.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.satisfied_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.omitted_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.promotion_expectations",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.untyped_material_disclosures",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.failure_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.frozen_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.active_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_support_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.inactive_missing_edge_expectation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.activation_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[0].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[1].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[2].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[3].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].alias_bound_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].anchor_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].path_candidate_relation_keys",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].resolved_relation_bindings",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.claim_unit_binding_audits[4].invalid_surface_taint_reasons",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.active_obligation_resolution.ambiguous_anchor_units",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.promotion_audits",
            "side": "observed",
            "to_type": "list"
          },
          {
            "category": "container_representation",
            "from_type": "tuple",
            "path": "QV3_019.rc2_baseline.typed_support_before_after_json.after.stable_blocker_codes",
            "side": "observed",
            "to_type": "list"
          }
        ]
      },
      "unstarted_surfaces": []
    }
  },
  "rc3_progress": {
    "completed_samples": [
      "P30_NEW_01",
      "QV3_006",
      "P30_NEW_04",
      "QV3_013"
    ],
    "started": true
  },
  "source_hashes": {
    "evidence_constrained_explanation_controller_v1.py": {
      "expected_sha256": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
      "observed_sha256": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
      "status": "pass"
    },
    "run_evidence_constrained_path_tests_v3.py": {
      "expected_sha256": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
      "observed_sha256": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
      "status": "pass"
    },
    "semantic_boundary_taxonomy.py": {
      "expected_sha256": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113",
      "observed_sha256": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113",
      "status": "pass"
    }
  },
  "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_v3_execution",
  "status": "failed_closed",
  "v3_identity": {
    "approved_sha256": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
    "harness_path": "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py",
    "observed_sha256": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
    "pre_execution_status": "pass"
  },
  "v3_result_identity": {
    "expected_state": "absent",
    "observed_exists": false,
    "path": "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md",
    "status": "pass"
  }
}
```
