# C1A_CAND_0006 Blind Machine Isolated Workspace Preflight Package v1 Timezone and Access-Log Root-Binding Correction

## 1. Overlay identity and scope

```text
correction_id=DMSV_WS_PREFLIGHT_C1A_CAND_0006_TIMEZONE_ACCESS_LOG_ROOT_BINDING_CORRECTION@v1
correction_scope=TIMEZONE_AND_ACCESS_LOG_ROOT_BINDING_ONLY
base_workspace_id=DMSV_WS_C1A_CAND_0006_PRESTART_v1
base_preflight_report_id=DMSV_WS_PREFLIGHT_C1A_CAND_0006@v1
overlay_mutates_base_artifacts=false
blind_review_executed=false
```

This correction is a control-plane closure overlay. It does not modify the workspace, inventory, environment attestation, access-log seed, or preflight report. It performs no review, source access, network access, reviewer execution, reviewer-artifact creation, qualification, admission, seal, or snapshot.

## 2. Read-only input gate

| artifact | expected raw SHA-256 | observed raw SHA-256 | result |
|---|---|---|---|
| workspace preflight report v1 | `f454a5fa0a54d5d99be19011127902f490b040bdfb7d0d8eb942f71d41515b30` | `f454a5fa0a54d5d99be19011127902f490b040bdfb7d0d8eb942f71d41515b30` | PASS |
| access-log seed v1 | `b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3` | `b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3` | PASS |
| environment pre-start attestation v1 | `2219ffb391977092f6b8ec011baf7df41fca4adc84eed8282c3d649608fe1c97` | `2219ffb391977092f6b8ec011baf7df41fca4adc84eed8282c3d649608fe1c97` | PASS |
| workspace inventory v1 | `57673bab5ddee070008e03713721457d81c24d9c2827d38908e130d292be48c3` | `57673bab5ddee070008e03713721457d81c24d9c2827d38908e130d292be48c3` | PASS |

```text
workspace_inventory_sha256=c9b2a445d339ad672e498861fbf6bd46b85fb811ff7451bdbf3f58583cf371fd
access_log_chain_head_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
access_log_event_count=8
next_event_id=0009
input_gate_status=PASS
```

## 3. Effective IANA timezone correction

```text
original_attestation_timezone=Asia/Shanghai
original_inventory_timezone=Asia/Shanghai
effective_preflight_timezone=Asia/Singapore
effective_access_log_event_timezone=Asia/Singapore
```

The original Events 0001–0008 timestamp strings, dates, second-level values, and `+0800` offsets remain unchanged. This overlay supplies only their effective IANA timezone interpretation. It does not derive or assert any additional UTC instant.

## 4. Access-log event-chain recalculation

The chain was recomputed read-only using the seed's declared rule:

```text
SHA256_UTF8(prev_event_sha256_LF_canonical_event_record_LF)
```

| event | recalculated event SHA-256 | result |
|---|---|---|
| 0001 | `402cc148e7ba03e042d6a71d16d9543b943452f70de4762ee35ce28679bfeff6` | PASS |
| 0002 | `467829a02953c5f4a24090ca6b07ca75452fb950c35798aa49235e9c555373e0` | PASS |
| 0003 | `9d20dc9bb77ef0a552a4701257749f90508815a6b2ef56b4c10965634366585f` | PASS |
| 0004 | `e188133024cd88db046171ed27daf1d05c6394567f3b5a8a82220e4c8926b075` | PASS |
| 0005 | `0ac85667d606bd18453d56993536e33a77b3360a2e8cf9b760069046ca757053` | PASS |
| 0006 | `41517f4766f7566335f899eb0492346c07f9cab77efaaada107d0c558b689b2c` | PASS |
| 0007 | `f98390084951a715e33befeb384e751bdec2ba7031e113824677d0bd85164779` | PASS |
| 0008 | `c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f` | PASS |

```text
access_log_chain=PASS
access_log_chain_head_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
```

## 5. Access-log file root binding

The following values were obtained from the actual file with read-only OS path and metadata commands:

```text
access_log_id=DMSV_ACCESS_LOG_C1A_CAND_0006_PRESTART@v1
access_log_path=results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_access_log_seed_v1.md
access_log_absolute_path=/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_access_log_seed_v1.md
access_log_realpath=/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/min_exec_v1_stage_C1_C_CAND_0006_blind_machine_access_log_seed_v1.md
access_log_raw_sha256=b1d17ddd2a94b3914756e1eb8d602946bf9fa696a71b95eef19ae0bb78d78ac3
access_log_chain_head_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
access_log_inode=40431027
access_log_mode=0644
access_log_owner_name=cuihuafang
access_log_group_name=staff
access_log_uid=501
access_log_gid=20
access_log_nlink=1
access_log_size_bytes=3989
access_log_file_flags=uappnd
access_log_append_only_flag=uappnd
access_log_append_only_control=PASS
access_log_root_binding=PASS
```

No file flag or other metadata was set, cleared, or modified during this correction stage.

## 6. Effective control status

```text
workspace_payload_control=PASS
sandbox_filesystem_control=PASS
sandbox_network_prestart_control=PASS
access_log_chain=PASS
access_log_root_binding=PASS
workspace_preflight_effective_status=PASS
review_input_crossfeed=UNKNOWN
reviewer_process_independence=NOT_CONFIRMED
control_review_status=PENDING
blind_review_executed=false
```

The payload and sandbox statuses remain bound to the raw-hash-gated base preflight package. This overlay adds no execution authorization.

## 7. Readiness

```text
readiness=ready_for_independent_LightRAG_stage_C1_C_CAND_0006_blind_machine_isolated_workspace_preflight_package_v1_timezone_and_access_log_root_binding_correction_review_only
```

Stop condition reached.
