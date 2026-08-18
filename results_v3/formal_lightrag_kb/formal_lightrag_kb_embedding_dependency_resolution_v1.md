# Formal LightRAG Embedding Dependency Resolution v1

## 1. Decision

```text
CURRENT_STAGE = FORMAL_LIGHTRAG_EMBEDDING_DEPENDENCY_RESOLUTION_AND_FREEZE
EMBEDDING_FREEZE_STATUS = COMPLETE_AND_FROZEN
NUMBER_OF_ADMISSIBLE_CANDIDATES = 1
SELECTED_EMBEDDING_MODEL = BAAI/bge-small-zh-v1.5
```

One locally complete, fully offline, fixed-identity embedding implementation satisfies the current requirements. It is frozen directly as the retrieval substrate; no embedding leaderboard or DEV benchmark is required.

This decision does not modify the frozen generation model, Formal KB, retrieval architecture, or experiment questions.

## 2. Frozen Formal KB identity

```text
FREEZE_MANIFEST_SHA256 = 62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2
GENERATION_SHA256 = e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82
LIGHTRAG_VERSION = 1.2.8
```

## 3. Historical-project evidence

Historical project code and reports establish:

- the prior Naive/Ordinary LightRAG route used the exact literal `BAAI/bge-m3` and a declared dimension of 1024;
- its historical identity is recorded in `phase1_baseline_report.md` with raw SHA-256 `d3def7a66fbf3996841c65c178a414d4129b96ec84ece25a7b7f091716ff50c4`;
- historical runners obtained the embedding model through environment configuration and an online compatible API;
- the current project reconciliation explicitly classifies `BAAI/bge-m3` as historical rather than a currently frozen embedding.

```text
HISTORICAL_EMBEDDING_FOUND = YES
HISTORICAL_MODEL_ID = BAAI/bge-m3
HISTORICAL_DIMENSION = 1024
HISTORICAL_MODEL_LOCALLY_CACHED = NO
HISTORICAL_IMPLEMENTATION_OFFLINE_REUSABLE = NO
```

The historical model therefore informs the preference for a BGE-family Chinese retrieval model, but it cannot be reused offline without a prohibited download or external API.

## 4. Local availability inspection

### 4.1 Selected local snapshot

The Hugging Face cache contains one complete embedding-model snapshot:

```text
MODEL_ID = BAAI/bge-small-zh-v1.5
MODEL_REVISION = 7999e1d3359715c523056ef9478215996d62a620
CACHE_SNAPSHOT_IDENTITY = models--BAAI--bge-small-zh-v1.5/snapshots/7999e1d3359715c523056ef9478215996d62a620
MODEL_ARCHITECTURE = BertModel
HIDDEN_SIZE = 512
MAX_POSITION_EMBEDDINGS = 512
TOKENIZER_MODEL_MAX_LENGTH = 512
VOCAB_SIZE = 21128
TORCH_DTYPE_IN_CONFIG = float32
```

The snapshot has the complete config, tokenizer, vocabulary, special-token map, and safetensors weights. Content identities are:

| Snapshot file | SHA-256 |
|---|---|
| `config.json` | `3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a` |
| `model.safetensors` | `354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026` |
| `tokenizer.json` | `48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26` |
| `tokenizer_config.json` | `e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a` |
| `special_tokens_map.json` | `b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3` |
| `vocab.txt` | `45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c` |

With `HF_HUB_OFFLINE=1`, `TRANSFORMERS_OFFLINE=1`, and `local_files_only=True`, the config, tokenizer, and weights all loaded successfully. No text was embedded during this dependency-resolution stage.

Local model metadata identifies a Chinese BERT tokenizer (`tokenize_chinese_chars=true`, `do_lower_case=false`) and a Chinese vocabulary, while its WordPiece tokenizer can represent Latin scientific terminology. This is a directly relevant local-metadata basis for the project's primarily Chinese queries and mixed Chinese-English scientific fields. It is not a benchmark claim.

### 4.2 Other local artifacts

- `BAAI/bge-reranker-base` is a reranker rather than an embedding generator and is inadmissible for `embedding_func`.
- `nomic-embed-text:latest` is cached in Ollama with manifest SHA-256 `0a109f422b47e3a30ba2b10eca18548e944e8a23073ee3f3e947efcf3c45e59f`, model blob SHA-256 `970aa74c0a90ef7482477cf803618e776e173c007bf957f635f1015bfcfef0e6`, and context setting 8192. However, allowed local metadata/history does not establish suitability for the project's Chinese-first mixed-language retrieval, and using its local server route would add a second runtime dependency. It is not admissible under the stated criteria.
- Cached Qwen/GPT artifacts are generation models, not frozen retrieval embeddings.

```text
LOCAL_OFFLINE_EMBEDDING_FOUND = YES
NUMBER_OF_ADMISSIBLE_CANDIDATES = 1
```

## 5. Frozen embedding contract

```text
MODEL_ID = BAAI/bge-small-zh-v1.5
MODEL_REVISION_OR_LOCAL_IDENTITY = 7999e1d3359715c523056ef9478215996d62a620
EMBEDDING_DIMENSION = 512
EMBEDDING_LIBRARY = transformers + torch
TRANSFORMERS_VERSION = 5.5.3
TORCH_VERSION = 2.11.0
TOKENIZERS_VERSION = 0.22.2
NUMPY_VERSION = 2.4.4
NETWORK_REQUIRED = NO
SECRET_REQUIRED = NO
```

Exact inference and representation policy:

```text
MODEL_LOAD_POLICY = exact local snapshot; local_files_only=true
MODEL_MODE = eval
GRADIENT_POLICY = torch.inference_mode
DEVICE_POLICY = cpu
INFERENCE_DTYPE_POLICY = float32
TOKENIZATION_POLICY = tokenizer defaults with padding=true and truncation=true
MAX_INPUT_POLICY = max_length=512 tokens including special tokens
POOLING_POLICY = masked mean pooling over last_hidden_state
NORMALIZATION_POLICY = L2 normalize each pooled row to unit norm using torch.nn.functional.normalize(p=2, dim=1)
OUTPUT_POLICY = contiguous numpy float32 matrix shaped [batch_size, 512]
BATCH_POLICY = preserve caller order; deterministic fixed maximum batch size 16; no length bucketing; concatenate in input order
EMPTY_BATCH_POLICY = return numpy.empty((0, 512), dtype=float32)
EMPTY_TEXT_POLICY = tokenize and embed as an ordinary empty string; no substitution text
QUERY_PREFIX_POLICY = NONE
DOCUMENT_PREFIX_POLICY = NONE
NETWORK_ENVIRONMENT = HF_HUB_OFFLINE=1 and TRANSFORMERS_OFFLINE=1
```

The wrapper must fail closed if any snapshot file hash, revision, library version, hidden size, tokenizer maximum, output dimension, finite-value check, or output dtype differs. It must not fall back to a model name that could trigger a download.

## 6. LightRAG 1.2.8 compatibility

LightRAG 1.2.8 requires an async callable wrapped as:

```text
EmbeddingFunc(
  embedding_dim=512,
  max_token_size=512,
  func=<async batch text to normalized float32 [n,512] implementation>
)
```

The frozen implementation above can be wrapped directly: it accepts an ordered list of strings and returns a NumPy matrix, matching `EmbeddingFunc.__call__` and the vector-store batch upsert contract. No LightRAG package modification, API, secret, server, random vector, or hash embedding is required.

```text
LIGHTRAG_EMBEDDING_FUNC_COMPATIBLE = YES
```

## 7. Scope audit and readiness

```text
NETWORK_USED = NO
MODEL_DOWNLOADED = NO
SECRET_READ = NO
FORMAL_TEST_READ = NO
R2_FORMAL_SPLIT_OR_QUESTION_CONTENT_READ = NO
RETRIEVAL_PERFORMED = NO
LIGHTRAG_INSERTION_PERFORMED = NO
FORMAL_KB_EMBEDDING_PERFORMED = NO
GENERATION_MODEL_RESELECTED = NO

BLOCKERS = NONE
EMBEDDING_FREEZE_STATUS = COMPLETE_AND_FROZEN
NEXT_READINESS = READY_FOR_LIGHTRAG_THIN_ADAPTER_AND_BOUNDED_INSERTION_RETRY
```
