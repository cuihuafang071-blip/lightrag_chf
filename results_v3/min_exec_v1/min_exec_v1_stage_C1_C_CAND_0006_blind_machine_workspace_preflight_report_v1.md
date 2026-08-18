# C1A_CAND_0006 Blind Machine Workspace Preflight Report v1

## 1. Scope and disposition

```text
preflight_report_id=DMSV_WS_PREFLIGHT_C1A_CAND_0006@v1
stage=LightRAG_stage_C1_C_CAND_0006_blind_machine_isolated_workspace_preflight_package_v1_only
candidate_id=C1A_CAND_0006
workspace_id=DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_path=/Users/cuihuafang/projects/LightRAG_blind_workspaces/DMSV_WS_C1A_CAND_0006_PRESTART_v1
workspace_preflight_status=PASS
review_started=false
reviewer_artifact_created=false
source_access_attempt_count=0
```

This PASS applies only to the isolated workspace preflight package. It does not authorize blind review, source access, network enablement, reviewer-artifact creation, qualification, admission, sealing, snapshotting, or any lifecycle transition.

## 2. Gate results

| gate | expected raw SHA-256 | observed raw SHA-256 | result |
|---|---|---|---|
| control manifest v2 | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | `46c90cb966504a7af56c88f00da3cb8c2641a82836ca6ddf498a77a7969a5057` | PASS |
| permit projection v1 | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | `0f6a888a7f100c8277eb03f8aefff4845f62a73ec47cc76750c93610042208d6` | PASS |
| neutral template v2 | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | `6f4886d2ef9184181f9885a2a4eec490db57b2783c5bad7cf822b02bea85a901` | PASS |
| identity projection v1 | `afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e` | `afe279d27d2f4064ad05ce92dbbabee2bfa1b6269638fa6aac3bd16c11353c8e` | PASS |
| C0 normative projection v1 | `fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50` | `fe51d5e9e3df609cdeeefbd3b83966ab453a4b116fabd6a846948437e5d85d50` | PASS |
| amendment normative projection v1 | `ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8` | `ca1775bf97b910d9857e179174b32c6c172845d9356a3de660d4d23002ebf5f8` | PASS |

## 3. Workspace and boundary results

```text
reviewer_payload_file_count=5
workspace_entry_count=5
payload_byte_identity_status=PASS
payload_permission_status=PASS_0444
workspace_inventory_sha256=c9b2a445d339ad672e498861fbf6bd46b85fb811ff7451bdbf3f58583cf371fd
control_manifest_present_in_workspace=false
excluded_artifact_present_count=0
workspace_outside_main_project=true
main_project_mounted_in_reviewer_workspace=false
main_project_filesystem_access=false
network_access_enabled=false
general_web_search_enabled=false
```

`main_project_filesystem_access=false` is backed by the recorded macOS sandbox profile and a successful read-denial probe against a named main-project control file while a workspace payload remained readable. `network_access_enabled=false` is backed by the same profile and an `EPERM` denial of a loopback bind with no connect and no URL access.

## 4. Pre-start state and mandatory future condition

```text
review_input_crossfeed=UNKNOWN
reviewer_process_independence=NOT_CONFIRMED
control_review_status=PENDING
future_exact_URL_network_policy_enabled=false
separate_blind_execution_authorization_required=true
exact_sandbox_profile_required_for_any_future_reviewer_process=true
current_Codex_task_must_not_be_used_as_future_blind_reviewer=true
```

Any later execution that does not start a fresh independent reviewer under the attested filesystem/network controls is outside this PASS and must fail closed.

## 5. Readiness

```text
readiness=ready_for_independent_LightRAG_stage_C1_C_CAND_0006_blind_machine_isolated_workspace_preflight_package_v1_review_only
```

Stop condition reached. No review, source access, reviewer artifact, runner, validator, retrieval, model/API call, qualification, admission, seal, snapshot, registry change, KB change, question change, triple change, path change, code change, or data change was performed.
