# C2-B P0 Synthetic Test Artifact Freeze Manifest v1

## Identity and scope

```text
manifest_id=DMSV_C2B_P0_SYNTHETIC_TEST_ARTIFACT_FREEZE@v1
created_time=2026-07-24T15:41:20+0800
effective_timezone=Asia/Singapore
artifact_root=results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_frozen_artifacts
artifact_origin=ARTIFICIAL_SYNTHETIC_ONLY
real_candidate_content_present=false
network_or_candidate_access_performed=false
```

## Frozen parent gate

```text
preflight_plan_raw=01ca006235732c008b5e8a5d7e8bed36551969d8268070c0705a2e0bb1154d0b
gate_readiness_correction_raw=fa9a914e7c9914e9bed0018583cdb96e6d8f3c82fd4240efb6ca076a15fe81fb
C2_B_plan_raw=0ae74cabd0e188b7cb434739da0cf5d85cf9296ade884fb9fdc55161832d9e24
representation_correction_raw=46c434ebee86d7615d520d021fd7a5cbd9ac7770f07071320d1db7e4492ec2c4
```

```text
frozen_parent_gate=PASS
parent_count=4
```

## Exact case cardinality

```text
HTTP_case_count=14
TRANSIENT_case_count=6
ATOMIC_case_count=10
HTML_case_count=10
PDF_case_count=7
LINEAGE_case_count=3
COVERAGE_case_count=3
MUTATION_case_count=2
REPEAT_case_count=2
total_case_count=57
case_addition_deletion_merge_allowed=false
```

## Frozen aggregate identities

```text
expected_matrix_raw_sha256=193855ba8f42a6720d22572fa545152a48fa2c6474a7c66a3a074e40033cf5e9
fixture_inventory_raw_sha256=ca8460078eedc0034e3d937a81802115a9fb2ece88df244ed67797ffdd826243
fixture_catalog_raw_sha256=bcebe7eaf811e2b016ec089ec9b897fe29cddd09567c9a840534a397c8140d73
code_tool_inventory_raw_sha256=a254b21a4e327320ec3d4da832bf9317fa0f62428c128d2a3bf4c23323814624
file_inventory_raw_sha256=c4df05f5e3f9e4df9602ff17d9fcff299712f962c4abd12f47db8c4ac3e95767
tool_lock_raw_sha256=3b65d07fb90d376c98645649947933fe4f2113c5f070acc7f1c1ee0075ee0a42
canonical_P0_payload_sha256=c6549873afd499a9759790b7ffa4f4fc38287e34c921126f1c3d93c150156280
```

The canonical P0 payload is UTF-8 canonical JSON with sorted keys, no insignificant whitespace, and one terminal LF. It binds the four parent hashes, all six aggregate identities above except itself, case/module counts, P1–P4 states, eight-candidate readiness, and `effective_T07_coverage`.

## Inventory boundary

`file_inventory.tsv` contains the raw SHA-256 and size of every executable, fixture, expected-result, tool-lock, and supporting payload file that existed before this manifest. It contains 18 payload rows. The inventory file and this manifest are metadata envelopes; their identities are bound by `file_inventory_raw_sha256` and the normalized-self identity below.

```text
payload_inventory_row_count=18
python_code_module_count=11
fixture_case_row_count=57
expected_result_row_count=57
```

## Local tool availability

```text
python_status=AVAILABLE_INVENTORIED_NOT_USED_TO_IMPORT_CREATED_MODULES
python_version=3.13.7
html5lib_status=UNAVAILABLE_NOT_INSTALLED
pdftotext_status=UNAVAILABLE_NOT_INSTALLED
renameatx_np_symbol_inventory_status=PRESENT_NOT_TESTED
RENAME_EXCL_value=0x00000004
HTTP_capability=NOT_RUN_NOT_PROVEN
transient_capability=NOT_RUN_NOT_PROVEN
atomic_no_replace_capability=NOT_RUN_NOT_PROVEN
HTML_extractor_capability=NOT_RUN_NOT_PROVEN
PDF_extractor_capability=NOT_RUN_NOT_PROVEN
```

Missing tools were not installed, upgraded, or replaced. Their absence prevents any future extractor PASS unless a separately authorized, frozen capability-resolution stage occurs.

## Static-only checks

```text
created_module_AST_parse_count=11
created_module_AST_parse_status=PASS
created_module_import_count=0
created_module_execution_count=0
pycache_created=false
pyc_created=false
fixture_catalog_JSON_parse_status=PASS
tool_lock_JSON_parse_status=PASS
expected_matrix_unique_case_count=57
expected_matrix_duplicate_case_count=0
forbidden_fallback_text_scan_status=PASS
```

AST and format parsing are static checks only and are not capability tests.

## Gate and candidate state

```text
P0_TEST_ARTIFACT_FREEZE=FROZEN_FOR_INDEPENDENT_REVIEW
P1_HTTP_AND_TRANSIENT=NOT_RUN
P2_ATOMIC_PERSISTENCE=NOT_RUN
P3_EXTRACTOR_DETERMINISM=NOT_RUN
P4_CAPABILITY_CLOSURE=NOT_RUN
candidate_count=8
candidate_0001_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0002_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0004_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0005_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0007_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0008_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0009_readiness=PENDING_PREFLIGHT_VALIDATION
candidate_0010_readiness=PENDING_PREFLIGHT_VALIDATION
effective_T07_coverage=0
```

No HTTP, transient, atomic, HTML, or PDF capability is PASS. P0 freeze does not authorize P1.

## Self identity

```text
manifest_normalized_self_sha256=45f16d379c1f3fe4d3445f9391ba9537f403647038f90d58afc741548872539a
```

Normalized-self rule: replace only the 64 hexadecimal characters in the unique `manifest_normalized_self_sha256` field with 64 ASCII zeroes, preserve every other byte, and compute SHA-256.
