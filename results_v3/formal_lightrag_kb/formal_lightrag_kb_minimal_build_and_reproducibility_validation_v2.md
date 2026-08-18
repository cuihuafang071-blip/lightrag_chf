# Formal LightRAG KB Minimal Build and Reproducibility Validation v2

## 1. Stage result

```text
CURRENT_STAGE = FORMAL_LIGHTRAG_KB_BUILDER_AND_DUAL_BUILD_EXECUTION
FORMAL_LIGHTRAG_KB_BUILD_AND_REPRODUCIBILITY = PASS
NEXT_READINESS = READY_FOR_FORMAL_LIGHTRAG_KB_FREEZE_DECISION_ONLY
```

The frozen minimal builder was implemented using the Python standard library. Build A and Build B each independently re-read and transformed the same eight frozen authority inputs, validated in a sibling temporary directory, and published by same-filesystem rename only after validation passed. Build B did not read or copy Build A.

## 2. Contract and builder identities

```text
CONTRACT_SHA256 = 162d0ee58eac6f75572b0b1080e6ae4a8a5234e1fe0762a3008fed6a203fb8e5
BUILDER_SHA256 = 78bd35ef3a0608a4941faac8ced0e19fbeece0e275d22ce3a49eff67b2cbbb12
PACKAGE_SCHEMA_VERSION = formal_lightrag_kb_l1_v1
```

## 3. Authority input identities

| Authority artifact identifier | Verified raw SHA-256 |
|---|---|
| `stage2f_d_successor_locator_association_map_v2` | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| `stage2f_d_successor_pre_admission_candidate_ledger_v2` | `675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb` |
| `stage2f_e0_source_bibliographic_metadata_ledger_v1` | `39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568` |
| `stage2f_e_formal_admission_manifest_v1` | `5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52` |
| `stage2f_e_formal_claim_registry_v1` | `b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd` |
| `stage2f_e_formal_evidence_support_registry_v1` | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| `stage2f_e_formal_source_registry_v1` | `f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4` |
| `stage2f_e_per_claim_atomic_admission_transaction_ledger_v1` | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |

## 4. Build counts and validation

| Check | Build A | Build B |
|---|---:|---:|
| `sources.jsonl` | 18 | 18 |
| `claims.jsonl` | 104 | 104 |
| `evidence_supports.jsonl` | 208 | 208 |
| `transactions.jsonl` | 104 | 104 |
| `retrieval_records.jsonl` | 104 | 104 |
| `evidence_sidecar.jsonl` | 104 | 104 |
| `graph_nodes.jsonl` | 366 | 366 |
| `graph_edges.jsonl` | 728 | 728 |
| Formal IDs preserved | PASS | PASS |
| Claim-source binding | 104/104 | 104/104 |
| Claim-transaction binding | 104/104 | 104/104 |
| Claim-evidence binding | 104/104 | 104/104 |
| Evidence-role binding | 208/208 | 208/208 |
| Locator binding | 208/208 | 208/208 |
| Retrieval-sidecar binding | 104/104 | 104/104 |
| Duplicate IDs | 0 | 0 |
| Orphans | 0 | 0 |
| Inferential-null split | 63 YES / 41 NO | 63 YES / 41 NO |
| Cluster-counting split | 16 count / 2 unresolved | 16 count / 2 unresolved |
| Claim-counting split | 96 count / 8 unresolved | 96 count / 8 unresolved |
| No generated semantics | PASS | PASS |
| No forbidden fields | PASS | PASS |
| No host/run metadata | PASS | PASS |
| Graph domains | PASS | PASS |
| Build validation | PASS | PASS |

## 5. Output identities and byte reproducibility

| Output file | Build A SHA-256 | Build B SHA-256 | Rows A/B | Byte-identical |
|---|---|---|---:|---|
| `sources.jsonl` | `ce84863b9b30563ecc7d97fc5dd2222abdd005df07d39ed419950a75f38d6eb5` | `ce84863b9b30563ecc7d97fc5dd2222abdd005df07d39ed419950a75f38d6eb5` | 18/18 | YES |
| `claims.jsonl` | `8950f6625ea866a26b6a705005bda575c3bcd8f429a4e1f33a1a833a704dc1ed` | `8950f6625ea866a26b6a705005bda575c3bcd8f429a4e1f33a1a833a704dc1ed` | 104/104 | YES |
| `evidence_supports.jsonl` | `01fe850a72827e43da09e33d2ac190abe0bb063caa349a049d5a80965328d3e7` | `01fe850a72827e43da09e33d2ac190abe0bb063caa349a049d5a80965328d3e7` | 208/208 | YES |
| `transactions.jsonl` | `a0c1a4a2bef2f8a5a49d31d39a456add2be5f3e3f8538affd77f62325501159b` | `a0c1a4a2bef2f8a5a49d31d39a456add2be5f3e3f8538affd77f62325501159b` | 104/104 | YES |
| `retrieval_records.jsonl` | `7f860cc8001ae292631b3e5e7cbb25edd79723620a6dfd888569a49961e3cbeb` | `7f860cc8001ae292631b3e5e7cbb25edd79723620a6dfd888569a49961e3cbeb` | 104/104 | YES |
| `evidence_sidecar.jsonl` | `15d50d2d4e6b956043bf25ec7cfc61aa6226219c3ba5644e1f4450046002c542` | `15d50d2d4e6b956043bf25ec7cfc61aa6226219c3ba5644e1f4450046002c542` | 104/104 | YES |
| `graph_nodes.jsonl` | `b824c2417fcb15b4c4562f871f965a0ed6c3531b32aaaa5792494159feab8718` | `b824c2417fcb15b4c4562f871f965a0ed6c3531b32aaaa5792494159feab8718` | 366/366 | YES |
| `graph_edges.jsonl` | `bbca03c47d739a7ae3516a8e7029ea6673a5d56f4ef8c36aaa3c618286741cfe` | `bbca03c47d739a7ae3516a8e7029ea6673a5d56f4ef8c36aaa3c618286741cfe` | 728/728 | YES |
| `package_manifest.json` | `225a553372450d6d2ba01c438b99322a52355c7ed878a3abaf98baf92661a757` | `225a553372450d6d2ba01c438b99322a52355c7ed878a3abaf98baf92661a757` | 1/1 | YES |
| `validation_report.json` | `317b79b030b295ff611c822e1cd94381592705a3a56fb1ebed4938b7c7eedce6` | `317b79b030b295ff611c822e1cd94381592705a3a56fb1ebed4938b7c7eedce6` | 1/1 | YES |

```text
DATA_JSONL_BYTE_IDENTICAL = 8/8
DATA_JSONL_SHA_MATCH = 8/8
DATA_JSONL_RECORD_ORDER_MATCH = 8/8
PACKAGE_MANIFEST_BYTE_IDENTICAL = YES
VALIDATION_REPORT_BYTE_IDENTICAL = YES
RETRIEVAL_BINDINGS_IDENTICAL = 104/104
SIDECAR_BINDINGS_IDENTICAL = 104/104
BUILD_A_B_FILES_DISTINCT_INODES = 10/10
BUILD_A_B_SYMLINKS = 0
```

## 6. Generation identity

The canonical descriptor hash was independently recomputed for both builds.

```text
GENERATION_SHA256_A = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
GENERATION_SHA256_B = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
GENERATION_SHA256_MATCH = YES
```

## 7. Scope audit and final readiness

```text
R2_BLUEPRINT_READ = NO
FORMAL_TEST_READ = NO
SECRET_READ = NO
API_CALLS = 0
NETWORK_REQUESTS = 0
EMBEDDING_PERFORMED = NO
LIGHTRAG_INSERTION_PERFORMED = NO
RETRIEVAL_PERFORMED = NO
BLOCKERS = NONE
FORMAL_LIGHTRAG_KB_BUILD_AND_REPRODUCIBILITY = PASS
NEXT_READINESS = READY_FOR_FORMAL_LIGHTRAG_KB_FREEZE_DECISION_ONLY
```
