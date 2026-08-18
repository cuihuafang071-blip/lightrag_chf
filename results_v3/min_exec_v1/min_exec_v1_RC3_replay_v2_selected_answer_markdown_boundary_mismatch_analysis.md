# RC3 replay v2 selected-answer Markdown boundary mismatch analysis

## 1. Stage

Stage: `RC3_replay_v2_selected_answer_markdown_boundary_mismatch_analysis_only`.

This is a read-only failure analysis of the already-recorded v2 replay result. This stage does not modify either replay harness, production code, the immutable artifact, any historical result, or the normalization implementation note. It does not execute Python, import a harness, run tests, invoke a provider, perform retrieval or generation, issue a dry-run, or run a replay.

The classification reached by static inspection is:

```text
Markdown answer-block structural boundary defect in the inherited v1 artifact parser
```

The mismatch is not evidence that RC2 content, citations, the controller, production sources, or the immutable artifact changed. It is also not an RC2 or RC3 semantic failure.

## 2. V2 execution facts

The preserved v2 result records:

- v2 historical identity gate: `pass`;
- immutable artifact/source identity gate: `pass`;
- immutable artifact SHA256: `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`;
- immutable artifact bytes: `972522`;
- parsed JSON blocks: `56` (`7 samples x 8 blocks`);
- API/provider/retrieval/generation/dry-run counts: all `0`;
- replay counter in that historical v2 result: `1`;
- completed RC2 samples: `0`;
- RC3 route: not started, because the harness requires all seven RC2 baselines to complete first;
- first mismatch: `P30_NEW_01.rc2_baseline.selected_answer`;
- status: `failed_closed`.

The observed value is only the correct controller-returned selected answer. The expected value begins with that same answer but also contains the later `### Prompt` section, its fenced prompt body, the later `### 模型回答` heading, and the repeated model answer. This is a legitimate fail-closed observation: the strict scalar comparison detected that the artifact-side expected value had been over-captured. No RC2 sample is recorded as complete because the first sample did not return successfully from its complete baseline assertion. The RC3 loop is structurally after the seven-sample RC2 loop and therefore was never entered.

The passing identity gates materially constrain the diagnosis. The historical v1 harness/result identities were unchanged; the artifact, its byte count, and the protected production source hashes were unchanged. The v2 harness also retained strict scalar answer comparison. The first differing surface is consequently the inherited artifact parsing result, not a changed provider output, controller decision, citation result, production route, or artifact identity.

## 3. First mismatch anatomy

Within `P30_NEW_01`, the relevant artifact sequence is:

~~~~text
#### method_selected_answer

<original selected answer>

### Prompt

```text
<prompt body>
```

### 模型回答

<the model answer repeated>

#### raw_alias_answer
~~~~

The outer fence above is schematic; the inner `text` fence is the actual prompt fence in the artifact.

The expected value is built by v1 `_stored_projection()`, which calls `_answer_block(stored["section"], "method_selected_answer")`. `_answer_block()` starts immediately after the unique `#### method_selected_answer` heading and captures lazily until its lookahead sees a newline followed by `#### `.

The first heading after the selected answer is only level three: `### Prompt`. It does not satisfy the lookahead. The parser therefore continues through:

1. the original selected answer;
2. `### Prompt`;
3. the prompt's fenced `text` body;
4. `### 模型回答`;
5. the model answer repeated under that heading.

The next level-four heading is `#### raw_alias_answer`. That is the first text that satisfies the current end condition, so it stops the capture immediately before that heading. This exactly explains the v2 result's overlong expected value.

The observed value is `decision.selected_answer` from the controller-side baseline projection. It contains only the selected answer. Its content matches the initial answer portion of expected. The mismatch is thus not a disagreement about the answer itself; it is a disagreement between a correctly bounded runtime scalar and an incorrectly bounded artifact extraction.

## 4. Current answer parser root cause

The inherited v1 parser is:

```python
rf"^#### {re.escape(heading)}\s*$\n\n(.*?)(?=\n#### )"
```

with `re.MULTILINE | re.DOTALL`. Static consequences:

- the start heading is required at line start and is escaped;
- `_one_match()` requires exactly one full regex match;
- the answer body is a non-greedy capture;
- the only end lookahead is exactly a newline followed by four hash characters and a space: `\n#### `;
- there is no end alternative for `\n### `, the next sample heading, or end-of-sample/end-of-input;
- after extraction, `.strip()` is applied and non-emptiness is checked.

Therefore, yes: the parser stops only at a later level-four heading matching `\n#### `. A level-three artifact section such as `### Prompt` is invisible to its end condition. The defect is not broad Markdown ambiguity in the observed answer; it is a specific mismatch between the parser's assumed successor level and the artifact's actual successor level.

The existing unique-match and non-empty checks are useful but insufficient. They establish a unique regex match and a non-empty captured string; they do not establish that the capture ended at an allowed successor section. A long over-capture can still be unique and non-empty.

## 5. Seven-sample heading structure audit

Static heading inspection covered all seven frozen samples in artifact order:

| Sample | Six-field successor signature |
| --- | --- |
| `P30_NEW_01` | `MR -> method_rewritten_answer`; `MW -> method_selected_answer`; `MS -> Prompt`; `RA -> canonical_answer`; `CA -> rendered_answer`; `FA -> final evidence ID 校验` |
| `QV3_006` | same |
| `P30_NEW_04` | same |
| `QV3_013` | same |
| `P30_NEW_03` | same |
| `QV3_019` | same |
| `P30_NEW_05` | same |

Legend and exact levels:

| Abbreviation / field | Field heading level | Immediate successor | Successor level |
| --- | ---: | --- | ---: |
| `MR`: `method_raw_answer` | 4 (`####`) | `method_rewritten_answer` | 4 (`####`) |
| `MW`: `method_rewritten_answer` | 4 (`####`) | `method_selected_answer` | 4 (`####`) |
| `MS`: `method_selected_answer` | 4 (`####`) | `Prompt` | 3 (`###`) |
| `RA`: `raw_alias_answer` | 4 (`####`) | `canonical_answer` | 4 (`####`) |
| `CA`: `canonical_answer` | 4 (`####`) | `rendered_answer` | 4 (`####`) |
| `FA`: `final_answer` | 4 (`####`) | `final evidence ID 校验` | 4 (`####`) |

Findings:

- All six audited answer field headings are consistently level four across all seven samples.
- Their immediate successor levels are not uniform: `method_selected_answer` is followed by level-three `### Prompt`, while the other five audited fields are followed by level-four headings.
- No audited answer field is at the end of a sample. Every field has a visible successor, and later audit sections remain after `final_answer`.
- In the current seven samples, no audited answer body contains a line-start `### ` or `#### ` heading of its own. That observed property must not become a general parsing assumption.
- An answer is Markdown text, and there is no parser-level invariant shared by all six surfaces that makes answer-internal level-three or level-four heading syntax impossible. The prompt for these particular model answers asks for no additional titles, but that is a content instruction rather than an artifact grammar proof, and it does not safely define every stored answer surface for future artifacts. A future parser must therefore not guess an answer boundary merely from “any Markdown heading”.

## 6. Affected answer fields

The current v1/v2 call sites use `_answer_block()` for only two fields:

| Field | Current harness use | Current artifact outcome |
| --- | --- | --- |
| `method_raw_answer` | Parsed into `FrozenSample.raw_answer` | Correctly bounded in these seven samples because the immediate successor is `#### method_rewritten_answer` |
| `method_selected_answer` | Parsed into stored baseline `selected_answer` | Incorrectly over-captured in all seven samples in principle because the immediate successor is `### Prompt`; execution stopped on the first sample |
| `method_rewritten_answer` | Not read by current `_answer_block()` call sites | No current replay mismatch surface; its current successor would satisfy the existing level-four stop |
| `raw_alias_answer` | Not read by current `_answer_block()` call sites | No current replay mismatch surface; its current successor would satisfy the existing level-four stop |
| `canonical_answer` | Not read by current `_answer_block()` call sites | No current replay mismatch surface; its current successor would satisfy the existing level-four stop |
| `final_answer` | Not read by current `_answer_block()` call sites | No current replay mismatch surface; its current successor would satisfy the existing level-four stop |

Thus the actually manifested defect affects `method_selected_answer`. `method_raw_answer` is exposed to the same parser design but happens to be safely delimited by the present artifact. The other four listed fields are structurally relevant to future parser coverage but are not current `_answer_block()` consumers. None should receive a field-specific content exception.

## 7. Parser design alternatives

| Future strategy | Mis-truncation risk for answer Markdown | Sample-ID independent | Covers all answer fields | Prevents swallowing later sections | Fail-closed on artifact structure drift |
| --- | --- | --- | --- | --- | --- |
| 1. Stop at any `###` or `####` heading | Highest risk: a legitimate answer-internal heading can silently truncate the answer | Yes | Mechanically yes | Yes for current `Prompt`/audit headings | Weak by itself: an unknown heading can be accepted as an end rather than reported as drift |
| 2. Stop at the next known artifact section heading from a field-specific successor allowlist | Low risk if the heading stream is validated and an unexpected intervening structural heading fails closed | Yes | Yes, with a complete field-to-allowed-successor contract | Yes | Strong: missing, duplicated, reordered, or unknown successor structure can be rejected |
| 3. Build a validated structural section index for the current sample, then locate each field between indexed nodes | Lowest risk when the index validates the complete sample grammar and distinguishes allowed structural nodes from body text | Yes | Yes | Yes, including `Prompt`, repeated model answer, and later audit blocks | Strongest: unknown, duplicate, missing, or reordered nodes can invalidate the sample before extraction |

Strategy 1 is not recommended. It is simple and sample-ID independent, but it treats Markdown syntax as structure without proving that the heading belongs to the artifact grammar. That can silently cut a legitimate answer and can turn unknown structure into an apparently successful extraction.

Strategy 2 is a safe bounded option. It should be based on field names and allowed artifact successor sections, never on `P30_NEW_01` or any other sample ID. To remain fail-closed, it must reject an unexpected structural heading before the allowed successor rather than skipping forward to a later whitelisted heading.

Strategy 3 provides the strongest overall structural contract. It can validate heading uniqueness, order, nesting, and allowed successor relationships once per sample, then extract every answer field through the same indexed grammar. It is least likely to misinterpret answer content when the structural index recognizes only the artifact's declared section nodes and rejects ambiguous or unknown structure.

The recommended future direction is a structured sample-section index governed by an explicit known-section/allowed-successor contract. A narrowly scoped known-successor whitelist is also acceptable if it enforces the same uniqueness, adjacency, and unknown-structure failure rules. The recommendation is deliberately not “stop at any heading”.

## 8. Recommended fail-closed parser contract

A future safe parser must satisfy all of the following:

1. The requested answer heading occurs exactly once in the current sample.
2. The extraction start is unique and is derived only from that validated heading.
3. The end boundary is the next allowed successor section in the validated artifact structure.
4. Boundary selection does not depend on sample ID.
5. Boundary selection does not inspect or guess from answer sentences, tokens, citations, or known answer text.
6. The extracted answer is non-empty.
7. The answer excludes all later `Prompt`, `模型回答`, retry, citation-validation, and audit sections.
8. A missing successor, duplicate heading, unexpected heading, reordered section, ambiguous heading-like structure, or end-of-sample where a successor is required immediately fails closed.
9. The parser preserves the original answer text exactly; it does not rewrite, normalize, deduplicate, fuzzy-match, or otherwise alter answer content. Format delimiters must be distinguished from answer content by the artifact grammar rather than by content stripping.
10. The same structural contract covers every supported answer field, with field-to-successor rules declared independently of sample IDs.

This contract intentionally does not include special handling for `P30_NEW_01`, `### Prompt`, or any complete answer sentence. `Prompt` may be one declared structural successor, but it must be treated through the general artifact section grammar.

## 9. Normalization-audit preservation issue

The v2 result contains:

```json
"representation_normalizations": {}
```

That empty outer dictionary does not prove that tuple-to-list normalization did not execute.

In `_assert_rc2_baseline_v2()`, a local `representation_normalizations` list accumulates audit entries while the six JSON baseline surfaces are normalized and compared. Only after all six JSON surfaces and all later scalar/citation/trace/scope checks pass does the function return that list. In `main()`, the outer dictionary entry is created only by the assignment:

```text
representation_normalizations[sample.sample_id] = _assert_rc2_baseline_v2(...)
```

The right-hand call must return before the outer assignment occurs. For `P30_NEW_01`, all six JSON comparisons completed and the strict scalar sequence reached `selected_answer` (after `raw_answer`), where it raised. The local audit list was therefore abandoned before it could be assigned to the outer dictionary. The resulting `{}` cannot distinguish “no normalization events occurred” from “normalization/audit work completed locally but was lost after a later assertion failed”.

Future design boundary, not implementation:

- persist the audit for each surface immediately after that surface completes successfully;
- retain already-completed surface audit records if a later scalar or surface fails;
- never mark an unstarted or incomplete surface as pass;
- report completed surfaces separately from the failed surface and from unstarted surfaces;
- associate each retained audit record with its exact sample and surface;
- keep the first mismatch authoritative and do not convert partial progress into sample completion.

For this failure, such reporting would show six completed JSON comparison surfaces, the later failed scalar surface `selected_answer`, and no completed RC2 sample. It must not claim that later scalar, citation, trace, scope, RC3, or other unvisited checks passed.

## 10. Historical v1/v2 preservation

The v1 and v2 harnesses and their results are historical evidence and must remain immutable. Their identities and failure facts should be frozen before any future work:

| Historical file | SHA256 | Preserved fact |
| --- | --- | --- |
| `validate_RC3_existing_RC2_fresh_artifact_replay.py` | `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6` | Original v1 harness; its result is the historical failed-closed JSON representation-comparison observation that motivated the separate v2 normalization harness |
| `min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md` | `459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9` | Original v1 failed-closed result; must not be rewritten or reinterpreted as a pass |
| `validate_RC3_existing_RC2_fresh_artifact_replay_v2.py` | `a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8` | Separate v2 harness; reused v1 parsing and changed only bounded comparison/report targeting behavior described by its implementation note |
| `min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md` | `d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1` | v2 `failed_closed` at `P30_NEW_01.rc2_baseline.selected_answer`; zero completed RC2 samples and RC3 not started |

Modifying v2 in place would erase the exact source environment that produced the second failed-closed observation and would break the historical source/result pairing. A future parser correction must therefore not alter v1 or v2, and it must not overwrite either result.

## 11. Minimal future modification scope

Future work should be limited to planning a new, independent v3 harness and result path. The proposed paths are:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md
```

The bounded future scope should be:

- freeze and verify the v1 and v2 harness/result identities before processing;
- replace only the inherited answer-block boundary mechanism in the new v3 harness with the validated section-structure contract;
- cover all declared answer fields without sample-specific or content-specific exceptions;
- preserve completed normalization audits at per-surface granularity;
- retain the existing immutable artifact/source identity gates, strict scalar comparisons, RC2-completion gate, RC3 route ordering, protected invariants, fail-closed reporting, and distinct atomic result target;
- leave production, controller behavior, citation logic, artifact content, v1/v2 files, and historical results unchanged.

This section defines a planning boundary only. It does not provide an implementation, create a v3 harness, authorize execution, or declare replay readiness.

## 12. Readiness decision

```text
ready_for_bounded_v3_answer_block_parser_fix_planning_only
```

The root cause and safe design boundary are sufficiently identified for bounded v3 planning. There is no implementation readiness or execution readiness in this stage.
