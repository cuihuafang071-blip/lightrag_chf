# C1A_CAND_0006 Blind Machine Environment Pre-Start Attestation v1

## 1. Attestation identity and time

```text
environment_attestation_id=DMSV_ENV_PRESTART_C1A_CAND_0006@v1
workspace_id=DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_path=/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_realpath=/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1
start_datetime=2026-07-23T20:42:15+08:00
start_timezone=Asia/Shanghai
unsupported_time=UNKNOWN_NOT_RECORDED
```

This is a pre-start attestation only. It does not attest a review end, artifact freeze, reviewer output, admission, seal, qualification, snapshot, or crossfeed conclusion.

## 2. Creation and package binding

```text
workspace_creation_method=host_mkdir_mode_0700_then_five_cp_p_copies_then_payload_chmod_0444
workspace_outside_main_project=true
workspace_inventory_id=DMSV_WS_INV_C1A_CAND_0006_PRESTART@v1
workspace_inventory_sha256=c9b2a445d339ad672e498861fbf6bd46b85fb811ff7451bdbf3f58583cf371fd
reviewer_payload_file_count=5
permit_projection_id=DMSV_PROJ_PRE_REVIEW_PERMIT_C1A_CAND_0006@v1
permit_projection_raw_sha256=0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6
```

Control-plane-only binding; neither the manifest nor the excluded set is present in the reviewer workspace:

```text
control_manifest_id=DMSV_PRIM_C1A_CAND_0006@v2
control_manifest_raw_sha256=46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057
allowed_input_set_sha256=38b40e372926b8bcaf42a0f6787f560092392bfc6c3f49cdbe233553869fae2a
excluded_input_set_sha256=7c9d3913d1200d72d3d5889dfd1cb00821fb7d22dac1d015c235db68428f5d5f
control_manifest_present_in_workspace=false
excluded_artifact_present_count=0
```

## 3. Input gate verification

```text
control_manifest_v2_raw=46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057
permit_projection_v1_raw=0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6
neutral_template_v2_raw=6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901
identity_projection_raw=afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e
C0_projection_raw=fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50
amendment_projection_raw=ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8
input_gate_status=PASS
```

## 4. Filesystem and mount controls

```text
host_os=macOS_15.6.1_build_24G90_arm64
workspace_policy_id=DMSV_ISOLATED_WORKSPACE_POLICY@v1
filesystem_policy_id=DMSV_NO_MAIN_PROJECT_FILESYSTEM_POLICY@v1
workspace_directory_mode=0700
payload_file_mode=0444
workspace_symlink_count=0
mount_entries_at_or_under_workspace=0
main_project_mounted_in_reviewer_workspace=false
main_project_filesystem_access=false
```

The `main_project_filesystem_access=false` value is supported by an OS-enforced `sandbox-exec` probe, not by a prose-only assertion. The operational profile, hashed without a trailing newline, is:

```scheme
(version 1)
(allow default)
(deny network*)
(deny file-read* (subpath "/Users/cuihuafang"))
(deny file-write* (subpath "/Users/cuihuafang"))
(allow file-read* (subpath "/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1"))
```

```text
sandbox_profile_raw_sha256=d43273fef6a2060bc401ebd93e9e3c66f7d04caad36f9484e4c42ca69709b57d
filesystem_probe_time=2026-07-23T20:43:28+08:00
filesystem_probe_environment=env_i_with_only_PATH_HOME_TMPDIR
workspace_payload_read_probe=PASS
main_project_named_control_file_read_probe=DENIED
filesystem_probe_exit_code=0
```

The exact sandbox profile is a mandatory precondition for any later independent reviewer process. An unsandboxed process is not authorized by this attestation.

## 5. Network and tool controls

```text
network_policy_id=DMSV_EXACT_OFFICIAL_URL_NETWORK_POLICY@v1
network_access_enabled=false
general_web_search_enabled=false
source_access_attempt_count=0
DOI_URL_open_count=0
PLOS_URL_open_count=0
network_denial_probe_time=2026-07-23T20:43:41+08:00
network_denial_probe_type=AF_INET_loopback_bind_only_no_connect_no_URL
network_denial_probe_result=DENIED_EPERM
network_denial_probe_exit_code=0
tool_policy=PRESTART_LOCAL_CONTROL_ONLY_NO_MODEL_API_RETRIEVAL_RUNNER_VALIDATOR_BROWSER_OR_WEB
future_exact_URL_network_policy_enabled=false
future_exact_URL_network_policy_requires_separate_blind_execution_authorization=true
```

The network probe created a local socket and attempted only a loopback bind to an ephemeral port. The OS denied the bind with `Operation not permitted`; no connection and no source request occurred.

## 6. History, browser, cache, cookie, and credential state

```text
current_Codex_task_used_as_blind_reviewer=false
reviewer_process_started=false
inherited_task_or_conversation_history_in_workspace=false
inherited_process_environment=NONE_ENV_I_EXCEPT_PATH_HOME_TMPDIR
browser_state_in_workspace=ABSENT
cache_state_in_workspace=ABSENT
cookie_state_in_workspace=ABSENT
credential_material_in_workspace=ABSENT
user_home_browser_cache_cookie_credential_file_access=DENIED_BY_SANDBOX
secret_file_inspection_performed=false
```

No `.env`, key, token, cookie, `base_url`, credential file, source cache, or browser profile was read or copied. The future reviewer must be created as an independent task and launched under the recorded filesystem/network control; this attestation does not claim that such a reviewer process already exists.

## 7. Required pre-start state

```text
review_input_crossfeed=UNKNOWN
reviewer_process_independence=NOT_CONFIRMED
control_review_status=PENDING
pre_start_control_status=PASS
workspace_preflight_status=PASS
readiness=ready_for_independent_LightRAG_stage_C1_C_CAND_0006_blind_machine_isolated_workspace_preflight_package_v1_review_only
```
