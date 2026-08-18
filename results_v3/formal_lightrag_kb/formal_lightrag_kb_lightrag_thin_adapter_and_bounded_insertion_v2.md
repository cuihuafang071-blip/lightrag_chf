# Formal LightRAG Thin Adapter and Bounded Insertion v2

## 1. Stage outcome

```text
CURRENT_STAGE = LIGHTRAG_EMBEDDING_MINIMAL_CORRECTION_AND_BOUNDED_INSERTION
LIGHTRAG_INSERTION_STATUS = PASS_AND_BOUND_TO_FROZEN_FORMAL_KB
```

The bounded execution corrected the embedding representation to frozen CLS pooling, invoked LightRAG 1.2.8 `insert_custom_kg` against canonical Build A, and completed post-insertion structural validation. No retrieval or generation experiment was run.

## 2. Input and implementation identities

```text
FREEZE_MANIFEST_SHA256 = 62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2
CANONICAL_FORMAL_KB = results_v3/formal_lightrag_kb/build_v1/build_A/generation
GENERATION_SHA256 = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
CANONICAL_KB_HASH_MATCH = 10/10
SOURCE_KB_MUTATED = NO
BUILD_B_USED_AS_INPUT = NO

LIGHTRAG_DISTRIBUTION = lightrag-hku
LIGHTRAG_VERSION = 1.2.8
EMBEDDING_RESOLUTION_V2_SHA256 = d9f5aa79b353a3a5ff5a72a329772a6ce8d87a18415a72f40ca2eeed2ade607e
ADAPTER_SHA256 = 3e10a51b422b99d026fa7de32d37e37dbf4e0f7e7fd6f95b01b6c329f89b4d1b
```

## 3. Corrected embedding and smoke check

```text
EMBEDDING_MODEL = BAAI/bge-small-zh-v1.5
EMBEDDING_REVISION = 7999e1d3359715c523056ef9478215996d62a620
POOLING_POLICY = CLS pooling: last_hidden_state[:, 0, :] followed by per-row L2 normalization
QUERY_PREFIX_POLICY = NONE
DOCUMENT_PREFIX_POLICY = NONE
EMBEDDING_DIMENSION = 512
DEVICE = cpu
DTYPE = float32
MAX_LENGTH = 512
BATCH_SIZE_MAX = 16
MODEL_LOAD = exact local snapshot; local_files_only=true
```

Pre-insertion smoke results:

| Check | Result |
|---|---|
| Offline snapshot load | PASS |
| Output shape | PASS: `[2, 512]` |
| Output dtype | PASS: `float32` |
| Finite values | PASS |
| Per-row L2 norm | PASS: approximately 1 within `1e-6` |
| Same-input repeat determinism | PASS: exact NumPy array equality |

```text
EMBEDDING_SMOKE_CHECK = PASS
```

The smoke inputs were fixed synthetic Chinese/English aquaculture phrases, not DEV QA, Formal Test, or Gold content. No pooling comparison or embedding benchmark was performed.

## 4. Thin adapter and insertion behavior

The adapter:

- verified the freeze manifest and all ten canonical package files before creating the workspace;
- loaded only the exact local model snapshot with offline flags enabled;
- wrapped corrected CLS output in LightRAG `EmbeddingFunc(embedding_dim=512, max_token_size=512)`;
- passed the 104 frozen `retrieval_text` values directly to `insert_custom_kg`, one per `formal_claim_id` with `chunk_order_index=0`;
- imported the supplied 366 frozen graph nodes and 728 frozen directed graph edges, using canonical JSON node keys and descriptions as a deterministic adapter representation;
- used an isolated fresh workspace and the stock LightRAG KV/vector/NetworkX storage classes;
- fixed the NetworkX adapter projection as directed so frozen source-to-target edge semantics were retained;
- provided a fail-closed LLM function that was never called.

LightRAG applies its built-in `clean_text` boundary trim before deriving the internal chunk content hash. The adapter deterministically recomputed that same internal identity and preserved the exact `formal_claim_id` as the stored chunk `source_id`; no semantic rewriting, splitting, merging, or adjacent-evidence borrowing occurred.

## 5. Retrieval-unit and evidence round-trip validation

```text
FROZEN_RETRIEVAL_RECORDS = 104
INSERTION_UNITS = 104
INSERTED_RETRIEVAL_UNITS = 104

FORMAL_CLAIM_ID_PRESERVED = 104/104
INTERNAL_TO_FORMAL_ROUNDTRIP = 104/104
FORMAL_TO_SIDECAR_RESOLUTION = 104/104
DIRECT_RESULT_RESOLUTION = 104/104
METHOD_BOUNDARY_RESOLUTION = 104/104

CLAIM_SPLIT_COUNT = 0
CLAIM_MERGE_COUNT = 0
MODEL_GENERATED_KNOWLEDGE = 0
MODEL_GENERATED_RELATIONS = 0
UNRESOLVED_INTERNAL_OBJECTS = 0
```

For every inserted retrieval unit, the persisted internal chunk ID resolves to its stored `source_id`, that value resolves to one frozen sidecar row, and both the sidecar `DIRECT_RESULT` and `METHOD_BOUNDARY` identities match the corresponding frozen retrieval record.

## 6. Frozen graph and persisted workspace validation

```text
GRAPH_NODES = 366
GRAPH_EDGES = 728
GRAPH_DIRECTION = DIRECTED
GRAPH_IDENTITY_MATCH = PASS

CHUNK_VECTOR_RECORDS = 104
ENTITY_VECTOR_RECORDS = 366
RELATIONSHIP_VECTOR_RECORDS = 728
TEXT_CHUNK_KV_RECORDS = 104
TEXT_CHUNK_UNIQUE_FORMAL_CLAIM_IDS = 104
```

Each stored graph node retained the canonical serialized frozen node as its description and a deterministic structured node identity. Each stored directed edge retained its canonical frozen edge serialization, relation type, endpoints, and direction. The persisted GraphML independently reloads as directed with exactly 366 nodes and 728 edges.

Actual workspace artifacts:

| Artifact | SHA-256 | Structural role |
|---|---|---|
| `graph_chunk_entity_relation.graphml` | `6a926e0a45b169db265218ab783d6d9af2c78e9939c5aa344c6461e1b1d1c6d5` | Directed 366-node/728-edge graph |
| `kv_store_text_chunks.json` | `64c339b88774c96baac81f28dff3cea0ee4b75cd33f4de199c0b112a20482607` | 104 internal-to-formal chunk records |
| `vdb_chunks.json` | `1e3463c896108a1e9261142a345b81c5be2dfa322bbc77f9b3900cf25e038f92` | 104 normalized 512-dimensional vectors |
| `vdb_entities.json` | `5cef2788ef1e1463cb3813b5826e7b81cf132870b2c5239215e06f32e0207ad6` | 366 normalized 512-dimensional vectors |
| `vdb_relationships.json` | `2fb9ff095613ab2e33ae613e4203a33ad786a760ee4971082719cefbd0a8b2a5` | 728 normalized 512-dimensional vectors |

## 7. Scope audit and readiness

```text
LIGHTRAG_INSERTION_PERFORMED = YES
WORKSPACE_CREATED = YES
WORKSPACE = results_v3/formal_lightrag_kb/lightrag_workspace_v1/

API_CALLS = 0
NETWORK_REQUESTS = 0
MODEL_GENERATION_CALLS = 0
LLM_ENTITY_EXTRACTION_CALLS = 0
LLM_RELATION_EXTRACTION_CALLS = 0
FORMAL_TEST_READ = NO
GOLD_READ = NO
SECRET_READ = NO
RETRIEVAL_PERFORMED = NO
DEV_QA_GENERATION_PERFORMED = NO

BLOCKERS = NONE
LIGHTRAG_INSERTION_STATUS = PASS_AND_BOUND_TO_FROZEN_FORMAL_KB
NEXT_READINESS = READY_FOR_DEV_RETRIEVAL_INTEGRITY_AND_METHOD_CONFIGURATION
```
