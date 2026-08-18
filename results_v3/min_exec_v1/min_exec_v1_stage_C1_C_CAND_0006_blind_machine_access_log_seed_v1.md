# C1A_CAND_0006 Blind Machine Access-Log Seed v1

## 1. Seed identity

```text
access_log_id=DMSV_ACCESS_LOG_C1A_CAND_0006_PRESTART@v1
workspace_id=DMSV_WS_C1A_CAND_0006_PRESTART_v1
log_semantics=APPEND_ONLY_HASH_CHAIN
chain_hash_rule=SHA256_UTF8(prev_event_sha256_LF_canonical_event_record_LF)
genesis_prev_event_sha256=0000000000000000000000000000000000000000000000000000000000000000
source_access_attempt_count=0
reviewer_process_started=false
```

## 2. Seeded event chain

### Event 0001

```text
event_id=0001|timestamp=2026-07-23T20:42:15+0800|action=WORKSPACE_CREATION|result=PASS|detail=workspace_created_outside_main_project|source_access_attempt_count=0
prev_event_sha256=0000000000000000000000000000000000000000000000000000000000000000
event_sha256=402cc148e7ba03e042d6a71d16d9543b943452f70de4762ee35ce28679bfeff6
```

### Event 0002

```text
event_id=0002|timestamp=2026-07-23T20:42:15+0800|action=FIVE_FILE_MATERIALIZATION|result=PASS|detail=five_payload_copies_created|source_access_attempt_count=0
prev_event_sha256=402cc148e7ba03e042d6a71d16d9543b943452f70de4762ee35ce28679bfeff6
event_sha256=467829a02953c5f4a24090ca6b07ca75452fb950c35798aa49235e9c555373e0
```

### Event 0003

```text
event_id=0003|timestamp=2026-07-23T20:42:15+0800|action=PERMISSION_LOCK|result=PASS|detail=all_payload_modes_0444|source_access_attempt_count=0
prev_event_sha256=467829a02953c5f4a24090ca6b07ca75452fb950c35798aa49235e9c555373e0
event_sha256=9d20dc9bb77ef0a552a4701257749f90508815a6b2ef56b4c10965634366585f
```

### Event 0004

```text
event_id=0004|timestamp=2026-07-23T20:43:28+0800|action=PROJECT_FILESYSTEM_DENIAL_CHECK|result=PASS|detail=workspace_payload_readable_and_main_project_control_file_denied_under_sandbox|source_access_attempt_count=0
prev_event_sha256=9d20dc9bb77ef0a552a4701257749f90508815a6b2ef56b4c10965634366585f
event_sha256=e188133024cd88db046171ed27daf1d05c6394567f3b5a8a82220e4c8926b075
```

### Event 0005

```text
event_id=0005|timestamp=2026-07-23T20:43:41+0800|action=NETWORK_DISABLED_CHECK|result=PASS|detail=loopback_bind_denied_EPERM_under_sandbox_no_URL_opened|source_access_attempt_count=0
prev_event_sha256=e188133024cd88db046171ed27daf1d05c6394567f3b5a8a82220e4c8926b075
event_sha256=0ac85667d606bd18453d56993536e33a77b3360a2e8cf9b760069046ca757053
```

### Event 0006

```text
event_id=0006|timestamp=2026-07-23T20:45:02+0800|action=HASH_AND_BYTE_IDENTITY_VERIFICATION|result=PASS|detail=five_raw_hashes_match_and_cmp_passed_inventory_c9b2a445d339ad672e498861fbf6bd46b85fb811ff7451bdbf3f58583cf371fd|source_access_attempt_count=0
prev_event_sha256=0ac85667d606bd18453d56993536e33a77b3360a2e8cf9b760069046ca757053
event_sha256=41517f4766f7566335f899eb0492346c07f9cab77efaaada107d0c558b689b2c
```

### Event 0007

```text
event_id=0007|timestamp=2026-07-23T20:45:39+0800|action=EXCLUDED_FILE_SCAN|result=PASS|detail=exact_allowlist_only_excluded_count_0_control_manifest_absent|source_access_attempt_count=0
prev_event_sha256=41517f4766f7566335f899eb0492346c07f9cab77efaaada107d0c558b689b2c
event_sha256=f98390084951a715e33befeb384e751bdec2ba7031e113824677d0bd85164779
```

### Event 0008

```text
event_id=0008|timestamp=2026-07-23T20:46:07+0800|action=PREFLIGHT_CLOSURE|result=PASS|detail=workspace_preflight_status_PASS_review_not_started|source_access_attempt_count=0
prev_event_sha256=f98390084951a715e33befeb384e751bdec2ba7031e113824677d0bd85164779
event_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
```

## 3. Append-only continuation point

```text
chain_head_sha256=c579397a3efc4ab16c327a1518363f218dcd94c4cc54e711224e101e15c4bf5f
next_event_id=0009
chain_state=OPEN_APPEND_ONLY_SEED
review_source_access_event_count=0
```

Any authorized continuation must append new events after Event 0008, use the current chain head as `prev_event_sha256`, preserve every existing byte, and recompute the chain by the stated rule. This seed contains no source-access event because source access was prohibited and did not occur.
