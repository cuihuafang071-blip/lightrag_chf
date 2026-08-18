# Formal LightRAG Thin Adapter and Bounded Insertion v1

## 1. Stage outcome

```text
CURRENT_STAGE = LIGHTRAG_THIN_ADAPTER_AND_BOUNDED_INSERTION
COMPATIBILITY_GATE = FAIL_CLOSED
LIGHTRAG_INSERTION_STATUS = NOT_PERFORMED
```

The compatibility gate stopped execution before adapter implementation and workspace creation. The installed LightRAG insertion API requires an embedding function for vector-storage upserts, but this project has no frozen embedding configuration authorized for the current Formal KB direction. Selecting or synthesizing one is expressly prohibited.

## 2. Frozen Formal KB identity

```text
FREEZE_MANIFEST_SHA256 = 62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2
CANONICAL_FORMAL_KB = results_v3/formal_lightrag_kb/build_v1/build_A/generation
CANONICAL_KB_HASHES_MATCH = 10/10
GENERATION_SHA256 = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
SOURCE_KB_MUTATED = NO
BUILD_B_USED_AS_INPUT = NO
```

The freeze manifest was verified before compatibility inspection. Its canonical role binds Build A, its witness role excludes Build B from downstream use, and all ten canonical package-file hashes match the frozen manifest.

## 3. Local LightRAG compatibility inspection

```text
LIGHTRAG_DISTRIBUTION = lightrag-hku
LIGHTRAG_VERSION = 1.2.8
LIGHTRAG_SOURCE = local editable project package
NETWORK_DOCUMENTATION_LOOKUP = NO
```

Read-only inspection of the installed/local `LightRAG` implementation established:

| Required capability | Observed local behavior | Result |
|---|---|---|
| Consume frozen retrieval records without semantic re-chunking | `insert_custom_kg` accepts caller-supplied chunks and does not invoke normal document chunking | Compatible in principle |
| Preserve `formal_claim_id` | Caller data can carry it as `source_id`, but the chunk storage key is derived from content rather than accepting the formal ID directly | Requires adapter mapping and post-insertion proof |
| Disable LLM entity/relation extraction | `insert_custom_kg` accepts supplied entities and relationships, avoiding the normal extraction path | Compatible in principle |
| Import frozen graph | Supplied entities/relationships can be upserted without LLM extraction | Compatible in principle, subject to representation mapping |
| Deterministic formal-ID round-trip | Must be established by a future adapter through exact stored mapping and sidecar resolution | Not executed |
| Keep canonical KB immutable | A separate working directory is supported | Compatible in principle |
| Insert without embedding dependency | Chunk, entity, and relationship vector stores call `embedding_func` during every non-empty upsert | Not compatible without a configured embedding |

## 4. First blocker

The local `LightRAG.ainsert_custom_kg` path performs all of the following for a non-empty formal package:

1. upserts supplied chunks into `chunks_vdb`;
2. upserts supplied entities into `entities_vdb`;
3. upserts supplied relationships into `relationships_vdb`.

The configured `NanoVectorDBStorage.upsert` calls `embedding_func` on record content before persistence. `LightRAG` initialization also expects an embedding function exposing its dimension. Therefore insertion of 104 frozen retrieval units and/or the 366/728 frozen graph projection cannot complete through the actual LightRAG insertion API without an embedding implementation.

Existing project runners obtain their embedding function/model from runtime environment configuration. Historical reports explicitly distinguish historical embedding use from a currently frozen selection; no current frozen embedding model/configuration was found among the allowed materials. The stage prohibits reading `.env`, making a new embedding choice, calling an external embedding API, generating dummy/random vectors, modifying LightRAG, or directly fabricating a database that merely resembles LightRAG.

```text
FIRST_BLOCKER = LIGHTRAG_INSERT_CUSTOM_KG_REQUIRES_EMBEDDING_FUNC_BUT_NO_CURRENT_FROZEN_REUSABLE_EMBEDDING_CONFIGURATION_EXISTS
EXTERNAL_LLM_REQUIRED = NO_FOR_CUSTOM_KG_PATH
EXTERNAL_EMBEDDING_REQUIRED = UNRESOLVED_DEPENDENCY
NEW_EMBEDDING_DECISION_REQUIRED = YES
RECHUNKING_REQUIRED = NO_FOR_CUSTOM_KG_PATH
MODEL_GRAPH_EXTRACTION_REQUIRED = NO_FOR_CUSTOM_KG_PATH
UNAVOIDABLE_AUTOMATIC_SUMMARIZATION = NO_FOR_CUSTOM_KG_PATH
FORMAL_CLAIM_ID_ROUNDTRIP_PROVEN = NO_NOT_EXECUTED
```

“External embedding required” is recorded as an unresolved dependency rather than asserted `YES`: a separately frozen offline embedding implementation could theoretically satisfy the API, but none is frozen or authorized now. Proceeding would require a new embedding/configuration decision, which triggers the mandatory stop.

## 5. Execution and integrity disposition

```text
ADAPTER_CREATED = NO
WORKSPACE_CREATED = NO
LIGHTRAG_INSERTION_PERFORMED = NO
INPUT_RETRIEVAL_RECORDS = 104_FROZEN_NOT_INSERTED
INSERTION_UNITS_EXPECTED = 104
INSERTED_RETRIEVAL_UNITS = 0

FORMAL_CLAIM_ID_PRESERVED = NOT_EVALUATED
INTERNAL_TO_FORMAL_ROUNDTRIP = NOT_EVALUATED
FORMAL_TO_SIDECAR_RESOLUTION = NOT_EVALUATED
DIRECT_RESULT_RESOLUTION = NOT_EVALUATED
METHOD_BOUNDARY_RESOLUTION = NOT_EVALUATED

CLAIM_SPLIT_COUNT = 0_NOT_PERFORMED
CLAIM_MERGE_COUNT = 0_NOT_PERFORMED
NEW_GENERATED_KNOWLEDGE = 0
NEW_GENERATED_RELATIONS = 0
UNRESOLVED_INTERNAL_OBJECTS = NOT_APPLICABLE_NO_INTERNAL_OBJECTS_CREATED

GRAPH_NODES = NOT_IMPORTED
GRAPH_EDGES = NOT_IMPORTED
GRAPH_IDENTITY_MATCH = NOT_EVALUATED
```

## 6. Prohibition audit and readiness

```text
API_CALLS = 0
NETWORK_REQUESTS = 0
R2_BLUEPRINT_READ = NO
FORMAL_TEST_READ = NO
GOLD_READ = NO
SECRET_READ = NO
EMBEDDING_PERFORMED = NO
MODEL_GENERATION_PERFORMED = NO
RETRIEVAL_PERFORMED = NO

BLOCKERS = LIGHTRAG_INSERT_CUSTOM_KG_REQUIRES_EMBEDDING_FUNC_BUT_NO_CURRENT_FROZEN_REUSABLE_EMBEDDING_CONFIGURATION_EXISTS
LIGHTRAG_INSERTION_STATUS = NOT_PERFORMED
NEXT_READINESS = BLOCKED_PENDING_SPECIFIC_LIGHTRAG_INSERTION_DEPENDENCY_DECISION
```
