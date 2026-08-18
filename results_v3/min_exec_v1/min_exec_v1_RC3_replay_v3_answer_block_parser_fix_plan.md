# RC3 replay v3 answer-block parser fix plan

## 1. Stage

Stage: `RC3_replay_v3_answer_block_parser_fix_plan_only`.

This document plans one bounded v3 replay-harness correction for the inherited answer-block boundary defect and one reporting correction for per-surface normalization-audit preservation. It does not modify or execute code. It does not create a v3 harness, implementation note, or result; invoke Python/import/py_compile/tests/replay; access an API/provider; perform retrieval, generation, or dry-run; alter production, controller/detector contracts, the immutable artifact, or historical files; or authorize a replay.

The planning target is the artifact-side expected-answer boundary only. Strict answer equality, RC2-first ordering, RC3 delta checks, protected invariants, and all semantic/controller contracts remain unchanged.

## 2. V2 failure facts

The immutable v2 result is a valid `failed_closed` observation with these facts:

- v2 historical identity gate: `pass`;
- immutable artifact/source identity gate: `pass`;
- 56 JSON blocks parsed for seven samples;
- provider/API/retrieval/generation/dry-run: all `0`;
- completed RC2 samples: `0`;
- RC3 route: not started;
- first mismatch: `P30_NEW_01.rc2_baseline.selected_answer`;
- observed: only the correct controller-returned selected answer;
- expected: that answer followed by `### Prompt`, the fenced prompt body, `### 模型回答`, and the repeated model answer.

The inherited v1 `_answer_block()` recognizes only a later `\n#### ` as its end boundary. The immediate structural successor of `#### method_selected_answer` is the level-three heading `### Prompt`, so the parser passes it and stops only at `#### raw_alias_answer`. This is an artifact parsing-boundary failure, not an RC2 answer/citation/controller/production/artifact change and not an RC3 semantic failure.

The v2 result's top-level empty normalization audit also has a known reporting explanation: the six JSON comparisons completed locally, but the sample-level audit list was assigned to the outer dictionary only if the whole baseline assertion returned. The later selected-answer exception prevented that assignment.

## 3. Historical identities

The following source/result pairs are immutable historical evidence. A future v3 implementation and execution must use these exact paths and SHA256 values as frozen inputs and must not modify, delete, overwrite, rename, or reinterpret them:

| Historical item | Path | SHA256 | Frozen observation |
| --- | --- | --- | --- |
| v1 harness | `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py` | `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6` | Original harness for the first failed-closed replay |
| v1 result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md` | `459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9` | Failed closed at the persisted JSON/runtime container-representation boundary before any RC2 sample completed |
| v2 harness | `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py` | `a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8` | Separate normalization-aware harness preserving strict non-JSON comparisons |
| v2 result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md` | `d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1` | Failed closed at `P30_NEW_01.rc2_baseline.selected_answer`; zero completed RC2 samples; RC3 not started |

The immutable artifact identity remains:

```text
results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md
SHA256=439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3
bytes=972522
```

## 4. V3 version strategy

The future correction must be an independent v3 harness/result pair:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md
```

V3 must inherit, without relaxation:

- v2's recursive comparison-only tuple-to-list normalization on the six permitted persisted JSON surfaces;
- exact dictionary keys, sequence order/length, scalar type/value, and unsupported-container failure behavior;
- strict, non-normalized raw/selected answer comparisons and all other scalar/trace/scope/provenance checks;
- the requirement that all seven RC2 baselines complete before RC3 starts;
- the existing RC3 allowed-delta comparator and protected invariants;
- zero provider/retrieval/generation/dry-run behavior;
- first-mismatch fail-closed reporting;
- a distinct result path that must be absent before execution;
- sibling-temporary-file plus atomic result publication for either pass or failure.

V3 must not call the v2 `main()` or reuse its result-path-absence gate, because the immutable v2 result now legitimately exists. It may reuse frozen pure comparison/controller contracts, but it must own a v3 historical identity gate, a v3 artifact section index, safe answer extraction, per-surface progress state, and the v3 result target.

The v1 `_answer_block()` and v1 `_stored_projection()` must not remain authoritative for v3 expected answer boundaries. If v1 frozen reconstruction is reused for non-answer inputs, v3 must validate all six answer blocks through the new structural index, use the structurally extracted `method_raw_answer` as the frozen raw input, and use the structurally extracted `method_selected_answer` in the stored baseline projection. No unsafe inherited answer extraction may silently feed a v3 comparison.

## 5. Artifact section grammar

V3 must treat each sample as a declared ordered document grammar, not as an arbitrary regex search area. The global grammar is:

1. each sample begins with one exact level-two sample heading;
2. sample headings occur once each in the already-frozen seven-sample order;
3. a sample ends at the next validated level-two sample heading or artifact end;
4. inside a sample, declared structural headings have exact level and exact text;
5. heading-like text inside a validated fenced code block is content, not a structural node;
6. a malformed or unterminated fence that makes heading classification ambiguous fails closed.

The current required per-sample structural heading order is:

```text
### 样本元信息
### 模型可见字段
### 已排除的 hidden/gold 字段
### Topic Rerank Diagnostics
### 检索到的三元组
### 检索到的 reasoning paths
### allowed IDs
### Citation Constraint v1
### Citation Format Recoverability Audit Only
#### recoverable_citation_validation_answer
#### alias_map
### Evidence-Constrained Explanation Method Controller
#### alias_surface_scan_json
#### typed_support_expectations_json
#### relation_licenses_json
#### claim_units_before_after_json
#### typed_support_before_after_json
#### relation_scope_before_after_json
#### boundary_risks_before_after_json
#### rc2_acceptance_contract_json
#### method_raw_answer
#### method_rewritten_answer
#### method_selected_answer
### Prompt
### 模型回答
#### raw_alias_answer
#### canonical_answer
#### rendered_answer
### ID retry 后处理
#### initial_answer
#### initial evidence ID 校验
#### final_answer
#### final evidence ID 校验
### evidence ID 校验
### Skeleton Template Audit
### Canonicalization / Safe Rewrite Audit
#### original_answer
#### rewritten_answer
### 非 evidence ID 风险检测提示
```

Every declared heading must occur exactly once within its sample and in this order. The grammar is artifact-version-specific but sample-ID-independent. A future structure change requires a new reviewed grammar/version; v3 must not infer acceptance from similar text.

Structural delimiters are outside answer content. For an answer field, the grammar requires its exact heading, the exact heading-to-payload separator, the payload, the exact payload-to-successor separator, and the declared immediate successor. Extraction excludes only those validated format delimiters. It does not trim the payload.

## 6. Structural index design

The future v3 index must be constructed once per sample before any answer is used. Its planned responsibilities are:

1. Validate the unique global sample heading and its sample boundaries.
2. Scan line boundaries while tracking fenced-code state so prompt content cannot create false section nodes.
3. Record exact character offsets, heading levels, and names for every declared structural heading.
4. Record every other out-of-fence heading-like candidate for ambiguity checks; do not silently treat such a candidate as an answer end.
5. Require exactly one occurrence of each declared heading and reject missing or duplicate nodes.
6. Compare the indexed node order with the declared grammar exactly; no sorting, fuzzy name match, prefix match, or skipped node is permitted.
7. Resolve an answer start from its single indexed answer heading and its validated separator.
8. Resolve the end only from that field's indexed immediate structural successor.
9. Verify that the successor is the next structural node, not merely a later allowed node found after intervening structure.
10. Detect a reserved structural-heading collision or any heading-like candidate whose role cannot be distinguished from answer content; ambiguity fails closed rather than truncating or guessing.
11. Produce answer payload spans and structure diagnostics without changing the artifact text.

Ordinary paragraphs, lists, citations, punctuation, and fenced Markdown inside an answer remain payload. V3 must never stop merely because answer text resembles a sentence from the mismatch or because any arbitrary `###`/`####` is encountered. If an out-of-fence heading line makes the content/structure distinction ambiguous, v3 fails closed and returns no answer for that field; it does not silently truncate the answer.

The index and extractor must be keyed by declared field/section names, never by `P30_NEW_01` or any other sample ID. All seven samples traverse the same grammar and successor map.

## 7. Allowed-successor map

The complete required contract for the six answer fields is:

| Answer field | Required field heading | Only allowed immediate successor | Successor heading |
| --- | --- | --- | --- |
| `method_raw_answer` | `#### method_raw_answer` | `method_rewritten_answer` | `#### method_rewritten_answer` |
| `method_rewritten_answer` | `#### method_rewritten_answer` | `method_selected_answer` | `#### method_selected_answer` |
| `method_selected_answer` | `#### method_selected_answer` | `Prompt` | `### Prompt` |
| `raw_alias_answer` | `#### raw_alias_answer` | `canonical_answer` | `#### canonical_answer` |
| `canonical_answer` | `#### canonical_answer` | `rendered_answer` | `#### rendered_answer` |
| `final_answer` | `#### final_answer` | `final evidence ID 校验` | `#### final evidence ID 校验` |

`method_selected_answer -> Prompt` is a general field-structure rule applied identically to every sample. It is not a `P30_NEW_01` exception. The parser must not search for `Prompt` text in the answer, special-case `### Prompt`, match a complete answer sentence, or accept any arbitrary Markdown heading as the boundary.

The full section grammar additionally validates `Prompt -> 模型回答 -> raw_alias_answer`. This ensures a selected-answer payload cannot include the prompt, the repeated model answer, or a later alias/audit block even when extraction is requested only for `method_selected_answer`.

## 8. Answer extraction contract

For each supported field, v3 extraction must satisfy all of the following before returning a value:

- the field heading occurs exactly once;
- the start offset and required heading-to-payload separator are unique;
- the immediate indexed successor exactly matches the allowed-successor map;
- the payload-to-successor separator is structurally valid and unambiguous;
- the answer payload is non-empty;
- the returned text is the exact payload slice from the artifact;
- no `.strip()`, whitespace normalization, line-ending rewrite, Unicode normalization, citation rewrite, deduplication, semantic matching, or fuzzy comparison is applied;
- the payload contains no bytes/characters from the successor heading or any later Prompt, model-answer, retry, citation-validation, or audit section;
- an unexpected candidate before the required successor causes failure; the extractor never skips it to locate a later allowed heading;
- boundary selection uses only the declared grammar and indexed offsets, not sample ID, answer wording, citations, or controller output.

Mandatory artifact separators are grammar delimiters rather than answer content. Their validation and exclusion must be explicit so that preserving the payload does not depend on stripping leading or trailing whitespace.

V3 should structurally extract and validate all six fields for every sample during the identity/parse phase, even though the replay currently consumes only `method_raw_answer` and `method_selected_answer`. This makes grammar drift on the other four declared answer surfaces fail before RC2 execution and prevents partial field coverage.

## 9. Unknown-structure stop conditions

V3 planning or future execution must fail closed at the earliest of:

- a missing, duplicate, extra, or reordered sample heading;
- a missing, duplicate, extra, unknown, or reordered declared structural heading;
- a heading level/name mismatch, including a future renamed variant that only resembles a declared heading;
- a malformed/unterminated fence or other ambiguity in deciding whether a heading-like line is structure or content;
- a reserved structural heading appearing where answer content would make its role ambiguous;
- an out-of-fence heading candidate inserted between an answer start and its required successor when it cannot be proven to be content;
- a missing or non-immediate allowed successor;
- an intervening structural node before the allowed successor;
- an empty answer payload;
- a sample ending before the required successor;
- any need to scan past unknown structure to find a later whitelisted heading;
- any need for a sample-ID, full-sentence, prefix, fuzzy, or arbitrary-heading exception.

Failure diagnostics must identify the sample, field or structural node, expected immediate successor/order, and observed structural candidate. Diagnostics may quote heading names and offsets but must not expose prompt bodies, secrets, or unrelated answer content.

An ambiguous Markdown heading inside an answer is never used as a truncation boundary. If it cannot be unambiguously classified under the declared grammar, the sample fails closed instead of returning a shortened answer.

## 10. Normalization-audit preservation

V3 must keep v2's comparison semantics but replace sample-end audit publication with per-surface immediate state updates. A canonical RC2 surface order must be declared, beginning with the six normalized JSON surfaces in their existing order and continuing through every strict scalar/citation/trace/scope/provenance assertion.

The six JSON surfaces are:

```text
alias_surface_scan_json
claim_units_before_after_json
typed_support_before_after_json
relation_scope_before_after_json
boundary_risks_before_after_json
rc2_acceptance_contract_json
```

For each sample, progress state must contain:

```text
completed_surfaces
failed_surface
unstarted_surfaces
representation_normalizations
```

Publication contract:

1. Initialize all declared surfaces as unstarted after identity/parse success.
2. Start one surface at a time in deterministic order.
3. For a JSON surface, collect normalization events locally while performing the exact v2 comparison.
4. Only after that surface comparison succeeds, atomically append its name to `completed_surfaces`, remove it from `unstarted_surfaces`, and store its audit list under `representation_normalizations[surface]`. Store an explicit empty list when the surface completed with no representation event.
5. If a surface fails, record it only in `failed_surface` with the exact path/category/diagnostic; do not append it to `completed_surfaces` and do not label it pass.
6. Leave every later surface in `unstarted_surfaces`.
7. Preserve all earlier completed-surface audit entries in the failed result.
8. Append a sample to the existing `completed_samples` list only after every RC2 baseline surface for that sample succeeds.
9. Do not start RC3 until all seven samples are in `completed_samples`.

`representation_normalizations` must be nested by sample and surface. Each event retains v2's `container_representation`, exact path, `from_type=tuple`, and `to_type=list` semantics; the audit should also identify expected/observed side so equal-looking JSON output cannot obscure where the tuple originated. This changes reporting granularity only, not comparison acceptance.

For a selected-answer failure after six JSON surfaces, the result must show those six surfaces as completed with six explicit per-surface audit lists, show any intervening strict surface such as `raw_answer` as completed if it passed, show `selected_answer` as the failed surface, retain all later surfaces as unstarted, keep the sample out of `completed_samples`, and show RC3 as not started.

## 11. V3 result schema

The v3 result must retain the v2 payload contract and add explicit identity and progress detail. The planned logical schema is:

```text
stage
status
historical_identities
  v1_harness: path, expected_sha256, observed_sha256, status
  v1_result: path, expected_sha256, observed_sha256, status
  v2_harness: path, expected_sha256, observed_sha256, status
  v2_result: path, expected_sha256, observed_sha256, status
v3_identity
  harness_path, approved_sha256, observed_sha256, pre_execution_status
artifact
source_hashes
identity
  historical_identity_gate
  artifact_identity_gate
  structure_identity_gate
  sample_order
  json_blocks
operation_counts
completed_samples
rc2_surface_progress
  <sample_id>
    completed_surfaces
    failed_surface
    unstarted_surfaces
    representation_normalizations
rc3_progress
  started
  completed_samples
first_mismatch
interpretation
```

Schema rules:

- `completed_surfaces`, `failed_surface`, and `unstarted_surfaces` are mutually consistent partitions of the declared surface order for each sample, with at most one failed surface in a first-mismatch run.
- `representation_normalizations` contains an entry for every completed JSON surface, including explicit empty arrays, and contains no pass claim for an incomplete surface.
- `completed_samples` retains its historical meaning: complete RC2 samples only, not partial surface progress.
- `rc3_progress.started` remains false until all seven RC2 samples complete.
- `first_mismatch` remains the authoritative stop reason and includes the exact structural or comparison path.
- operation counts remain explicit; no provider/retrieval/generation/dry-run activity is implied by replay.
- pass and failure payloads use the same schema and the same distinct atomic v3 result target.

## 12. Proposed future files

Under a separate implementation-only authorization, the only files that may be created are:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py
results_v3/min_exec_v1/min_exec_v1_RC3_replay_v3_answer_block_parser_fix_implementation_note.md
```

That implementation stage must not create a result. After the v3 harness is finalized, its SHA256 must be computed read-only and frozen in the implementation note and in a separate user execution authorization. Because a file cannot safely contain and verify its own recursively changing hash, the approved v3 harness hash must be checked as a pre-execution identity condition before invocation and recorded as expected/observed in the later v3 result.

Before any separately authorized future execution, the complete identity sequence is:

1. the finalized v3 harness path exists and its observed SHA256 equals the separately approved frozen SHA256;
2. all four v1/v2 historical paths and hashes match Section 3;
3. the immutable artifact path/hash/bytes and protected production hashes match their frozen values;
4. the v3 result path is absent;
5. only then may artifact parsing and RC2 processing begin.

The only future execution output path is:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md
```

No future step may modify production, the artifact, v1/v2 harnesses or results, normalization semantics, the RC3 detector/controller contract, delta rules, or protected invariants. No fresh hold7, manual scoring, frozen30, baseline rerun, provider call, retrieval, generation, or dry-run is within scope.

## 13. Readiness decision

```text
ready_for_bounded_v3_answer_block_parser_fix_implementation_only
```

This decision authorizes only a separately requested bounded implementation that creates the v3 harness and implementation note listed above. It does not authorize Python/import/py_compile/tests/replay or creation of the v3 result.
