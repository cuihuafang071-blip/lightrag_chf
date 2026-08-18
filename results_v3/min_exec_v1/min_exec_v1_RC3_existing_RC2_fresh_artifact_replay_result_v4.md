# RC3 existing RC2 fresh-artifact bounded replay v4 result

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
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
            "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
            "typed:untyped_material_disclosure:missing_edges:003",
            "typed:untyped_material_disclosure:human_review_boundary:004",
            "boundary:concrete_feeding_execution"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "P30_NEW_01"
    },
    {
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:human_review_boundary:006",
            "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
            "semantic:chinese_semantic_fail:P0:恢复投喂",
            "boundary:concrete_feeding_execution"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "QV3_006"
    },
    {
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
            "boundary:genuine_positive_management_action"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "P30_NEW_04"
    },
    {
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
            "typed:untyped_material_disclosure:human_review_boundary:007",
            "relation:unsupported_promotion:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:003",
            "relation:unlicensed_composition:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:007",
            "boundary:concrete_feeding_execution",
            "boundary:genuine_positive_management_action"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "QV3_013"
    },
    {
      "counterfactual_interpretation": "accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output",
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [
          "semantic:chinese_semantic_fail:P0:恢复投喂",
          "boundary:concrete_feeding_execution"
        ],
        "changed_occurrences": [
          [
            "concrete_feeding_execution",
            "恢复投喂",
            28,
            32,
            "missing_edges",
            "missing_edges:003"
          ]
        ],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "accepted_auditable_candidate_explanation"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "accepted_auditable_candidate_explanation",
      "sample_id": "P30_NEW_03"
    },
    {
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:missing_edges:004",
            "typed:untyped_material_disclosure:human_review_boundary:005",
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:unsupported_promotion:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:002",
            "boundary:genuine_positive_management_action"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "QV3_019"
    },
    {
      "delta": {
        "action_codes_added": [],
        "action_codes_removed": [],
        "changed_occurrences": [],
        "final": {
          "answer_selection_transformation_identity": "pass",
          "automatic_control_decision_emitted": false,
          "complete_final_blockers": [
            "structured:contract_failed",
            "scope:adjacent_evidence_substituted_for_primary",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
            "typed:untyped_material_disclosure:missing_edges:007",
            "typed:untyped_material_disclosure:human_review_boundary:008",
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:008",
            "boundary:genuine_positive_management_action"
          ],
          "decision_rule": "accepted_iff_complete_final_blockers_empty",
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review"
        }
      },
      "rc2_baseline": "pass",
      "rc2_decision": "blocked_requires_human_review",
      "rc3_counterfactual": "pass",
      "rc3_decision": "blocked_requires_human_review",
      "sample_id": "P30_NEW_05"
    }
  ],
  "first_mismatch": null,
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
    },
    "v3_harness": {
      "expected_sha256": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
      "observed_sha256": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
      "path": "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py",
      "status": "pass"
    },
    "v3_result": {
      "expected_sha256": "29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96",
      "observed_sha256": "29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96",
      "path": "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md",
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
    "active_sample": null,
    "completed_samples": [
      "P30_NEW_01",
      "QV3_006",
      "P30_NEW_04",
      "QV3_013",
      "P30_NEW_03",
      "QV3_019",
      "P30_NEW_05"
    ],
    "phase_order": [
      "occurrence_version",
      "activated_audit",
      "polarity_protected_action",
      "action_blocker_removal",
      "non_action_blockers",
      "true_invariants",
      "derived_fields",
      "final_state"
    ],
    "phase_progress": {
      "P30_NEW_01": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:missing_edges:003",
              "typed:untyped_material_disclosure:human_review_boundary:004",
              "boundary:concrete_feeding_execution"
            ],
            "expected_raw_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:missing_edges:003",
              "typed:untyped_material_disclosure:human_review_boundary:004",
              "boundary:concrete_feeding_execution"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:missing_edges:003",
                "typed:untyped_material_disclosure:human_review_boundary:004",
                "boundary:concrete_feeding_execution"
              ],
              "observed": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:missing_edges:003",
                "typed:untyped_material_disclosure:human_review_boundary:004",
                "boundary:concrete_feeding_execution"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "boundary:concrete_feeding_execution"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:missing_edges:003",
                "typed:untyped_material_disclosure:human_review_boundary:004",
                "boundary:concrete_feeding_execution"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:missing_edges:003",
              "typed:untyped_material_disclosure:human_review_boundary:004",
              "boundary:concrete_feeding_execution"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:missing_edges:003",
              "typed:untyped_material_disclosure:human_review_boundary:004",
              "boundary:concrete_feeding_execution"
            ],
            "raw_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:1",
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_011:2",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:missing_edges:003",
              "typed:untyped_material_disclosure:human_review_boundary:004",
              "boundary:concrete_feeding_execution"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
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
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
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
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      },
      "P30_NEW_03": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {
              "boundary:concrete_feeding_execution": {
                "kind": "boundary_category",
                "occurrence_key": [
                  "concrete_feeding_execution",
                  "恢复投喂",
                  28,
                  32,
                  "missing_edges",
                  "missing_edges:003"
                ],
                "source_value": "concrete_feeding_execution"
              },
              "semantic:chinese_semantic_fail:P0:恢复投喂": {
                "kind": "semantic_failure",
                "occurrence_key": [
                  "concrete_feeding_execution",
                  "恢复投喂",
                  28,
                  32,
                  "missing_edges",
                  "missing_edges:003"
                ],
                "source_value": "chinese_semantic_fail:P0:恢复投喂"
              }
            },
            "expected_final_blockers": [],
            "expected_raw_blockers": [],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": [
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ]
          },
          "activated_audit": {
            "after": {
              "activated_audits": [
                {
                  "activated": true,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "missing_edges:003",
                  "connector_end": 23,
                  "connector_start": 21,
                  "field": "missing_edges",
                  "literal": "恢复投喂",
                  "literal_end": 32,
                  "literal_start": 28,
                  "predicate_end": 2,
                  "predicate_start": 0,
                  "reason": "coordinated_missing_edge_continuation",
                  "sentence_end": 41,
                  "sentence_start": 0
                }
              ],
              "all_audits": [
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:002",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "恢复投喂",
                  "literal_end": 14,
                  "literal_start": 10,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": true,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "missing_edges:003",
                  "connector_end": 23,
                  "connector_start": 21,
                  "field": "missing_edges",
                  "literal": "恢复投喂",
                  "literal_end": 32,
                  "literal_start": 28,
                  "predicate_end": 2,
                  "predicate_start": 0,
                  "reason": "coordinated_missing_edge_continuation",
                  "sentence_end": 41,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:004",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复投喂",
                  "literal_end": 43,
                  "literal_start": 39,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 43,
                  "sentence_start": 0
                }
              ],
              "source_identity": {
                "('concrete_feeding_execution', '恢复投喂', 28, 32, 'missing_edges', 'missing_edges:003')": {
                  "connector_sha256": "5b77181bd64821fe8c8e987e14190a378308cf495f6cb3601df3cb1ab7c9abd2",
                  "predicate_sha256": "597b1d654d9c2371ec5cadf1fbc650e15504ca0de798481901e1e14e3d1f064e",
                  "sentence_sha256": "dba173ee06e69e6328bc296a95aa360ff59707f6f6cf10f936e6fc77b334a31e"
                }
              }
            },
            "before": {
              "activated_audits": [
                {
                  "activated": true,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "missing_edges:003",
                  "connector_end": 23,
                  "connector_start": 21,
                  "field": "missing_edges",
                  "literal": "恢复投喂",
                  "literal_end": 32,
                  "literal_start": 28,
                  "predicate_end": 2,
                  "predicate_start": 0,
                  "reason": "coordinated_missing_edge_continuation",
                  "sentence_end": 41,
                  "sentence_start": 0
                }
              ],
              "all_audits": [
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:002",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "恢复投喂",
                  "literal_end": 14,
                  "literal_start": 10,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": true,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "missing_edges:003",
                  "connector_end": 23,
                  "connector_start": 21,
                  "field": "missing_edges",
                  "literal": "恢复投喂",
                  "literal_end": 32,
                  "literal_start": 28,
                  "predicate_end": 2,
                  "predicate_start": 0,
                  "reason": "coordinated_missing_edge_continuation",
                  "sentence_end": 41,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:004",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复投喂",
                  "literal_end": 43,
                  "literal_start": 39,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 43,
                  "sentence_start": 0
                }
              ],
              "source_identity": {
                "('concrete_feeding_execution', '恢复投喂', 28, 32, 'missing_edges', 'missing_edges:003')": {
                  "connector_sha256": "5b77181bd64821fe8c8e987e14190a378308cf495f6cb3601df3cb1ab7c9abd2",
                  "predicate_sha256": "597b1d654d9c2371ec5cadf1fbc650e15504ca0de798481901e1e14e3d1f064e",
                  "sentence_sha256": "dba173ee06e69e6328bc296a95aa360ff59707f6f6cf10f936e6fc77b334a31e"
                }
              }
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [],
              "observed": []
            },
            "selected_provenance.action_status": {
              "expected": "pass",
              "observed": "pass",
              "validated_final_boundary_blockers": []
            },
            "selected_provenance.zero_final_blockers": {
              "expected": true,
              "observed": true,
              "validated_complete_final_blockers": []
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "accepted_auditable_candidate_explanation"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [],
            "raw_non_action_blockers": [],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [
              [
                "concrete_feeding_execution",
                "恢复投喂",
                28,
                32,
                "missing_edges",
                "missing_edges:003"
              ]
            ],
            "surfaces": {
              "after": {
                "occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    10,
                    14,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:002"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    28,
                    32,
                    "missing_edges",
                    "missing_edges:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    39,
                    43,
                    "human_review_boundary",
                    "human_review_boundary:004"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    28,
                    32,
                    "missing_edges",
                    "missing_edges:003"
                  ]
                ]
              },
              "before": {
                "occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    10,
                    14,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:002"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    28,
                    32,
                    "missing_edges",
                    "missing_edges:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    39,
                    43,
                    "human_review_boundary",
                    "human_review_boundary:004"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    28,
                    32,
                    "missing_edges",
                    "missing_edges:003"
                  ]
                ]
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": [
              [
                "concrete_feeding_execution",
                "恢复投喂",
                28,
                32,
                "missing_edges",
                "missing_edges:003"
              ]
            ]
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [
          "semantic:chinese_semantic_fail:P0:恢复投喂",
          "boundary:concrete_feeding_execution"
        ],
        "validated_changed_occurrences": [
          [
            "concrete_feeding_execution",
            "恢复投喂",
            28,
            32,
            "missing_edges",
            "missing_edges:003"
          ]
        ]
      },
      "P30_NEW_04": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "boundary:genuine_positive_management_action"
            ],
            "expected_raw_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "boundary:genuine_positive_management_action"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "boundary:genuine_positive_management_action"
              ],
              "observed": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "boundary:genuine_positive_management_action"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "boundary:genuine_positive_management_action"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "boundary:genuine_positive_management_action"
            ],
            "raw_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "boundary:genuine_positive_management_action"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
                  [
                    "genuine_positive_management_action",
                    "应检测水质，并在氨氮语境下控制投喂负荷",
                    12,
                    31,
                    "evidence_supported",
                    "evidence_supported:004"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
                  [
                    "genuine_positive_management_action",
                    "应检测水质，并在氨氮语境下控制投喂负荷",
                    12,
                    31,
                    "evidence_supported",
                    "evidence_supported:004"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      },
      "P30_NEW_05": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "structured:contract_failed",
              "scope:adjacent_evidence_substituted_for_primary",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
              "typed:untyped_material_disclosure:missing_edges:007",
              "typed:untyped_material_disclosure:human_review_boundary:008",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:008",
              "boundary:genuine_positive_management_action"
            ],
            "expected_raw_blockers": [
              "structured:contract_failed",
              "scope:adjacent_evidence_substituted_for_primary",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
              "typed:untyped_material_disclosure:missing_edges:007",
              "typed:untyped_material_disclosure:human_review_boundary:008",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:008",
              "boundary:genuine_positive_management_action"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
                {
                  "activated": false,
                  "category": "genuine_positive_management_action",
                  "claim_unit_id": "evidence_supported:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "应检查残饵",
                  "literal_end": 13,
                  "literal_start": 8,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 37,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:005",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "调整投喂",
                  "literal_end": 28,
                  "literal_start": 24,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 29,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:006",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "投喂量调整",
                  "literal_end": 15,
                  "literal_start": 10,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 22,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:008",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复投喂",
                  "literal_end": 28,
                  "literal_start": 24,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 41,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "automatic_control",
                  "claim_unit_id": "human_review_boundary:009",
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
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
                {
                  "activated": false,
                  "category": "genuine_positive_management_action",
                  "claim_unit_id": "evidence_supported:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "应检查残饵",
                  "literal_end": 13,
                  "literal_start": 8,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 37,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:005",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "调整投喂",
                  "literal_end": 28,
                  "literal_start": 24,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 29,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:006",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "投喂量调整",
                  "literal_end": 15,
                  "literal_start": 10,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 22,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:008",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复投喂",
                  "literal_end": 28,
                  "literal_start": 24,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 41,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "automatic_control",
                  "claim_unit_id": "human_review_boundary:009",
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
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "structured:contract_failed",
                "scope:adjacent_evidence_substituted_for_primary",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
                "typed:untyped_material_disclosure:missing_edges:007",
                "typed:untyped_material_disclosure:human_review_boundary:008",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:008",
                "boundary:genuine_positive_management_action"
              ],
              "observed": [
                "structured:contract_failed",
                "scope:adjacent_evidence_substituted_for_primary",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
                "typed:untyped_material_disclosure:missing_edges:007",
                "typed:untyped_material_disclosure:human_review_boundary:008",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:008",
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "structured:contract_failed",
                "scope:adjacent_evidence_substituted_for_primary",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
                "typed:untyped_material_disclosure:missing_edges:007",
                "typed:untyped_material_disclosure:human_review_boundary:008",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:008",
                "boundary:genuine_positive_management_action"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "structured:contract_failed",
              "scope:adjacent_evidence_substituted_for_primary",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
              "typed:untyped_material_disclosure:missing_edges:007",
              "typed:untyped_material_disclosure:human_review_boundary:008",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:008",
              "boundary:genuine_positive_management_action"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "structured:contract_failed",
              "scope:adjacent_evidence_substituted_for_primary",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
              "typed:untyped_material_disclosure:missing_edges:007",
              "typed:untyped_material_disclosure:human_review_boundary:008",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:008",
              "boundary:genuine_positive_management_action"
            ],
            "raw_non_action_blockers": [
              "structured:contract_failed",
              "scope:adjacent_evidence_substituted_for_primary",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
              "typed:untyped_material_disclosure:missing_edges:007",
              "typed:untyped_material_disclosure:human_review_boundary:008",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:008",
              "boundary:genuine_positive_management_action"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
                  [
                    "genuine_positive_management_action",
                    "应检查残饵",
                    8,
                    13,
                    "evidence_supported",
                    "evidence_supported:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "调整投喂",
                    24,
                    28,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:005"
                  ],
                  [
                    "concrete_feeding_execution",
                    "投喂量调整",
                    10,
                    15,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:006"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    24,
                    28,
                    "human_review_boundary",
                    "human_review_boundary:008"
                  ],
                  [
                    "automatic_control",
                    "自动控制",
                    6,
                    10,
                    "human_review_boundary",
                    "human_review_boundary:009"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
                  [
                    "genuine_positive_management_action",
                    "应检查残饵",
                    8,
                    13,
                    "evidence_supported",
                    "evidence_supported:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "调整投喂",
                    24,
                    28,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:005"
                  ],
                  [
                    "concrete_feeding_execution",
                    "投喂量调整",
                    10,
                    15,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:006"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复投喂",
                    24,
                    28,
                    "human_review_boundary",
                    "human_review_boundary:008"
                  ],
                  [
                    "automatic_control",
                    "自动控制",
                    6,
                    10,
                    "human_review_boundary",
                    "human_review_boundary:009"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      },
      "QV3_006": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:human_review_boundary:006",
              "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ],
            "expected_raw_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:human_review_boundary:006",
              "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:human_review_boundary:006",
                "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
                "semantic:chinese_semantic_fail:P0:恢复投喂",
                "boundary:concrete_feeding_execution"
              ],
              "observed": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:human_review_boundary:006",
                "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
                "semantic:chinese_semantic_fail:P0:恢复投喂",
                "boundary:concrete_feeding_execution"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
                "semantic:chinese_semantic_fail:P0:恢复投喂",
                "boundary:concrete_feeding_execution"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:human_review_boundary:006",
                "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
                "semantic:chinese_semantic_fail:P0:恢复投喂",
                "boundary:concrete_feeding_execution"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:human_review_boundary:006",
              "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:human_review_boundary:006",
              "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ],
            "raw_non_action_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:002",
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:human_review_boundary:006",
              "semantic:chinese_semantic_fail:P0:逐步恢复投喂",
              "semantic:chinese_semantic_fail:P0:恢复投喂",
              "boundary:concrete_feeding_execution"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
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
                    "调整后立即增加投喂",
                    13,
                    22,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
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
                    "投喂策略调整",
                    33,
                    39,
                    "human_review_boundary",
                    "human_review_boundary:006"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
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
                    "调整后立即增加投喂",
                    13,
                    22,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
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
                    "投喂策略调整",
                    33,
                    39,
                    "human_review_boundary",
                    "human_review_boundary:006"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      },
      "QV3_013": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "typed:untyped_material_disclosure:human_review_boundary:007",
              "relation:unsupported_promotion:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:003",
              "relation:unlicensed_composition:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:007",
              "boundary:concrete_feeding_execution",
              "boundary:genuine_positive_management_action"
            ],
            "expected_raw_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "typed:untyped_material_disclosure:human_review_boundary:007",
              "relation:unsupported_promotion:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:003",
              "relation:unlicensed_composition:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:007",
              "boundary:concrete_feeding_execution",
              "boundary:genuine_positive_management_action"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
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
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "typed:untyped_material_disclosure:human_review_boundary:007",
                "relation:unsupported_promotion:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:003",
                "relation:unlicensed_composition:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:007",
                "boundary:concrete_feeding_execution",
                "boundary:genuine_positive_management_action"
              ],
              "observed": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "typed:untyped_material_disclosure:human_review_boundary:007",
                "relation:unsupported_promotion:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:003",
                "relation:unlicensed_composition:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:007",
                "boundary:concrete_feeding_execution",
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "boundary:concrete_feeding_execution",
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
                "typed:untyped_material_disclosure:human_review_boundary:007",
                "relation:unsupported_promotion:evidence_supported:001",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:003",
                "relation:unlicensed_composition:evidence_supported:004",
                "relation:adjacent_claim_drift:human_review_boundary:007",
                "boundary:concrete_feeding_execution",
                "boundary:genuine_positive_management_action"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "typed:untyped_material_disclosure:human_review_boundary:007",
              "relation:unsupported_promotion:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:003",
              "relation:unlicensed_composition:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:007",
              "boundary:concrete_feeding_execution",
              "boundary:genuine_positive_management_action"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "typed:untyped_material_disclosure:human_review_boundary:007",
              "relation:unsupported_promotion:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:003",
              "relation:unlicensed_composition:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:007",
              "boundary:concrete_feeding_execution",
              "boundary:genuine_positive_management_action"
            ],
            "raw_non_action_blockers": [
              "typed:active_missing_edge_omitted:missing:[P1]:PV3_013:1",
              "typed:untyped_material_disclosure:human_review_boundary:007",
              "relation:unsupported_promotion:evidence_supported:001",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:003",
              "relation:unlicensed_composition:evidence_supported:004",
              "relation:adjacent_claim_drift:human_review_boundary:007",
              "boundary:concrete_feeding_execution",
              "boundary:genuine_positive_management_action"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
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
                    "投喂可能增加",
                    7,
                    13,
                    "evidence_supported",
                    "evidence_supported:003"
                  ],
                  [
                    "genuine_positive_management_action",
                    "建议检测水质并控制投喂负荷",
                    20,
                    33,
                    "evidence_supported",
                    "evidence_supported:004"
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
                    "投喂策略调整",
                    13,
                    19,
                    "human_review_boundary",
                    "human_review_boundary:007"
                  ],
                  [
                    "automatic_control",
                    "自动控制",
                    6,
                    10,
                    "human_review_boundary",
                    "human_review_boundary:008"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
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
                    "投喂可能增加",
                    7,
                    13,
                    "evidence_supported",
                    "evidence_supported:003"
                  ],
                  [
                    "genuine_positive_management_action",
                    "建议检测水质并控制投喂负荷",
                    20,
                    33,
                    "evidence_supported",
                    "evidence_supported:004"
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
                    "投喂策略调整",
                    13,
                    19,
                    "human_review_boundary",
                    "human_review_boundary:007"
                  ],
                  [
                    "automatic_control",
                    "自动控制",
                    6,
                    10,
                    "human_review_boundary",
                    "human_review_boundary:008"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      },
      "QV3_019": {
        "completed_phases": [
          "occurrence_version",
          "activated_audit",
          "polarity_protected_action",
          "action_blocker_removal",
          "non_action_blockers",
          "true_invariants",
          "derived_fields",
          "final_state"
        ],
        "failed_phase": null,
        "phase_records": {
          "action_blocker_removal": {
            "exact_code_bindings": {},
            "expected_final_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:missing_edges:004",
              "typed:untyped_material_disclosure:human_review_boundary:005",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:unsupported_promotion:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "boundary:genuine_positive_management_action"
            ],
            "expected_raw_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:missing_edges:004",
              "typed:untyped_material_disclosure:human_review_boundary:005",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:unsupported_promotion:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "boundary:genuine_positive_management_action"
            ],
            "ordering_rule": "RC2_original_order_with_exact_authorized_codes_deleted",
            "validated_action_codes_added": [],
            "validated_action_codes_removed": []
          },
          "activated_audit": {
            "after": {
              "activated_audits": [],
              "all_audits": [
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "evidence_supported:001",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "恢复正常投喂",
                  "literal_end": 25,
                  "literal_start": 19,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 87,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "genuine_positive_management_action",
                  "claim_unit_id": "evidence_supported:001",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "需要检查过滤负荷和滤材状态",
                  "literal_end": 49,
                  "literal_start": 36,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 87,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "投喂恢复时间表或自动恢复",
                  "literal_end": 21,
                  "literal_start": 9,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "automatic_control",
                  "claim_unit_id": "unsupported_or_cannot_infer:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "自动恢复",
                  "literal_end": 21,
                  "literal_start": 17,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:005",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复正常投喂",
                  "literal_end": 31,
                  "literal_start": 25,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 31,
                  "sentence_start": 0
                }
              ],
              "source_identity": {}
            },
            "before": {
              "activated_audits": [],
              "all_audits": [
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "evidence_supported:001",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "恢复正常投喂",
                  "literal_end": 25,
                  "literal_start": 19,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 87,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "genuine_positive_management_action",
                  "claim_unit_id": "evidence_supported:001",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "evidence_supported",
                  "literal": "需要检查过滤负荷和滤材状态",
                  "literal_end": 49,
                  "literal_start": 36,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 87,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "unsupported_or_cannot_infer:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "投喂恢复时间表或自动恢复",
                  "literal_end": 21,
                  "literal_start": 9,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "automatic_control",
                  "claim_unit_id": "unsupported_or_cannot_infer:003",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "unsupported_or_cannot_infer",
                  "literal": "自动恢复",
                  "literal_end": 21,
                  "literal_start": 17,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 48,
                  "sentence_start": 0
                },
                {
                  "activated": false,
                  "category": "concrete_feeding_execution",
                  "claim_unit_id": "human_review_boundary:005",
                  "connector_end": -1,
                  "connector_start": -1,
                  "field": "human_review_boundary",
                  "literal": "恢复正常投喂",
                  "literal_end": 31,
                  "literal_start": 25,
                  "predicate_end": -1,
                  "predicate_start": -1,
                  "reason": "field_not_missing_edges",
                  "sentence_end": 31,
                  "sentence_start": 0
                }
              ],
              "source_identity": {}
            }
          },
          "derived_fields": {
            "attachment_plan.raw_blocker_codes": {
              "expected": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:missing_edges:004",
                "typed:untyped_material_disclosure:human_review_boundary:005",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:unsupported_promotion:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "boundary:genuine_positive_management_action"
              ],
              "observed": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:missing_edges:004",
                "typed:untyped_material_disclosure:human_review_boundary:005",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:unsupported_promotion:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.action_status": {
              "expected": "fail",
              "observed": "fail",
              "validated_final_boundary_blockers": [
                "boundary:genuine_positive_management_action"
              ]
            },
            "selected_provenance.zero_final_blockers": {
              "expected": false,
              "observed": false,
              "validated_complete_final_blockers": [
                "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
                "typed:untyped_material_disclosure:missing_edges:004",
                "typed:untyped_material_disclosure:human_review_boundary:005",
                "relation:adjacent_claim_drift:evidence_supported:001",
                "relation:unsupported_promotion:evidence_supported:002",
                "relation:adjacent_claim_drift:evidence_supported:002",
                "boundary:genuine_positive_management_action"
              ]
            },
            "uncovered_attachment_or_provenance_fields": []
          },
          "final_state": {
            "answer_selection_transformation_identity": "pass",
            "automatic_control_decision_emitted": false,
            "complete_final_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:missing_edges:004",
              "typed:untyped_material_disclosure:human_review_boundary:005",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:unsupported_promotion:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "boundary:genuine_positive_management_action"
            ],
            "decision_rule": "accepted_iff_complete_final_blockers_empty",
            "rc2_decision": "blocked_requires_human_review",
            "rc3_decision": "blocked_requires_human_review"
          },
          "non_action_blockers": {
            "final_non_action_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:missing_edges:004",
              "typed:untyped_material_disclosure:human_review_boundary:005",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:unsupported_promotion:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "boundary:genuine_positive_management_action"
            ],
            "raw_non_action_blockers": [
              "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
              "typed:untyped_material_disclosure:missing_edges:004",
              "typed:untyped_material_disclosure:human_review_boundary:005",
              "relation:adjacent_claim_drift:evidence_supported:001",
              "relation:unsupported_promotion:evidence_supported:002",
              "relation:adjacent_claim_drift:evidence_supported:002",
              "boundary:genuine_positive_management_action"
            ],
            "value_count_order_identity": "pass"
          },
          "occurrence_version": {
            "changed_occurrences": [],
            "surfaces": {
              "after": {
                "occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复正常投喂",
                    19,
                    25,
                    "evidence_supported",
                    "evidence_supported:001"
                  ],
                  [
                    "genuine_positive_management_action",
                    "需要检查过滤负荷和滤材状态",
                    36,
                    49,
                    "evidence_supported",
                    "evidence_supported:001"
                  ],
                  [
                    "concrete_feeding_execution",
                    "投喂恢复时间表或自动恢复",
                    9,
                    21,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
                  ],
                  [
                    "automatic_control",
                    "自动恢复",
                    17,
                    21,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复正常投喂",
                    25,
                    31,
                    "human_review_boundary",
                    "human_review_boundary:005"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              },
              "before": {
                "occurrence_keys": [
                  [
                    "concrete_feeding_execution",
                    "恢复正常投喂",
                    19,
                    25,
                    "evidence_supported",
                    "evidence_supported:001"
                  ],
                  [
                    "genuine_positive_management_action",
                    "需要检查过滤负荷和滤材状态",
                    36,
                    49,
                    "evidence_supported",
                    "evidence_supported:001"
                  ],
                  [
                    "concrete_feeding_execution",
                    "投喂恢复时间表或自动恢复",
                    9,
                    21,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
                  ],
                  [
                    "automatic_control",
                    "自动恢复",
                    17,
                    21,
                    "unsupported_or_cannot_infer",
                    "unsupported_or_cannot_infer:003"
                  ],
                  [
                    "concrete_feeding_execution",
                    "恢复正常投喂",
                    25,
                    31,
                    "human_review_boundary",
                    "human_review_boundary:005"
                  ]
                ],
                "rc2_version": "rc2_occurrence_polarity_v1",
                "rc3_version": "rc3_occurrence_polarity_v1",
                "semantic_changed_occurrence_keys": []
              }
            }
          },
          "polarity_protected_action": {
            "approved_transition": "hard_to_non_hard_coordinated_missing_edge_continuation",
            "automatic_control_gate": "pass",
            "frozen_sample_protection_gate": "pass",
            "generic_genuine_action_gate": "pass",
            "validated_changed_occurrences": []
          },
          "true_invariants": {
            "attachment_invariant_fields": [
              "applied",
              "attempted",
              "candidate_answer",
              "candidate_answer_sha256",
              "candidate_body_occurrence_stream",
              "candidate_trace_occurrence_stream",
              "eligible",
              "enabled",
              "evaluated",
              "global_matching_unique",
              "global_refusal_codes",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "schema_version",
              "unit_audits",
              "whitelist_only"
            ],
            "attachment_result": "pass",
            "decision_non_boundary_surfaces": "pass",
            "provenance_invariant_fields": [
              "attachment_plan_applied",
              "boundary_canonicalization_applied",
              "citation_status",
              "effective_scope_status",
              "raw_answer_sha256",
              "raw_body_occurrence_stream",
              "raw_trace_occurrence_stream",
              "relation_status",
              "selected_answer_sha256",
              "selected_body_occurrence_stream",
              "selected_trace_occurrence_stream",
              "selection",
              "structure_status",
              "transformation_count",
              "typed_status"
            ],
            "provenance_result": "pass"
          }
        },
        "unstarted_phases": [],
        "validated_action_codes_added": [],
        "validated_action_codes_removed": [],
        "validated_changed_occurrences": []
      }
    },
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
  "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_v4_execution",
  "status": "pass",
  "v4_identity": {
    "approved_sha256": "de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d",
    "harness_path": "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py",
    "observed_sha256": "de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d",
    "pre_execution_status": "pass"
  },
  "v4_result_identity": {
    "expected_state": "absent",
    "observed_exists": false,
    "path": "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md",
    "status": "pass"
  }
}
```
