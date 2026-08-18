# RC3 existing RC2 fresh-artifact bounded replay result

```json
{
  "artifact": {
    "bytes": 972522,
    "path": "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md",
    "sha256": "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3"
  },
  "completed_samples": [],
  "first_mismatch": {
    "expected": {
      "direct_global_ids": [],
      "hard_failure_reasons": [],
      "has_valid_alias": true,
      "invalid_aliases": [],
      "malformed_occurrences": [],
      "occurrences": [
        {
          "alias_map_member": true,
          "end": 65,
          "kind": "exact_local_alias",
          "parsed_alias": "[E1]",
          "raw_surface": "[E1]",
          "start": 61
        },
        {
          "alias_map_member": true,
          "end": 93,
          "kind": "exact_local_alias",
          "parsed_alias": "[E2]",
          "raw_surface": "[E2]",
          "start": 89
        },
        {
          "alias_map_member": true,
          "end": 314,
          "kind": "exact_local_alias",
          "parsed_alias": "[E1]",
          "raw_surface": "[E1]",
          "start": 310
        },
        {
          "alias_map_member": true,
          "end": 320,
          "kind": "exact_local_alias",
          "parsed_alias": "[E2]",
          "raw_surface": "[E2]",
          "start": 316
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
    },
    "observed": {
      "direct_global_ids": [],
      "hard_failure_reasons": [],
      "has_valid_alias": true,
      "invalid_aliases": [],
      "malformed_occurrences": [],
      "occurrences": [
        {
          "alias_map_member": true,
          "end": 65,
          "kind": "exact_local_alias",
          "parsed_alias": "[E1]",
          "raw_surface": "[E1]",
          "start": 61
        },
        {
          "alias_map_member": true,
          "end": 93,
          "kind": "exact_local_alias",
          "parsed_alias": "[E2]",
          "raw_surface": "[E2]",
          "start": 89
        },
        {
          "alias_map_member": true,
          "end": 314,
          "kind": "exact_local_alias",
          "parsed_alias": "[E1]",
          "raw_surface": "[E1]",
          "start": 310
        },
        {
          "alias_map_member": true,
          "end": 320,
          "kind": "exact_local_alias",
          "parsed_alias": "[E2]",
          "raw_surface": "[E2]",
          "start": 316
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
    },
    "path": "P30_NEW_01.rc2_baseline.alias_surface_scan_json"
  },
  "identity": {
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
    "identity_gate": "pass",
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
    "selected_provenance_raw": 7
  },
  "interpretation": "counterfactual controller replay of immutable RC2 provider output; not a provider pass, hold7 pass, stability result, or causal claim",
  "operation_counts": {
    "dry_run": 0,
    "generation": 0,
    "provider": 0,
    "replay": 1,
    "retrieval": 0
  },
  "source_hashes": {
    "evidence_constrained_explanation_controller_v1.py": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
    "run_evidence_constrained_path_tests_v3.py": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
    "semantic_boundary_taxonomy.py": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113"
  },
  "stage": "RC3_existing_RC2_fresh_artifact_bounded_replay_execution",
  "status": "failed_closed"
}
```
