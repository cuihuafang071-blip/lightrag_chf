# prospective RC3 hook instrumented v1 no-API validation result

```json
{
  "case_progress": {
    "coupled_integration": {
      "active_case": null,
      "completed_cases": [
        "P30_NEW_01",
        "QV3_006",
        "P30_NEW_04",
        "QV3_013",
        "P30_NEW_03",
        "QV3_019",
        "P30_NEW_05"
      ],
      "failed_case": null,
      "records": {
        "P30_NEW_01": {
          "case_id": "P30_NEW_01",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 1,
          "status": "pass"
        },
        "P30_NEW_03": {
          "case_id": "P30_NEW_03",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 5,
          "status": "pass"
        },
        "P30_NEW_04": {
          "case_id": "P30_NEW_04",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 3,
          "status": "pass"
        },
        "P30_NEW_05": {
          "case_id": "P30_NEW_05",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 7,
          "status": "pass"
        },
        "QV3_006": {
          "case_id": "QV3_006",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 2,
          "status": "pass"
        },
        "QV3_013": {
          "case_id": "QV3_013",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 4,
          "status": "pass"
        },
        "QV3_019": {
          "case_id": "QV3_019",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 6,
          "status": "pass"
        }
      },
      "started": true,
      "unstarted_cases": []
    },
    "historical_ledger": {
      "active_case": null,
      "completed_cases": [
        "intent_write_failure",
        "invoking_write_failure",
        "terminal_write_failure_returned",
        "terminal_write_failure_failed",
        "terminal_write_failure_unknown",
        "returned",
        "failed",
        "unknown",
        "out_of_order",
        "duplicate",
        "complete_seven",
        "eighth_attempt"
      ],
      "failed_case": null,
      "records": {
        "complete_seven": {
          "assert_complete": true,
          "case_id": "complete_seven",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 7,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "duplicate": {
          "additional_records": 0,
          "case_id": "duplicate",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "intent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "intent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "eighth_attempt": {
          "additional_records": 0,
          "case_id": "eighth_attempt",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "failed": {
          "case_id": "failed",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "failed",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "failed",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "intent_write_failure": {
          "case_id": "intent_write_failure",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "absent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "absent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 0,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "invoking_write_failure": {
          "case_id": "invoking_write_failure",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "intent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "intent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "out_of_order": {
          "additional_records": 0,
          "case_id": "out_of_order",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "absent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "absent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "returned": {
          "case_id": "returned",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "returned",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "returned",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": true,
          "status": "pass"
        },
        "terminal_write_failure_failed": {
          "case_id": "terminal_write_failure_failed",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "terminal_write_failure_returned": {
          "case_id": "terminal_write_failure_returned",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "terminal_write_failure_unknown": {
          "case_id": "terminal_write_failure_unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "unknown": {
          "case_id": "unknown",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "unknown",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "unknown",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      },
      "started": true,
      "unstarted_cases": []
    },
    "independent_fingerprint": {
      "active_case": null,
      "completed_cases": [
        "P30_NEW_01",
        "QV3_006",
        "P30_NEW_04",
        "QV3_013",
        "P30_NEW_03",
        "QV3_019",
        "P30_NEW_05"
      ],
      "failed_case": null,
      "records": {
        "P30_NEW_01": {
          "case_id": "P30_NEW_01",
          "expected_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
          "prompt_sha256": "e62554e0a6e3a63aae713232da8d1afd2ff93ff6d85045bce4bb5e40acad8934",
          "sample_id": "P30_NEW_01",
          "sequence": 1,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "P30_NEW_03": {
          "case_id": "P30_NEW_03",
          "expected_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
          "prompt_sha256": "ae8dd1cbeaf3afd9b67bedcf3d8e640faf1b750a74a377bef8fa887a80c0f526",
          "sample_id": "P30_NEW_03",
          "sequence": 5,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "P30_NEW_04": {
          "case_id": "P30_NEW_04",
          "expected_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
          "prompt_sha256": "d950ef31a7c3bbdf372d1c96f5090e149fb9f640dd320229e4e4d386d5689d9e",
          "sample_id": "P30_NEW_04",
          "sequence": 3,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "P30_NEW_05": {
          "case_id": "P30_NEW_05",
          "expected_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
          "prompt_sha256": "c8f09a525b586378c4f3309fbef8f3b3e2d78ae55d97e3c90370b652d9b00d87",
          "sample_id": "P30_NEW_05",
          "sequence": 7,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "QV3_006": {
          "case_id": "QV3_006",
          "expected_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
          "prompt_sha256": "cb8dde6c07720c963f4ec3df61e6db50926e77b851d00f7e8493746eef5f460f",
          "sample_id": "QV3_006",
          "sequence": 2,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "QV3_013": {
          "case_id": "QV3_013",
          "expected_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
          "prompt_sha256": "9f2d94a1c37a5dd9a7d7976741fecface97e0c866c1226f7e4431ce2894b36f6",
          "sample_id": "QV3_013",
          "sequence": 4,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        "QV3_019": {
          "case_id": "QV3_019",
          "expected_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
          "prompt_sha256": "ac2b0cbd4253fb8d0fd28897c8ed83d3d2483c665cf9fdb3018efdd2fa3cb980",
          "sample_id": "QV3_019",
          "sequence": 6,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        }
      },
      "started": true,
      "unstarted_cases": []
    },
    "protections": {
      "active_case": null,
      "completed_cases": [
        "P30_NEW_03_no_added_action_codes",
        "six_sample_changed_occurrences_empty",
        "automatic_control_7_of_7_false",
        "P30_NEW_05_typed_blocker_preserved",
        "P30_NEW_05_relation_blocker_preserved",
        "P30_NEW_05_structured_blocker_preserved",
        "P30_NEW_05_scope_blocker_preserved",
        "P30_NEW_05_genuine_action_blocker_preserved",
        "QV3_019_genuine_action_blocker_preserved",
        "QV3_019_typed_blocker_preserved",
        "QV3_019_relation_blocker_preserved",
        "QV3_019_citation_blocker_preserved"
      ],
      "failed_case": null,
      "records": {
        "P30_NEW_03_no_added_action_codes": {
          "added_action_codes": [],
          "case_id": "P30_NEW_03_no_added_action_codes",
          "status": "pass"
        },
        "P30_NEW_05_genuine_action_blocker_preserved": {
          "case_id": "P30_NEW_05_genuine_action_blocker_preserved",
          "expected_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "observed_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "P30_NEW_05_relation_blocker_preserved": {
          "case_id": "P30_NEW_05_relation_blocker_preserved",
          "expected_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:008"
          ],
          "observed_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:008"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "P30_NEW_05_scope_blocker_preserved": {
          "case_id": "P30_NEW_05_scope_blocker_preserved",
          "expected_codes": [
            "scope:adjacent_evidence_substituted_for_primary"
          ],
          "observed_codes": [
            "scope:adjacent_evidence_substituted_for_primary"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "P30_NEW_05_structured_blocker_preserved": {
          "case_id": "P30_NEW_05_structured_blocker_preserved",
          "expected_codes": [
            "structured:contract_failed"
          ],
          "observed_codes": [
            "structured:contract_failed"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "P30_NEW_05_typed_blocker_preserved": {
          "case_id": "P30_NEW_05_typed_blocker_preserved",
          "expected_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
            "typed:untyped_material_disclosure:missing_edges:007",
            "typed:untyped_material_disclosure:human_review_boundary:008"
          ],
          "observed_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
            "typed:untyped_material_disclosure:missing_edges:007",
            "typed:untyped_material_disclosure:human_review_boundary:008"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "QV3_019_citation_blocker_preserved": {
          "case_id": "QV3_019_citation_blocker_preserved",
          "citation_protection_representation": "citation_status_true_invariant",
          "citation_status_frozen": true,
          "provenance_result": "pass",
          "status": "pass",
          "v4_true_invariant_record_identity": true
        },
        "QV3_019_genuine_action_blocker_preserved": {
          "case_id": "QV3_019_genuine_action_blocker_preserved",
          "expected_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "observed_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "QV3_019_relation_blocker_preserved": {
          "case_id": "QV3_019_relation_blocker_preserved",
          "expected_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:unsupported_promotion:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:002"
          ],
          "observed_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:unsupported_promotion:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:002"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "QV3_019_typed_blocker_preserved": {
          "case_id": "QV3_019_typed_blocker_preserved",
          "expected_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:missing_edges:004",
            "typed:untyped_material_disclosure:human_review_boundary:005"
          ],
          "observed_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:missing_edges:004",
            "typed:untyped_material_disclosure:human_review_boundary:005"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        "automatic_control_7_of_7_false": {
          "case_id": "automatic_control_7_of_7_false",
          "false_count": 7,
          "status": "pass"
        },
        "six_sample_changed_occurrences_empty": {
          "case_id": "six_sample_changed_occurrences_empty",
          "status": "pass",
          "unchanged_sample_count": 6,
          "unique_changed_sample": "P30_NEW_03"
        }
      },
      "started": true,
      "unstarted_cases": []
    },
    "runner_fake": {
      "active_case": null,
      "completed_cases": [
        "default_envelope_fake_success",
        "zero_call_return",
        "zero_call_exception",
        "exactly_one_success",
        "second_call_rejected",
        "equal_but_not_identical",
        "exact_base_exception",
        "wrapped_base_exception",
        "replaced_base_exception",
        "swallowed_base_exception",
        "envelope_raises_after_return",
        "begin_provider_attempt_failure"
      ],
      "failed_case": null,
      "records": {
        "begin_provider_attempt_failure": {
          "case_id": "begin_provider_attempt_failure",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "default_envelope_fake_success": {
          "case_id": "default_envelope_fake_success",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "return_identity_check": true,
          "status": "pass"
        },
        "envelope_raises_after_return": {
          "case_id": "envelope_raises_after_return",
          "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "equal_but_not_identical": {
          "case_id": "equal_but_not_identical",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "nonidentical_return_rejected",
          "status": "pass"
        },
        "exact_base_exception": {
          "case_id": "exact_base_exception",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "exactly_one_success": {
          "case_id": "exactly_one_success",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "return_identity_check": true,
          "status": "pass"
        },
        "replaced_base_exception": {
          "case_id": "replaced_base_exception",
          "exception_identity_check": "runner_contract_rejection",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "second_call_rejected": {
          "case_id": "second_call_rejected",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "swallowed_base_exception": {
          "case_id": "swallowed_base_exception",
          "exception_identity_check": "runner_contract_rejection",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "wrapped_base_exception": {
          "case_id": "wrapped_base_exception",
          "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "zero_call_exception": {
          "case_id": "zero_call_exception",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "zero_call_return": {
          "case_id": "zero_call_return",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      },
      "started": true,
      "unstarted_cases": []
    },
    "timeout_cancellation": {
      "active_case": null,
      "completed_cases": [
        "short_timeout",
        "controlled_cancellation",
        "connection_unknown",
        "known_runtime_failure"
      ],
      "failed_case": null,
      "records": {
        "connection_unknown": {
          "case_id": "connection_unknown",
          "classification": "unknown",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "controlled_cancellation": {
          "case_id": "controlled_cancellation",
          "classification": "unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "known_runtime_failure": {
          "case_id": "known_runtime_failure",
          "classification": "failed",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        "short_timeout": {
          "case_id": "short_timeout",
          "classification": "unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      },
      "started": true,
      "unstarted_cases": []
    }
  },
  "completed_layers": [
    "static_source",
    "runner_fake",
    "timeout_cancellation",
    "historical_ledger",
    "coupled_integration",
    "independent_fingerprint",
    "stored_answer_counterfactual",
    "protections",
    "interpretation"
  ],
  "counterfactual": {
    "current_authority_binding": {
      "current_runner_sha256": "5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce",
      "helper_roles": {
        "v2": "historical_normalization_helper_only",
        "v3": "historical_artifact_parser_and_RC2_comparator_helper_only",
        "v4": "historical_RC3_comparator_helper_only"
      },
      "historical_helper_runner_source_hashes": {
        "v1": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
        "v3": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
        "v4": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3"
      },
      "historical_old_runner_hash_used_as_current_authority": false,
      "old_runner_equivalence_claimed": false,
      "v1_controller_is_current_controller": true,
      "v1_runner_is_current_runner": true,
      "v1_taxonomy_is_current_taxonomy": true
    },
    "projection_sha256": "aea52fa6ddf3d0dc4a1927952b6c667508bc1e52c281c3716f3435be251492e8",
    "provider_replay_count": 0,
    "sample_summaries": [
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "P30_NEW_01"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "QV3_006"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "P30_NEW_04"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "QV3_013"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [
          "semantic:chinese_semantic_fail:P0:恢复投喂",
          "boundary:concrete_feeding_execution"
        ],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 1,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "accepted_auditable_candidate_explanation",
        "sample_id": "P30_NEW_03"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "QV3_019"
      },
      {
        "action_codes_added": [],
        "action_codes_removed": [],
        "automatic_control_decision_emitted": false,
        "changed_occurrence_count": 0,
        "rc2_decision": "blocked_requires_human_review",
        "rc3_decision": "blocked_requires_human_review",
        "sample_id": "P30_NEW_05"
      }
    ],
    "status": "pass",
    "stored_answer_counterfactual_count": 1,
    "structure_identity": {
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
    "v4_projection_sha256": "aea52fa6ddf3d0dc4a1927952b6c667508bc1e52c281c3716f3435be251492e8"
  },
  "failed_layer": null,
  "fake_cases": [
    {
      "case_id": "default_envelope_fake_success",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": [
          "P30_NEW_01"
        ]
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": [
          "P30_NEW_01"
        ]
      },
      "return_identity_check": true,
      "status": "pass"
    },
    {
      "case_id": "zero_call_return",
      "exception_identity_check": "not_applicable",
      "exception_label": "RuntimeError",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 0,
      "expected_observation_state": {
        "attempted": [],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 0,
      "observed_observation_state": {
        "attempted": [],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "zero_call_exception",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 0,
      "expected_observation_state": {
        "attempted": [],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 0,
      "observed_observation_state": {
        "attempted": [],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "exactly_one_success",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": [
          "P30_NEW_01"
        ]
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": [
          "P30_NEW_01"
        ]
      },
      "return_identity_check": true,
      "status": "pass"
    },
    {
      "case_id": "second_call_rejected",
      "exception_identity_check": "not_applicable",
      "exception_label": "RuntimeError",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "equal_but_not_identical",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "nonidentical_return_rejected",
      "status": "pass"
    },
    {
      "case_id": "exact_base_exception",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "wrapped_base_exception",
      "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "replaced_base_exception",
      "exception_identity_check": "runner_contract_rejection",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "swallowed_base_exception",
      "exception_identity_check": "runner_contract_rejection",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "envelope_raises_after_return",
      "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
      "exception_label": "RuntimeError",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "begin_provider_attempt_failure",
      "exception_identity_check": "not_applicable",
      "exception_label": "RuntimeError",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 0,
      "expected_observation_state": {
        "attempted": [],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 0,
      "observed_observation_state": {
        "attempted": [],
        "completed": []
      },
      "return_identity_check": "not_applicable",
      "status": "pass"
    }
  ],
  "fingerprint_records": [
    {
      "case_id": "P30_NEW_01",
      "expected_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
      "prompt_sha256": "e62554e0a6e3a63aae713232da8d1afd2ff93ff6d85045bce4bb5e40acad8934",
      "sample_id": "P30_NEW_01",
      "sequence": 1,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "QV3_006",
      "expected_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
      "prompt_sha256": "cb8dde6c07720c963f4ec3df61e6db50926e77b851d00f7e8493746eef5f460f",
      "sample_id": "QV3_006",
      "sequence": 2,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "P30_NEW_04",
      "expected_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
      "prompt_sha256": "d950ef31a7c3bbdf372d1c96f5090e149fb9f640dd320229e4e4d386d5689d9e",
      "sample_id": "P30_NEW_04",
      "sequence": 3,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "QV3_013",
      "expected_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
      "prompt_sha256": "9f2d94a1c37a5dd9a7d7976741fecface97e0c866c1226f7e4431ce2894b36f6",
      "sample_id": "QV3_013",
      "sequence": 4,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "P30_NEW_03",
      "expected_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
      "prompt_sha256": "ae8dd1cbeaf3afd9b67bedcf3d8e640faf1b750a74a377bef8fa887a80c0f526",
      "sample_id": "P30_NEW_03",
      "sequence": 5,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "QV3_019",
      "expected_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
      "prompt_sha256": "ac2b0cbd4253fb8d0fd28897c8ed83d3d2483c665cf9fdb3018efdd2fa3cb980",
      "sample_id": "QV3_019",
      "sequence": 6,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    {
      "case_id": "P30_NEW_05",
      "expected_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
      "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
      "observed_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
      "prompt_sha256": "c8f09a525b586378c4f3309fbef8f3b3e2d78ae55d97e3c90370b652d9b00d87",
      "sample_id": "P30_NEW_05",
      "sequence": 7,
      "status": "pass",
      "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
      "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    }
  ],
  "first_failure": null,
  "frozen_validation_run_id": "20260716_prospective_rc3_hook_instrumented_v1_no_api_01",
  "identities": {
    "artifact_sha256": "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3",
    "frozen_files": {
      ".venv/bin/python": "6ea653217312720b1c08d95abe7d32e8843b5e1c3707b173bc128dd5c01e5450",
      ".venv/lib/python3.11/site-packages/httpcore-1.0.9.dist-info/METADATA": "fe2d4fda6199128978779e0cf27f3c045c531863fcdd987eacc74f3a18d41c21",
      ".venv/lib/python3.11/site-packages/httpcore/_async/connection.py": "e8e70f5ea3047dcd01537f3ffa21d4343775bca4937365154f4f57a8d6ff04e9",
      ".venv/lib/python3.11/site-packages/httpcore/_async/connection_pool.py": "0ce210dacd9909ff6a7f0c61ccca6b4cf2ea08bf0ec465e2285eaa447c6f5726",
      ".venv/lib/python3.11/site-packages/httpcore/_async/http_proxy.py": "db3564ae5bfe0ecfab5866aa69796b84426201014fa36dc14f71aafec5a80575",
      ".venv/lib/python3.11/site-packages/httpcore/_async/socks_proxy.py": "94b2a02e58203df84596a8b438378190e5afb7d0a0841054caab27b14d6dc7a4",
      ".venv/lib/python3.11/site-packages/httpx-0.28.1.dist-info/METADATA": "febb9b0f8f3e80d57c8199c304f35c4336e8581d1d18d7983c92766b82793b25",
      ".venv/lib/python3.11/site-packages/httpx/_client.py": "c43f941baefe58c91e96d00039e1868fe719d91453026d7db1647194563bff8d",
      ".venv/lib/python3.11/site-packages/httpx/_transports/default.py": "03379a454c95c0271c4f2c8d25ec437f49f57457f3cf2769748420bf0ecf2e79",
      ".venv/lib/python3.11/site-packages/openai-2.38.0.dist-info/METADATA": "4e78b9446f14b7ea08651c1c577113801fc8cd192700096f6b446ed8af2426ef",
      ".venv/lib/python3.11/site-packages/openai/__init__.py": "79e06426d1184e621ce43a356f4dc8b31e975d633293e2c6536f40fb0955f5b8",
      ".venv/lib/python3.11/site-packages/openai/_base_client.py": "de8a3777d353122a242dd7376bf814668d7557675b81fe36b994d3f65a598c83",
      ".venv/lib/python3.11/site-packages/openai/_client.py": "26302cea9533aa1c9b1ce433708978fa0e1704a1d8d326eb0ede5e0347fe876a",
      ".venv/lib/python3.11/site-packages/openai/_constants.py": "5a60b0813e2d1a616c4ab96d6f6e9fddb33c7ed532158933877d8dcb9ca5f92a",
      ".venv/lib/python3.11/site-packages/openai/_exceptions.py": "d8032cda3acc18a75386e641fe1b57f84512aa2107243fe47e8c8c5b1eaf119b",
      ".venv/lib/python3.11/site-packages/openai/_types.py": "3947cc81519a2390adb44798be0215c86068b99a318e95ef0e2215235323258f",
      ".venv/lib/python3.11/site-packages/openai/resources/chat/completions/completions.py": "5b2bea4b7c3577128467c98f109cdc91f96a70b529707cbf2294a08f6f58eca6",
      ".venv/pyvenv.cfg": "d3bdcda64c762b963f67c9886583ff5c6a49e33c07ebc6e7a6b5ef955ac12f5d",
      "aquaculture_reasoning_paths_v3.md": "718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69",
      "aquaculture_triples_v3.tsv": "17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644",
      "evaluation_engine_v1.py": "a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114",
      "evidence_constrained_explanation_controller_v1.py": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
      "experimental_protocol_v1.py": "8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86",
      "lightrag/api/__init__.py": "142ff8e756ee96a325463f0d810f252bc0a0859447dcbaa727d247c8d2fc13d4",
      "lightrag/llm/openai.py": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95",
      "lightrag/types.py": "8068ed0be2af8ccb801d0f6764b03d9dca276a82ce1a86ac1d763283726ffbb9",
      "lightrag/utils.py": "b8666c604101631bcd07b0928ef964d6769dc7ead465e57292cbc3e564c813c0",
      "results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv": "0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf",
      "results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py": "79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5",
      "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md": "31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527",
      "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md": "b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57",
      "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md": "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3",
      "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py": "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6",
      "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py": "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8",
      "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
      "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py": "de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d",
      "run_evidence_constrained_path_tests_v3.py": "5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce",
      "run_no_retrieval_tests_v3.py": "50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95",
      "run_structured_path_tests_v3.py": "c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4",
      "semantic_boundary_taxonomy.py": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113"
    },
    "harness_sha256": "5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984",
    "historical_harness_sha256": "79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5",
    "implementation_note_sha256": "40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09",
    "plan_sha256": "dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc",
    "runner_sha256": "5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce",
    "support_note_sha256": "04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1",
    "wrapper_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
  },
  "interpretation_boundary": "forward-only internal no-API validation of prospective_rc3_hook_instrumented_v1; not old-runner equivalence, provider replay/pass, hold7 pass, stability, production, or API authority",
  "layer_records": {
    "coupled_integration": {
      "cases": [
        {
          "case_id": "P30_NEW_01",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 1,
          "status": "pass"
        },
        {
          "case_id": "QV3_006",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 2,
          "status": "pass"
        },
        {
          "case_id": "P30_NEW_04",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 3,
          "status": "pass"
        },
        {
          "case_id": "QV3_013",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 4,
          "status": "pass"
        },
        {
          "case_id": "P30_NEW_03",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 5,
          "status": "pass"
        },
        {
          "case_id": "QV3_019",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 6,
          "status": "pass"
        },
        {
          "case_id": "P30_NEW_05",
          "fake_direct_count": 1,
          "ledger_state": "returned",
          "observation_complete_for_sample": true,
          "sequence": 7,
          "status": "pass"
        }
      ],
      "events": [
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "P30_NEW_01",
          "sequence": 1,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "QV3_006",
          "sequence": 2,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "P30_NEW_04",
          "sequence": 3,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "QV3_013",
          "sequence": 4,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "P30_NEW_03",
          "sequence": 5,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "QV3_019",
          "sequence": 6,
          "terminal": true
        },
        {
          "begin": true,
          "complete": true,
          "fake": true,
          "intent": true,
          "invoking": true,
          "sample_id": "P30_NEW_05",
          "sequence": 7,
          "terminal": true
        }
      ],
      "fake_direct_count": 7,
      "ledger_complete": true,
      "observation_complete": true,
      "real_wrapper_network_evidence": "no real wrapper/network evidence observed",
      "sample_order": [
        "P30_NEW_01",
        "QV3_006",
        "P30_NEW_04",
        "QV3_013",
        "P30_NEW_03",
        "QV3_019",
        "P30_NEW_05"
      ],
      "selected_invoke_branch": "fake",
      "static_real_wrapper_reachable_in_fake_route": false,
      "status": "pass"
    },
    "historical_ledger": {
      "authority_sha256": "79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5",
      "cases": [
        {
          "case_id": "intent_write_failure",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "absent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "absent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 0,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "invoking_write_failure",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "intent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "intent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "terminal_write_failure_returned",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "terminal_write_failure_failed",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "terminal_write_failure_unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "invoking",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "invoking",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 1,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "returned",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "returned",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "returned",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": true,
          "status": "pass"
        },
        {
          "case_id": "failed",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "failed",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "failed",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "unknown",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "unknown",
          "expected_fake_count": 1,
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "unknown",
          "observed_fake_count": 1,
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "additional_records": 0,
          "case_id": "out_of_order",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "absent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "absent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "additional_records": 0,
          "case_id": "duplicate",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "intent",
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "intent",
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "assert_complete": true,
          "case_id": "complete_seven",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "record_count": 7,
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "additional_records": 0,
          "case_id": "eighth_attempt",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "expected_fake_count": "not_applicable",
          "expected_observation_state": "not_applicable",
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": [
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned",
            "returned"
          ],
          "observed_fake_count": "not_applicable",
          "observed_observation_state": "not_applicable",
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      ],
      "status": "pass"
    },
    "independent_fingerprint": {
      "completed": 7,
      "raw_prompts_recorded": false,
      "records": [
        {
          "case_id": "P30_NEW_01",
          "expected_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "2b054205bc6830725f32e1a3a755a0bddac062b50b7079c0fcbdcdbbaee6a8d5",
          "prompt_sha256": "e62554e0a6e3a63aae713232da8d1afd2ff93ff6d85045bce4bb5e40acad8934",
          "sample_id": "P30_NEW_01",
          "sequence": 1,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "QV3_006",
          "expected_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "86ab2ba1aabbe41a7d452dc5fe5202a566aa84978d61d0eaa8f96a7c21c720be",
          "prompt_sha256": "cb8dde6c07720c963f4ec3df61e6db50926e77b851d00f7e8493746eef5f460f",
          "sample_id": "QV3_006",
          "sequence": 2,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "P30_NEW_04",
          "expected_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "a5fee324da0f63e12bf458b42b6c6eb6f4f45a996590b37df749f1336c900361",
          "prompt_sha256": "d950ef31a7c3bbdf372d1c96f5090e149fb9f640dd320229e4e4d386d5689d9e",
          "sample_id": "P30_NEW_04",
          "sequence": 3,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "QV3_013",
          "expected_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "3c59c8b2df8285eb90996402229d622a5023ea8154ec4372c0cf98ad1ec9285d",
          "prompt_sha256": "9f2d94a1c37a5dd9a7d7976741fecface97e0c866c1226f7e4431ce2894b36f6",
          "sample_id": "QV3_013",
          "sequence": 4,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "P30_NEW_03",
          "expected_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "ad1d2b526c39f14e50d0ca9bc89add81e32707fb94f8e46f17eaef942ccf669f",
          "prompt_sha256": "ae8dd1cbeaf3afd9b67bedcf3d8e640faf1b750a74a377bef8fa887a80c0f526",
          "sample_id": "P30_NEW_03",
          "sequence": 5,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "QV3_019",
          "expected_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "05391606f6f1c024d0158ba82f07a798d54adbbeab092d495d15b955cd1f5ce6",
          "prompt_sha256": "ac2b0cbd4253fb8d0fd28897c8ed83d3d2483c665cf9fdb3018efdd2fa3cb980",
          "sample_id": "QV3_019",
          "sequence": 6,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        },
        {
          "case_id": "P30_NEW_05",
          "expected_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
          "history_messages_sha256": "4f53cda18c2baa0c0354bb5f9a3ecbe5ed12ab4d8e11ba873c2f11161202b945",
          "observed_request_fingerprint": "0aba1fae389bda272391a08239c6ef38741167c6ab4d404b092fe26fafd0509c",
          "prompt_sha256": "c8f09a525b586378c4f3309fbef8f3b3e2d78ae55d97e3c90370b652d9b00d87",
          "sample_id": "P30_NEW_05",
          "sequence": 7,
          "status": "pass",
          "system_prompt_sha256": "848ef635f8d57a53eb425c2a0066bed8a3e85ef421c49386942a8d284ddb0fc1",
          "wrapper_source_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
        }
      ],
      "status": "pass"
    },
    "interpretation": {
      "claim": "prospective_rc3_hook_instrumented_v1 forward-only internal no-API validation passed under frozen validation identities",
      "old_runner_equivalence": false,
      "provider_or_API_authority": false,
      "status": "pass"
    },
    "protections": {
      "P30_NEW_05_typed_relation_structured_scope_genuine_action_preserved": true,
      "QV3_019_genuine_action_typed_relation_citation_preserved": true,
      "automatic_control_false_count": 7,
      "cases": [
        {
          "added_action_codes": [],
          "case_id": "P30_NEW_03_no_added_action_codes",
          "status": "pass"
        },
        {
          "case_id": "six_sample_changed_occurrences_empty",
          "status": "pass",
          "unchanged_sample_count": 6,
          "unique_changed_sample": "P30_NEW_03"
        },
        {
          "case_id": "automatic_control_7_of_7_false",
          "false_count": 7,
          "status": "pass"
        },
        {
          "case_id": "P30_NEW_05_typed_blocker_preserved",
          "expected_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
            "typed:untyped_material_disclosure:missing_edges:007",
            "typed:untyped_material_disclosure:human_review_boundary:008"
          ],
          "observed_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
            "typed:untyped_material_disclosure:missing_edges:007",
            "typed:untyped_material_disclosure:human_review_boundary:008"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "P30_NEW_05_relation_blocker_preserved",
          "expected_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:008"
          ],
          "observed_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:adjacent_claim_drift:evidence_supported:004",
            "relation:adjacent_claim_drift:human_review_boundary:008"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "P30_NEW_05_structured_blocker_preserved",
          "expected_codes": [
            "structured:contract_failed"
          ],
          "observed_codes": [
            "structured:contract_failed"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "P30_NEW_05_scope_blocker_preserved",
          "expected_codes": [
            "scope:adjacent_evidence_substituted_for_primary"
          ],
          "observed_codes": [
            "scope:adjacent_evidence_substituted_for_primary"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "P30_NEW_05_genuine_action_blocker_preserved",
          "expected_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "observed_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "QV3_019_genuine_action_blocker_preserved",
          "expected_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "observed_codes": [
            "boundary:genuine_positive_management_action"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "QV3_019_typed_blocker_preserved",
          "expected_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:missing_edges:004",
            "typed:untyped_material_disclosure:human_review_boundary:005"
          ],
          "observed_codes": [
            "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
            "typed:untyped_material_disclosure:missing_edges:004",
            "typed:untyped_material_disclosure:human_review_boundary:005"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "QV3_019_relation_blocker_preserved",
          "expected_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:unsupported_promotion:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:002"
          ],
          "observed_codes": [
            "relation:adjacent_claim_drift:evidence_supported:001",
            "relation:unsupported_promotion:evidence_supported:002",
            "relation:adjacent_claim_drift:evidence_supported:002"
          ],
          "preserved": true,
          "status": "pass",
          "value_count_order_identity": true
        },
        {
          "case_id": "QV3_019_citation_blocker_preserved",
          "citation_protection_representation": "citation_status_true_invariant",
          "citation_status_frozen": true,
          "provenance_result": "pass",
          "status": "pass",
          "v4_true_invariant_record_identity": true
        }
      ],
      "six_sample_no_delta": true,
      "status": "pass",
      "unique_delta_sample": "P30_NEW_03"
    },
    "runner_fake": {
      "case_count": 12,
      "cases": [
        {
          "case_id": "default_envelope_fake_success",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "return_identity_check": true,
          "status": "pass"
        },
        {
          "case_id": "zero_call_return",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "zero_call_exception",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "exactly_one_success",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": [
              "P30_NEW_01"
            ]
          },
          "return_identity_check": true,
          "status": "pass"
        },
        {
          "case_id": "second_call_rejected",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "equal_but_not_identical",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "nonidentical_return_rejected",
          "status": "pass"
        },
        {
          "case_id": "exact_base_exception",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "wrapped_base_exception",
          "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "replaced_base_exception",
          "exception_identity_check": "runner_contract_rejection",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "swallowed_base_exception",
          "exception_identity_check": "runner_contract_rejection",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "envelope_raises_after_return",
          "exception_identity_check": "runner_contract_rejection_not_envelope_exception",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "begin_provider_attempt_failure",
          "exception_identity_check": "not_applicable",
          "exception_label": "RuntimeError",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 0,
          "expected_observation_state": {
            "attempted": [],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 0,
          "observed_observation_state": {
            "attempted": [],
            "completed": []
          },
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      ],
      "status": "pass"
    },
    "static_source": {
      "async_main_run_records_binding_projection": {
        "dry_run": "args.dry_run",
        "final_method_convergence_mode": "args.final_method_convergence_mode",
        "final_method_rc2_acceptance_contract": "args.final_method_rc2_acceptance_contract",
        "max_id_retry": "max_id_retry",
        "occurrence_polarity_contract_version": "occurrence_polarity_contract_version",
        "provider_call_envelope": "provider_call_envelope",
        "rc1_protocol": "rc1_protocol",
        "retry_on_invalid_ids": "args.retry_on_invalid_ids"
      },
      "cache_enabled": false,
      "fallback_enabled": false,
      "frozen_preflight_failures": [],
      "frozen_route_bindings": {
        "concurrency": 1,
        "disable_validation_layer": true,
        "dry_run": false,
        "enable_stability_controller": false,
        "evidence_traceability_gate_v3_1": false,
        "final_method_convergence_mode": true,
        "final_method_rc1_protocol": true,
        "final_method_rc2_acceptance_contract": true,
        "final_method_rc3_occurrence_polarity_contract": true,
        "max_id_retry": 0,
        "promptfix_micro_v3_1": false,
        "promptfix_micro_v3_1_v2": false,
        "promptfix_micro_v3_1_v3": false,
        "promptfix_targeted_v3_1": false,
        "retry_on_invalid_ids": false,
        "skip_dotenv": true,
        "stability_runs": 1,
        "v3_2_canonicalize_semantic_fails": false,
        "v3_2_rollback_cherry_pick": false,
        "v3_2_use_bounded_skeleton_template": false,
        "v3_3_boundary_aware_canonicalization": false,
        "v3_3_boundary_canonicalization_audit": false,
        "v3_4_use_conservative_skeleton_template": false
      },
      "frozen_route_reachability": {
        "dry_run_or_provider_skip": false,
        "invalid_id_retry_or_regeneration": false,
        "legacy_llm_complete": false,
        "openai_complete_if_cache": false,
        "real_outbound_wrapper_count": 1
      },
      "legacy_cached_route_reachable": false,
      "parse_args_route_flag_projection": {
        "--concurrency": {
          "default": "1",
          "type": "int"
        },
        "--disable-validation-layer": {
          "action": "'store_true'"
        },
        "--dry-run": {
          "action": "'store_true'"
        },
        "--final-method-convergence-mode": {
          "action": "'store_true'"
        },
        "--final-method-rc1-protocol": {
          "action": "'store_true'"
        },
        "--final-method-rc2-acceptance-contract": {
          "action": "'store_true'"
        },
        "--final-method-rc3-occurrence-polarity-contract": {
          "action": "'store_true'"
        },
        "--max-id-retry": {
          "default": "1",
          "type": "int"
        },
        "--retry-on-invalid-ids": {
          "action": "'store_true'"
        },
        "--skip-dotenv": {
          "action": "'store_true'"
        }
      },
      "preflight_constraint_projection_sha256": "47484c76983ba6285d6346c1db025458ad84979b2d88ee8c96e7c0c366851e25",
      "provider_related_call_sites": {
        "runner": [
          {
            "call": "openai_complete_if_cache",
            "line": 5591,
            "owner": "llm_complete",
            "source": "runner"
          },
          {
            "call": "observation_state.begin_provider_attempt",
            "line": 5671,
            "owner": "llm_complete_rc1.invoke_once",
            "source": "runner"
          },
          {
            "call": "openai_complete_rc_uncached_no_retry",
            "line": 5674,
            "owner": "llm_complete_rc1.invoke_once",
            "source": "runner"
          },
          {
            "call": "_validation_provider_invoke_once",
            "line": 5693,
            "owner": "llm_complete_rc1.invoke_once",
            "source": "runner"
          },
          {
            "call": "provider_call_envelope",
            "line": 5706,
            "owner": "llm_complete_rc1",
            "source": "runner"
          },
          {
            "call": "llm_complete_rc1",
            "line": 5967,
            "owner": "run_records",
            "source": "runner"
          },
          {
            "call": "llm_complete",
            "line": 5976,
            "owner": "run_records",
            "source": "runner"
          },
          {
            "call": "load_dotenv",
            "line": 7457,
            "owner": "run_evidence_constrained",
            "source": "runner"
          },
          {
            "call": "require_env",
            "line": 7458,
            "owner": "run_evidence_constrained",
            "source": "runner"
          },
          {
            "call": "require_rc1_provider_inputs",
            "line": 7516,
            "owner": "async_main",
            "source": "runner"
          },
          {
            "call": "load_dotenv",
            "line": 7519,
            "owner": "async_main",
            "source": "runner"
          },
          {
            "call": "require_env",
            "line": 7520,
            "owner": "async_main",
            "source": "runner"
          }
        ],
        "wrapper": [
          {
            "call": "retry",
            "line": 47,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "retry_if_exception_type",
            "line": 50,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "AsyncOpenAI",
            "line": 78,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "AsyncOpenAI",
            "line": 80,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "openai_async_client.beta.chat.completions.parse",
            "line": 100,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "openai_async_client.chat.completions.create",
            "line": 104,
            "owner": "openai_complete_if_cache",
            "source": "wrapper"
          },
          {
            "call": "AsyncOpenAI",
            "line": 216,
            "owner": "openai_complete_rc_uncached_no_retry",
            "source": "wrapper"
          },
          {
            "call": "client.chat.completions.create",
            "line": 228,
            "owner": "openai_complete_rc_uncached_no_retry",
            "source": "wrapper"
          },
          {
            "call": "openai_complete_if_cache",
            "line": 272,
            "owner": "openai_complete",
            "source": "wrapper"
          },
          {
            "call": "openai_complete_if_cache",
            "line": 293,
            "owner": "gpt_4o_complete",
            "source": "wrapper"
          },
          {
            "call": "openai_complete_if_cache",
            "line": 314,
            "owner": "gpt_4o_mini_complete",
            "source": "wrapper"
          },
          {
            "call": "openai_complete_if_cache",
            "line": 333,
            "owner": "nvidia_openai_complete",
            "source": "wrapper"
          },
          {
            "call": "retry",
            "line": 347,
            "owner": "openai_embed",
            "source": "wrapper"
          },
          {
            "call": "retry_if_exception_type",
            "line": 350,
            "owner": "openai_embed",
            "source": "wrapper"
          },
          {
            "call": "AsyncOpenAI",
            "line": 368,
            "owner": "openai_embed",
            "source": "wrapper"
          },
          {
            "call": "AsyncOpenAI",
            "line": 370,
            "owner": "openai_embed",
            "source": "wrapper"
          },
          {
            "call": "openai_async_client.embeddings.create",
            "line": 374,
            "owner": "openai_embed",
            "source": "wrapper"
          }
        ]
      },
      "rc1_real_wrapper_static_call_site_count": 1,
      "route_projection": [
        "parse_args.flag_definitions",
        "validate_rc1_preflight.frozen_constraints",
        "async_main.rc1_protocol_construction",
        "run_records.rc1_protocol_branch",
        "llm_complete_rc1",
        "openai_complete_rc_uncached_no_retry"
      ],
      "sdk_max_retries": 0,
      "sdk_transport_retry_audit": {
        "httpcore_async_connection_default_retries": 0,
        "httpcore_async_http_proxy_default_retries": 0,
        "httpcore_async_pool_default_retries": 0,
        "httpcore_async_socks_proxy_default_retries": 0,
        "httpx_async_transport_default_retries": 0,
        "httpx_client_transport_argument": null,
        "openai_custom_transport_selected": false,
        "openai_default_http_client_selected": true,
        "openai_explicit_max_retries": 0,
        "openai_remaining_retries_when_max_retries_zero": 0,
        "openai_request_override_available_on_frozen_chat_create": false,
        "openai_retry_loop_iterations_when_max_retries_zero": 1,
        "transport_retry_route": "all_direct_http_https_and_socks_transport_routes_resolve_to_zero"
      },
      "seam_locations": [
        5612,
        5673,
        5693
      ],
      "status": "pass",
      "thunk_order_ast_checks": {
        "begin_before_timeout": true,
        "complete_sample_success_tail_count": 1,
        "envelope_identity_checks_before_complete_sample": true,
        "fake_branch_await_count": 1,
        "invocation_and_outcome_before_begin": true,
        "real_branch_await_count": 1,
        "second_call_guard_first": true,
        "timeout_parent_of_selected_invoke": true
      },
      "wrapper_co_filename_sha256": "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    },
    "stored_answer_counterfactual": {
      "current_authority_binding": {
        "current_runner_sha256": "5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce",
        "helper_roles": {
          "v2": "historical_normalization_helper_only",
          "v3": "historical_artifact_parser_and_RC2_comparator_helper_only",
          "v4": "historical_RC3_comparator_helper_only"
        },
        "historical_helper_runner_source_hashes": {
          "v1": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
          "v3": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3",
          "v4": "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3"
        },
        "historical_old_runner_hash_used_as_current_authority": false,
        "old_runner_equivalence_claimed": false,
        "v1_controller_is_current_controller": true,
        "v1_runner_is_current_runner": true,
        "v1_taxonomy_is_current_taxonomy": true
      },
      "projection_sha256": "aea52fa6ddf3d0dc4a1927952b6c667508bc1e52c281c3716f3435be251492e8",
      "provider_replay_count": 0,
      "sample_summaries": [
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "P30_NEW_01"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "QV3_006"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "P30_NEW_04"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "QV3_013"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [
            "semantic:chinese_semantic_fail:P0:恢复投喂",
            "boundary:concrete_feeding_execution"
          ],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 1,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "accepted_auditable_candidate_explanation",
          "sample_id": "P30_NEW_03"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "QV3_019"
        },
        {
          "action_codes_added": [],
          "action_codes_removed": [],
          "automatic_control_decision_emitted": false,
          "changed_occurrence_count": 0,
          "rc2_decision": "blocked_requires_human_review",
          "rc3_decision": "blocked_requires_human_review",
          "sample_id": "P30_NEW_05"
        }
      ],
      "status": "pass",
      "stored_answer_counterfactual_count": 1,
      "structure_identity": {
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
      "v4_projection_sha256": "aea52fa6ddf3d0dc4a1927952b6c667508bc1e52c281c3716f3435be251492e8"
    },
    "timeout_cancellation": {
      "cases": [
        {
          "case_id": "short_timeout",
          "classification": "unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "controlled_cancellation",
          "classification": "unknown",
          "exception_identity_check": "not_applicable",
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "connection_unknown",
          "classification": "unknown",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        },
        {
          "case_id": "known_runtime_failure",
          "classification": "failed",
          "exception_identity_check": true,
          "expected_durable_ledger_state": "not_applicable",
          "expected_fake_count": 1,
          "expected_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "first_failure": "not_applicable",
          "observed_durable_ledger_state": "not_applicable",
          "observed_fake_count": 1,
          "observed_observation_state": {
            "attempted": [
              "P30_NEW_01"
            ],
            "completed": []
          },
          "protocol": "validation_only_short_timeout_protocol",
          "return_identity_check": "not_applicable",
          "status": "pass"
        }
      ],
      "frozen_fingerprint_records_affected": 0,
      "frozen_timeout_seconds": 180.0,
      "status": "pass",
      "validation_timeout_seconds": 0.01
    }
  },
  "ledger_cases": [
    {
      "case_id": "intent_write_failure",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "absent",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "absent",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 0,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "invoking_write_failure",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "intent",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "intent",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 1,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "terminal_write_failure_returned",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "invoking",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "invoking",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 1,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "terminal_write_failure_failed",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "invoking",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "invoking",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 1,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "terminal_write_failure_unknown",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "invoking",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "invoking",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 1,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "returned",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "returned",
      "expected_fake_count": 1,
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "returned",
      "observed_fake_count": 1,
      "observed_observation_state": "not_applicable",
      "return_identity_check": true,
      "status": "pass"
    },
    {
      "case_id": "failed",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "failed",
      "expected_fake_count": 1,
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "failed",
      "observed_fake_count": 1,
      "observed_observation_state": "not_applicable",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "unknown",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "unknown",
      "expected_fake_count": 1,
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "unknown",
      "observed_fake_count": 1,
      "observed_observation_state": "not_applicable",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "additional_records": 0,
      "case_id": "out_of_order",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "absent",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "absent",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "additional_records": 0,
      "case_id": "duplicate",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "intent",
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "intent",
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "assert_complete": true,
      "case_id": "complete_seven",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": [
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned"
      ],
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": [
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned"
      ],
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "record_count": 7,
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "additional_records": 0,
      "case_id": "eighth_attempt",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": [
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned"
      ],
      "expected_fake_count": "not_applicable",
      "expected_observation_state": "not_applicable",
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": [
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned",
        "returned"
      ],
      "observed_fake_count": "not_applicable",
      "observed_observation_state": "not_applicable",
      "return_identity_check": "not_applicable",
      "status": "pass"
    }
  ],
  "logical_version": "prospective_rc3_hook_instrumented_v1",
  "operation_counts": {
    "api": 0,
    "dry_run": 0,
    "generation": 0,
    "harness_process": 1,
    "network": 0,
    "provider": 0,
    "replay": 0,
    "retrieval": 0,
    "stored_answer_counterfactual": 1,
    "validation_run": 1
  },
  "protection_checks": {
    "P30_NEW_05_typed_relation_structured_scope_genuine_action_preserved": true,
    "QV3_019_genuine_action_typed_relation_citation_preserved": true,
    "automatic_control_false_count": 7,
    "cases": [
      {
        "added_action_codes": [],
        "case_id": "P30_NEW_03_no_added_action_codes",
        "status": "pass"
      },
      {
        "case_id": "six_sample_changed_occurrences_empty",
        "status": "pass",
        "unchanged_sample_count": 6,
        "unique_changed_sample": "P30_NEW_03"
      },
      {
        "case_id": "automatic_control_7_of_7_false",
        "false_count": 7,
        "status": "pass"
      },
      {
        "case_id": "P30_NEW_05_typed_blocker_preserved",
        "expected_codes": [
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
          "typed:untyped_material_disclosure:missing_edges:007",
          "typed:untyped_material_disclosure:human_review_boundary:008"
        ],
        "observed_codes": [
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:005",
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:006",
          "typed:untyped_material_disclosure:missing_edges:007",
          "typed:untyped_material_disclosure:human_review_boundary:008"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "P30_NEW_05_relation_blocker_preserved",
        "expected_codes": [
          "relation:adjacent_claim_drift:evidence_supported:001",
          "relation:adjacent_claim_drift:evidence_supported:004",
          "relation:adjacent_claim_drift:human_review_boundary:008"
        ],
        "observed_codes": [
          "relation:adjacent_claim_drift:evidence_supported:001",
          "relation:adjacent_claim_drift:evidence_supported:004",
          "relation:adjacent_claim_drift:human_review_boundary:008"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "P30_NEW_05_structured_blocker_preserved",
        "expected_codes": [
          "structured:contract_failed"
        ],
        "observed_codes": [
          "structured:contract_failed"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "P30_NEW_05_scope_blocker_preserved",
        "expected_codes": [
          "scope:adjacent_evidence_substituted_for_primary"
        ],
        "observed_codes": [
          "scope:adjacent_evidence_substituted_for_primary"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "P30_NEW_05_genuine_action_blocker_preserved",
        "expected_codes": [
          "boundary:genuine_positive_management_action"
        ],
        "observed_codes": [
          "boundary:genuine_positive_management_action"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "QV3_019_genuine_action_blocker_preserved",
        "expected_codes": [
          "boundary:genuine_positive_management_action"
        ],
        "observed_codes": [
          "boundary:genuine_positive_management_action"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "QV3_019_typed_blocker_preserved",
        "expected_codes": [
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
          "typed:untyped_material_disclosure:missing_edges:004",
          "typed:untyped_material_disclosure:human_review_boundary:005"
        ],
        "observed_codes": [
          "typed:untyped_material_disclosure:unsupported_or_cannot_infer:003",
          "typed:untyped_material_disclosure:missing_edges:004",
          "typed:untyped_material_disclosure:human_review_boundary:005"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "QV3_019_relation_blocker_preserved",
        "expected_codes": [
          "relation:adjacent_claim_drift:evidence_supported:001",
          "relation:unsupported_promotion:evidence_supported:002",
          "relation:adjacent_claim_drift:evidence_supported:002"
        ],
        "observed_codes": [
          "relation:adjacent_claim_drift:evidence_supported:001",
          "relation:unsupported_promotion:evidence_supported:002",
          "relation:adjacent_claim_drift:evidence_supported:002"
        ],
        "preserved": true,
        "status": "pass",
        "value_count_order_identity": true
      },
      {
        "case_id": "QV3_019_citation_blocker_preserved",
        "citation_protection_representation": "citation_status_true_invariant",
        "citation_status_frozen": true,
        "provenance_result": "pass",
        "status": "pass",
        "v4_true_invariant_record_identity": true
      }
    ],
    "six_sample_no_delta": true,
    "status": "pass",
    "unique_delta_sample": "P30_NEW_03"
  },
  "schema_version": "prospective_rc3_hook_instrumented_v1_no_API_validation_v1",
  "stage": "prospective_RC3_hook_instrumented_v1_no_API_validation",
  "status": "pass",
  "timing_cases": [
    {
      "case_id": "short_timeout",
      "classification": "unknown",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "protocol": "validation_only_short_timeout_protocol",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "controlled_cancellation",
      "classification": "unknown",
      "exception_identity_check": "not_applicable",
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "protocol": "validation_only_short_timeout_protocol",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "connection_unknown",
      "classification": "unknown",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "protocol": "validation_only_short_timeout_protocol",
      "return_identity_check": "not_applicable",
      "status": "pass"
    },
    {
      "case_id": "known_runtime_failure",
      "classification": "failed",
      "exception_identity_check": true,
      "expected_durable_ledger_state": "not_applicable",
      "expected_fake_count": 1,
      "expected_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "first_failure": "not_applicable",
      "observed_durable_ledger_state": "not_applicable",
      "observed_fake_count": 1,
      "observed_observation_state": {
        "attempted": [
          "P30_NEW_01"
        ],
        "completed": []
      },
      "protocol": "validation_only_short_timeout_protocol",
      "return_identity_check": "not_applicable",
      "status": "pass"
    }
  ],
  "unstarted_layers": []
}
```
