# RC3 replay v3 answer-block parser fix implementation note

## 1. Stage

Current stage: `RC3_replay_v3_document_prefix_and_sample_heading_gate_correction_only`.

The original implementation stage created the independent v3 replay harness and this note. The current correction stage modified only those two files to add the exact document-prefix heading gate and separate metadata headings from sample headings. It performed text-level static inspection only. No Python/import/py_compile/test/harness/replay, API/provider, retrieval, generation, or dry-run execution occurred, and no v3 result was created.

## 2. Files created/modified

Originally created, and modified in the current correction, exactly:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py
results_v3/min_exec_v1/min_exec_v1_RC3_replay_v3_answer_block_parser_fix_implementation_note.md
```

Other existing files modified: none.

Not created:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md
```

Production, the immutable artifact, v1/v2 harnesses, v1/v2 results, and prior plans/notes remain unchanged.

## 3. Historical identities

The v3 pre-import gate freezes these exact source/result identities:

```text
v1 harness
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py
SHA256=ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6

v1 result
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md
SHA256=459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9

v2 harness
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py
SHA256=a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8

v2 result
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md
SHA256=d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1
```

It also freezes the immutable artifact at SHA256 `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`, byte count `972522`, protocol SHA256 `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`, and the three production source hashes inherited from v1.

## 4. Pre-import gate

The v3 source has no top-level direct import of v1, v2, runner, controller, or taxonomy. Top-level imports are standard-library modules only.

`main()` performs this sequence before dynamic authority import:

1. parse the required approved-v3-hash CLI argument;
2. require exactly 64 lowercase hexadecimal characters;
3. calculate the current v3 harness SHA256 and compare it exactly with the approved value;
4. verify paths and hashes for both v1/v2 harness/result pairs;
5. verify immutable artifact path, SHA256, and byte count;
6. verify all three production source paths and hashes;
7. require the v3 result path to be absent;
8. only after all checks pass, add the harness directory to `sys.path` and dynamically import v1/v2 through `importlib`;
9. verify the loaded v1/v2 module paths, frozen constants, JSON-surface tuple, and loaded production module paths/hashes before artifact parsing.

A pre-import mismatch cannot reach artifact parsing or RC2. If the result path remains absent, the future invocation records the failure through the same v3 failed-closed schema without importing authority modules. A pre-existing result is never overwritten.

## 5. Required CLI hash parameter

The CLI requires:

```text
--approved-v3-sha256 <64-lowercase-hex-sha256>
```

The approved and observed values are compared as exact strings and are both retained in the v3 result schema. There is no lowercase conversion, prefix acceptance, or fallback hash.

The corrected finalized approved value for this harness is:

```text
8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c
```

Correction identity history:

```text
before document-prefix correction: db7799eba78d9e9876454ddf48fd86b85eee4d032efb6c6a33c3f9bbe7087e59
after document-prefix correction:  8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c
```

## 6. Fence-aware grammar/index

V3 implements an independent character-offset index over the immutable artifact:

- reads lines with line endings retained and accumulates character offsets;
- recognizes backtick and tilde fenced-code openers/closers;
- ignores heading-looking lines while inside a validated fence;
- fails on mixed/ambiguous fence tokens, invalid backtick info strings, or an unclosed fence;
- records every out-of-fence Markdown heading candidate with exact level, title, offsets, and line number;
- requires every out-of-fence level-one/level-two heading to equal this complete document grammar in exact order: root title, `实验元信息`, `字段泄露控制`, `evidence ID 校验说明`, then the seven frozen sample headings;
- fails closed on any missing, extra, repeated, reordered, renamed, or mis-levelled document heading before sample parsing;
- only after the complete document contract passes, selects the seven exact `(2, sample_id)` signatures from frozen `ORDER` as sample boundaries;
- excludes the three metadata level-two headings from the sample set without ignoring them;
- requires every sample's complete level-three/level-four heading sequence to equal the approved artifact grammar exactly;
- rejects missing, extra, duplicate, reordered, unknown, mis-levelled, or noncanonical headings;
- never scans past intervening structure to find a later acceptable heading.

The structure index is built only after the pre-import identity gate and dynamic authority-path verification pass.

The corrected root/prefix contract is:

```text
# v3 Evidence-Constrained Path Results
## 实验元信息
## 字段泄露控制
## evidence ID 校验说明
## P30_NEW_01
## QV3_006
## P30_NEW_04
## QV3_013
## P30_NEW_03
## QV3_019
## P30_NEW_05
```

The original blocker was that `_index_artifact()` treated every level-two heading as a sample heading. That incorrectly included the three metadata headings and would have failed at `structure.sample_heading_order`. The corrected index first verifies the full level-one/level-two document sequence, then derives exactly seven sample headings by exact frozen signature. Each sample starts at that exact node and ends at the next frozen sample node; the final sample ends at artifact EOF.

## 7. Allowed-successor extraction

All six fields are structurally validated and extracted during identity/parse:

| Field | Required immediate successor |
| --- | --- |
| `method_raw_answer` | `#### method_rewritten_answer` |
| `method_rewritten_answer` | `#### method_selected_answer` |
| `method_selected_answer` | `### Prompt` |
| `raw_alias_answer` | `#### canonical_answer` |
| `canonical_answer` | `#### rendered_answer` |
| `final_answer` | `#### final evidence ID 校验` |

The extractor requires a unique field node, the mapped next structural node, exact `\n\n` heading-to-payload and payload-to-successor delimiters, an ordered nonempty span, and a nonempty payload. It returns the original character slice between delimiters. It does not call `.strip()`, rewrite content, normalize Unicode/whitespace, fuzzy-match, inspect an answer sentence, branch on sample ID, or stop at an arbitrary Markdown heading.

Because the complete grammar also validates `Prompt -> 模型回答 -> raw_alias_answer`, selected-answer extraction cannot include the prompt, repeated model answer, or later audit sections.

## 8. FrozenSample reconstruction

V3 defines `FrozenSampleV3` and `_frozen_sample_v3`. It reuses only non-answer v1 helpers for exact scalar lines, JSON blocks, alias reconstruction, scope reconstruction, and alias-list fields.

`raw_answer` comes exclusively from the v3 structural extraction of `method_raw_answer`. The stored baseline `selected_answer` comes exclusively from the v3 structural extraction of `method_selected_answer`. All six structured answers are retained in both the v3 sample object and its stored metadata.

V3 does not call the inherited v1 identity gate, frozen-sample constructor, answer-block parser, or stored projection. Old parser output cannot enter the RC2 input or expected baseline.

## 9. Per-surface progress

V3 declares one deterministic `RC2_SURFACE_ORDER` covering:

- the six normalized JSON baseline surfaces;
- raw/selected answer and remaining baseline scalars;
- citation status;
- structured before/after checks;
- all trace checks;
- scope before/after;
- canonicalization eligibility/attempt/acceptance;
- raw selected-answer provenance.

Every sample is initialized with:

```text
completed_surfaces=[]
failed_surface=null
unstarted_surfaces=<full ordered surface list>
representation_normalizations={}
```

After a surface succeeds, it is immediately removed from `unstarted_surfaces` and appended to `completed_surfaces`. A completed JSON surface immediately stores its audit list, including an explicit empty list when applicable. A failing surface is removed from unstarted, recorded only as `failed_surface`, and never marked complete; all later surfaces remain unstarted.

A sample enters `completed_samples` only after the entire ordered RC2 surface contract succeeds. RC3 remains `started=false` until the seven-sample RC2 completion gate passes.

## 10. V2 comparison reuse

The six permitted JSON surfaces remain exactly:

```text
alias_surface_scan_json
claim_units_before_after_json
typed_support_before_after_json
relation_scope_before_after_json
boundary_risks_before_after_json
rc2_acceptance_contract_json
```

V3 dynamically reuses v2's recursive normalization and exact normalized comparator after the pre-import gate. Expected and observed values are normalized separately so every retained `container_representation` event can be labelled with `side=expected` or `side=observed`.

No normalization semantic changed: tuple becomes list only for these persisted JSON comparisons; list order/length, dictionary keys, scalar types/values, and unsupported-container failure remain strict. Answers and all non-JSON surfaces remain unnormalized exact comparisons.

## 11. RC3 contract preservation

V3 reuses the frozen v1 controller route for explicit RC2 and RC3 polarity versions. After all seven RC2 baselines complete, it reuses v1 `_assert_rc3_delta` and `_assert_protected` unchanged.

The RC3 started flag is set only after an explicit completed-sample order gate. RC3 completion is recorded per sample. No detector/controller, delta, protected invariant, acceptance, citation, production, or automatic-control contract was modified.

## 12. Atomic result writer

The only permanent future output target is:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md
```

The writer rejects a pre-existing result, writes one sibling temporary file, and publishes with `os.replace`. PASS and failed-closed paths use the same schema, including historical expected/observed hashes, approved/observed v3 hash, artifact/source identity, structure identity, operation counts, completed samples, every sample's RC2 surface progress, RC3 progress, first mismatch, and interpretation boundary.

This implementation stage did not invoke the writer and did not create the result.

## 13. Static inspection

Text-level inspection confirmed:

- top-level authority direct-import statements: none;
- dynamic v1/v2 imports occur only in `_load_authorities`, called after `_pre_import_gate` returns;
- pre-import checks cover the v3 self hash, four v1/v2 historical hashes, artifact hash/bytes, three production hashes, and v3 result absence;
- calls to inherited v1 answer-authority functions: none;
- all six answer fields appear in the allowed-successor map and are extracted in one sample-independent loop;
- the root title and all three metadata level-two headings are present in the exact document grammar;
- all out-of-fence level-one/level-two headings are compared as one complete ordered sequence, so unknown document headings cannot be ignored;
- sample selection uses only the seven exact `(2, sample_id)` signatures after the document gate and no longer selects every level-two heading;
- sample heading count is explicitly required to equal seven and sample order is checked exactly;
- the unchanged complete sample-internal heading grammar is compared exactly for every sample;
- answer payload extraction uses character slices and explicit separators, with no payload stripping or normalization;
- v2 normalization functions are used only for the six permitted JSON surfaces;
- `RC2_SURFACE_ORDER` places all JSON and strict checks in the historical order;
- RC2 sample completion occurs only after the surface-order completion assertions;
- RC3 started is assigned only after the seven-sample completion gate;
- v1 RC3 delta and protected-invariant helpers are reused unchanged;
- the sole permanent write path is the distinct v3 result;
- the result path was confirmed absent after implementation;
- no sample-ID or complete-answer-sentence parser exception exists;
- no Python/import/py_compile/test/harness/replay execution was used for inspection.

## 14. Execution counts

| Activity | Count |
| --- | ---: |
| Python/import/py_compile/test/harness execution | 0 |
| API/model/provider | 0 |
| retrieval | 0 |
| generation | 0 |
| dry-run | 0 |
| replay | 0 |
| v3 result writes | 0 |
| Git writes | 0 |

## 15. Future manual command

Recorded for a separately authorized single future execution only; not run in this stage:

```bash
cd /Users/cuihuafang/projects/LightRAG
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py \
  --approved-v3-sha256 8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c
```

## 16. V3 harness SHA256

```text
before=db7799eba78d9e9876454ddf48fd86b85eee4d032efb6c6a33c3f9bbe7087e59
after=8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c
```

## 17. Readiness

```text
ready_for_user_manual_single_bounded_RC3_existing_RC2_fresh_artifact_replay_v3_execution_only
```

This readiness is limited to the exact frozen harness and command above. It does not authorize modifying any file or running provider/retrieval/generation/dry-run work.
