# Formal LightRAG Embedding Dependency Resolution v2

## 1. Supersession and bounded correction

```text
CURRENT_STAGE = LIGHTRAG_EMBEDDING_MINIMAL_CORRECTION_AND_BOUNDED_INSERTION
SUPERSEDES = formal_lightrag_kb_embedding_dependency_resolution_v1.md
SUPERSEDED_FILE_SHA256 = f185626711790c19c239f53a57ee9e48f68b6dbaccce8f46cee84bbd63f95f65
SUBSTANTIVE_CORRECTION_COUNT = 1
SUBSTANTIVE_CORRECTION = POOLING_POLICY: masked mean pooling -> CLS pooling
EMBEDDING_FREEZE_STATUS = COMPLETE_AND_FROZEN
```

The historical v1 file remains unchanged. This v2 record corrects only the pooling implementation. It does not reopen model selection, compare pooling alternatives, or change any other frozen execution policy.

## 2. Frozen identities

```text
FREEZE_MANIFEST_SHA256 = 62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2
GENERATION_SHA256 = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
LIGHTRAG_DISTRIBUTION = lightrag-hku
LIGHTRAG_VERSION = 1.2.8

MODEL_ID = BAAI/bge-small-zh-v1.5
MODEL_REVISION_OR_LOCAL_IDENTITY = 7999e1d3359715c523056ef9478215996d62a620
EMBEDDING_DIMENSION = 512
EMBEDDING_LIBRARY = transformers + torch
TRANSFORMERS_VERSION = 5.5.3
TORCH_VERSION = 2.11.0
DEVICE_POLICY = cpu
INFERENCE_DTYPE_POLICY = float32
MODEL_LOAD_POLICY = exact local snapshot; local_files_only=true
NETWORK_ENVIRONMENT = HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1
```

The frozen snapshot content identities remain:

| Snapshot file | SHA-256 |
|---|---|
| `config.json` | `3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a` |
| `model.safetensors` | `354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026` |
| `tokenizer.json` | `48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26` |
| `tokenizer_config.json` | `e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a` |
| `special_tokens_map.json` | `b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3` |
| `vocab.txt` | `45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c` |

## 3. Corrected representation contract

```text
MODEL_MODE = eval
GRADIENT_POLICY = torch.inference_mode
TOKENIZATION_POLICY = tokenizer defaults with padding=true and truncation=true
MAX_INPUT_POLICY = max_length=512 tokens including special tokens
POOLING_POLICY = CLS pooling: last_hidden_state[:, 0, :]
NORMALIZATION_POLICY = per-row L2 normalization after CLS pooling
OUTPUT_POLICY = contiguous numpy float32 matrix shaped [batch_size, 512]
BATCH_POLICY = preserve caller order; deterministic fixed maximum batch size 16; no length bucketing; concatenate in input order
EMPTY_BATCH_POLICY = return numpy.empty((0, 512), dtype=float32)
EMPTY_TEXT_POLICY = tokenize and embed as an ordinary empty string; no substitution text
QUERY_PREFIX_POLICY = NONE
DOCUMENT_PREFIX_POLICY = NONE
NETWORK_REQUIRED = NO
SECRET_REQUIRED = NO
```

The query and document prefix policies are intentionally fixed to `NONE` for this minimal substrate. They are not missing settings and are not expanded into a second embedding pipeline in this stage.

## 4. LightRAG compatibility and readiness

The corrected implementation remains directly compatible with LightRAG 1.2.8 as an asynchronous `EmbeddingFunc(embedding_dim=512, max_token_size=512, func=...)`. The wrapper must load only the exact local snapshot, fail closed on identity or output-contract mismatch, process batches of at most 16 in caller order, and return normalized NumPy `float32` rows.

```text
LIGHTRAG_EMBEDDING_FUNC_COMPATIBLE = YES
MODEL_RESELECTED = NO
POOLING_COMPARISON_PERFORMED = NO
EMBEDDING_BENCHMARK_PERFORMED = NO
NETWORK_USED = NO
MODEL_DOWNLOADED = NO
SECRET_READ = NO
FORMAL_TEST_READ = NO
RETRIEVAL_PERFORMED = NO

BLOCKERS = NONE
EMBEDDING_FREEZE_STATUS = COMPLETE_AND_FROZEN
NEXT_READINESS = READY_FOR_IMMEDIATE_LIGHTRAG_THIN_ADAPTER_AND_BOUNDED_INSERTION
```
