# min_exec_v1 Bounded Citation Constraint Implementation Plan

## 1. Current Stage and Non-goals

Current stage:

```text
bounded_citation_constraint_implementation_plan_only
```

Current readiness:

```text
ready_for_bounded_citation_constraint_implementation_plan_only
```

This document is a bounded implementation plan for:

```text
citation_constraint_version = local_alias_canonical_v1
```

It does not modify code. It does not run a runner, API call, dry-run, stability run, manual scoring, baseline comparison, full hold, frozen set, or benchmark set. It does not modify question TSVs, triples, reasoning paths, source tags, topic tags, or historical result artifacts.

Non-goals:

- no direct QV3_022 patch;
- no prompt stacking as the default fix;
- no semantic detector relaxation;
- no stochastic retry design;
- no silent correction, nearest-match, or guessed invalid-ID replacement;
- no claim that hold7 passed, v3.2/v3.4 is stable, baseline is complete, or the method is superior.

## 2. Exact Current Call-flow Relevant to Citation Handling

Current evidence-constrained call-flow in `run_evidence_constrained_path_tests_v3.py`:

1. `run_evidence_constrained(...)` selects the minimal-execution dataset input and calls `run_records(...)`.
2. `run_records(...)` builds retrieval text from all triples and paths.
3. For each record:
   - construct query from visible fields;
   - compute `topic_hints`;
   - detect `v3_2_gate_context`;
   - call `retrieve_with_topic_rerank(...)` for triples and paths;
   - optionally apply `apply_evidence_traceability_gate(...)`;
   - apply `apply_v3_2_target_gate(...)` when gate context exists;
   - apply `apply_min_rerank_score(...)`;
   - apply `apply_v3_2_hard_narrowing(...)`;
   - call `supplement_primary_supporting_triples(...)`;
   - apply `apply_p30_new_05_minimal_fix_filter(...)` to triples and paths;
   - compute `direct_prompt_evidence_ids`;
   - compute `blocked_ids_present_in_prompt`;
   - call `build_evidence_check(..., answer="")` to create `pre_answer_check`;
   - select v3.4 or bounded skeleton audit;
   - call `build_prompt(...)`;
   - call `llm_complete(...)` unless dry-run;
   - call `build_evidence_check(..., answer=initial_answer)` to produce `initial_evidence_check`;
   - optionally run invalid-ID retry when enabled;
   - set `answer = final_answer` and `evidence_check = final_evidence_check`;
   - run semantic/gate checks;
   - optionally run canonicalization audit paths;
   - create `EvidenceQuestionResult`.

Current citation handling:

- global IDs are exposed in `build_allowed_ids_text(evidence_check)`;
- global IDs are exposed in `format_triples(triples)`;
- global IDs are exposed in `format_paths(paths)`;
- generated answer is scanned by `extract_evidence_ids(...)`;
- invalid global IDs become `EvidenceIdCheck.invalid_used_ids`;
- this is post-hoc audit, not generation citation constraint.

## 3. Exact Final Evidence-scope Freeze Point

The final evidence scope for `local_alias_canonical_v1` must be frozen after all retrieval/gating/narrowing/protection changes are complete and before any prompt is built.

Exact freeze point in future implementation:

```text
after:
  apply_min_rerank_score(...)
  apply_v3_2_hard_narrowing(...)
  supplement_primary_supporting_triples(...)
  apply_p30_new_05_minimal_fix_filter(...)

before:
  build_evidence_check(..., answer="")
  select_v3_4_conservative_skeleton_template(...)
  select_bounded_skeleton_template(...)
  build_prompt(...)
```

Frozen scope objects:

```text
frozen_retrieved_triples = retrieved_triples
frozen_retrieved_paths = retrieved_paths
```

Required invariant:

```text
alias_map and allowed evidence scope must be constructed from the same frozen_retrieved_triples and frozen_retrieved_paths.
```

No alias may be added after prompt construction. No canonical ID may be introduced during answer parsing except through exact alias-map lookup.

## 4. Function-level Implementation Map

Future code modification should be limited to the evidence-constrained path and protocol metadata.

| Area | Existing function/class | Planned change |
|---|---|---|
| result dataclasses | `EvidenceQuestionResult` | Add citation constraint fields. |
| evidence ID check | `EvidenceIdCheck`, `build_evidence_check(...)` | Retain unchanged for global-ID compatibility; optionally add wrapper use after alias canonicalization. |
| alias map construction | new helper | Build deterministic alias map from frozen scope. |
| prompt formatting | `build_prompt(...)` | Add optional alias-map parameter and render alias-only evidence contract. |
| triple/path formatting | imported `format_triples`, `format_paths` currently global-ID based | Add local alias rendering helpers in evidence runner; do not modify structured runner formatting. |
| answer detection | new helper | Detect valid aliases, malformed aliases, and direct global IDs. |
| canonical rendering | new helper | Deterministically replace exact aliases with canonical IDs or alias+canonical labels. |
| status policy | new helper | Compute `citation_constraint_status` by precedence. |
| protocol logging | `experimental_protocol_v1.result_to_protocol_record(...)` | Include new fields when present, using `getattr` to remain backward compatible. |
| minimal summary | `minimal_execution_v1.run_all(...)`, `run_cell(...)` | Later record version only; no path behavior change. |

## 5. Proposed Helper Functions and Signatures

Future helper dataclasses:

```python
@dataclass(frozen=True)
class CitationAliasEntry:
    alias_key: str
    alias: str
    evidence_type: str
    canonical_id: str
    source_id: str
    retrieval_rank: int
    retrieval_origin: str
    path_alias: str
    path_id: str
    supporting_triple_order: int | None
    visible_to_model: bool

@dataclass(frozen=True)
class CitationAliasMap:
    citation_constraint_version: str
    sample_id: str
    aliases: dict[str, CitationAliasEntry]
    canonical_id_to_alias: dict[str, str]

@dataclass(frozen=True)
class CitationConstraintCheck:
    citation_constraint_version: str
    detected_aliases: list[str]
    valid_aliases: list[str]
    invalid_aliases: list[str]
    malformed_aliases: list[str]
    direct_global_ids_detected: list[str]
    canonical_citations: list[str]
    citation_constraint_status: str
    blocking: bool
    failure_reasons: list[str]
```

Future helper signatures:

```python
def build_citation_alias_map(
    *,
    record: QuestionRecord,
    all_triples: list[Triple],
    retrieved_triples: list[RetrievedItem],
    retrieved_paths: list[RetrievedItem],
    evidence_check: EvidenceIdCheck,
) -> CitationAliasMap:
    ...

def format_triples_with_aliases(
    triples: list[RetrievedItem],
    alias_map: CitationAliasMap,
) -> str:
    ...

def format_paths_with_aliases(
    paths: list[RetrievedItem],
    alias_map: CitationAliasMap,
) -> str:
    ...

def build_alias_allowed_text(alias_map: CitationAliasMap) -> str:
    ...

def detect_citation_aliases(answer: str) -> tuple[list[str], list[str]]:
    ...

def detect_direct_global_ids(answer: str) -> list[str]:
    ...

def evaluate_citation_constraint(
    *,
    raw_alias_answer: str,
    alias_map: CitationAliasMap,
    evidence_check: EvidenceIdCheck,
    require_citation: bool = True,
) -> CitationConstraintCheck:
    ...

def render_canonical_answer(
    *,
    raw_alias_answer: str,
    alias_map: CitationAliasMap,
    render_mode: str = "alias_plus_canonical",
) -> str:
    ...
```

No helper may perform semantic nearest-match or guess a canonical ID.

## 6. Alias-map Construction Algorithm

Input:

- `record`;
- `all_triples`;
- frozen `retrieved_triples`;
- frozen `retrieved_paths`;
- `pre_answer_check` built from the same frozen scope.

Algorithm:

1. initialize an empty ordered alias list;
2. build `triple_by_id = build_triple_index(all_triples)`;
3. assign triple aliases:
   - iterate frozen `retrieved_triples` in list order;
   - for each `Triple`, assign the next `[E#]`;
   - set `retrieval_origin="retrieved_triple"`;
   - skip duplicate canonical triple IDs by reusing the existing alias;
4. assign path aliases:
   - iterate frozen `retrieved_paths` in list order;
   - for each `ReasoningPath`, assign the next `[P#]`;
   - set `retrieval_origin="retrieved_path"`;
   - store path supporting aliases after step 5;
5. assign aliases for path-supported triples:
   - for each path in frozen path order;
   - parse `_supporting_triple_ids(path)`;
   - for each supporting triple ID in path order:
     - if it already has an `[E#]`, reuse it;
     - else if it is in `pre_answer_check.allowed_triple_ids`, assign the next `[E#]`;
     - source metadata comes from `triple_by_id`;
     - set `retrieval_origin="path_supporting_triple"`;
     - record `path_alias`, `path_id`, and supporting order;
6. build `canonical_id_to_alias` from all entries;
7. validate:
   - no duplicate alias keys;
   - no alias key maps to multiple canonical IDs;
   - no canonical ID maps to multiple aliases unless duplicate collapse is explicitly documented before prompt construction;
   - every alias canonical ID is present in `pre_answer_check.allowed_triple_ids` or `pre_answer_check.allowed_path_ids`;
8. fail construction on collision rather than continuing.

Source IDs:

- source IDs are retained in alias map metadata;
- source IDs are not model-facing citation aliases in v1.

## 7. Deterministic Ordering and Duplicate Policy

Ordering:

```text
E aliases:
  first: frozen retrieved_triples order
  second: path-supported triples, by frozen retrieved_paths order then supporting_triple_ids order

P aliases:
  frozen retrieved_paths order
```

Tie-breakers:

- avoid tie-breakers by using list order from final retrieval outputs;
- if an unexpected duplicate-order ambiguity occurs, use canonical ID lexical order only inside the diagnostic construction path and record it.

Duplicate policy:

- same canonical triple appearing directly and through a path: reuse the first `[E#]`;
- same path appearing twice: construction hard fail unless duplicate was removed before frozen scope;
- duplicate alias key: hard fail;
- alias-map collision: hard fail;
- two aliases for the same canonical ID: hard fail in v1, except when duplicate collapse reuses one alias.

## 8. Prompt Rendering Changes

`build_prompt(...)` should receive an optional `citation_alias_map` in future implementation.

Current prompt sections to replace:

- `可用证据编号清单: {build_allowed_ids_text(evidence_check)}`;
- global-ID citation requirements;
- `format_triples(triples)`;
- `format_paths(paths)`.

Future prompt contract:

```text
可引用证据 alias 清单:
- triple evidence aliases: [E1], [E2], ...
- reasoning path aliases: [P1], [P2], ...

严格要求:
1. 最终回答只能引用本题 alias 清单中的 [E#] 或 [P#]。
2. 不得直接输出 TV3/PV3/KV3/T/P/K 等全局证据编号。
3. 不得改写 alias，不得组合 alias，不得自造 alias。
4. 若没有可引用 alias 支持某个结论，应写当前结构化证据不足。
5. 使用证据编号小节必须列出实际使用的 alias。
```

Future evidence sections:

- triples rendered by `format_triples_with_aliases(...)`;
- paths rendered by `format_paths_with_aliases(...)`;
- path section should show `supporting_evidence_aliases`, not global supporting IDs.

The prompt may still include evidence text, verification status, support type, topic, missing edges, and rerank diagnostics, but not raw global IDs as citable text.

## 9. Prompt-visible Global-ID Leakage Policy

Policy:

```text
runner-generated TV3/PV3/KV3 metadata must not be exposed in the alias-contract prompt citation surface.
```

Do not blindly edit original `evidence_text`, `verification_note`, or path prose. Instead:

1. run a leakage diagnostic during prompt construction;
2. detect any global-ID-like token in model-visible evidence text;
3. record `prompt_global_id_leakage_detected`;
4. hard fail the alias-contract prompt construction if runner-generated metadata leakage is detected outside approved hidden/internal fields;
5. for original evidence text containing global-ID-like tokens, record diagnostic and require review before deciding whether to mask in a later bounded plan.

V1 recommendation:

- remove global IDs from structural labels and allowed lists;
- do not mutate raw evidence text silently;
- if raw evidence text itself contains global-ID-like tokens, block alias-contract execution until leakage handling is explicitly planned.

## 10. Output/result Field Additions

Future additions to `EvidenceQuestionResult`:

```python
citation_constraint_version: str
alias_map: CitationAliasMap
raw_alias_answer: str
detected_aliases: list[str]
valid_aliases: list[str]
invalid_aliases: list[str]
malformed_aliases: list[str]
direct_global_ids_detected: list[str]
canonical_citations: list[str]
canonical_answer: str
rendered_answer: str
citation_constraint_status: str
citation_constraint_blocking: bool
citation_constraint_failure_reasons: list[str]
prompt_global_id_leakage_detected: bool
prompt_global_id_leakage_terms: list[str]
```

Field semantics:

- `raw_alias_answer`: exact model output, never overwritten;
- `canonical_answer`: deterministic exact replacement only;
- `rendered_answer`: presentation rendering only, not rewrite/canonicalization;
- `answer`: in v1 should remain raw output or be explicitly documented; do not silently switch it to a rewritten answer without protocol decision.

Recommended v1:

```text
answer = raw_alias_answer
canonical_answer/rendered_answer are additional fields.
```

This preserves compatibility with existing semantic risk detection while adding citation-specific artifacts.

## 11. Protocol/provenance Field Additions

Future changes in `experimental_protocol_v1.py`:

Add optional fields to each record via `getattr`:

```text
citation_constraint_version
alias_map
raw_alias_answer
detected_aliases
valid_aliases
invalid_aliases
malformed_aliases
direct_global_ids_detected
canonical_citations
canonical_answer
rendered_answer
citation_constraint_status
citation_constraint_blocking
citation_constraint_failure_reasons
prompt_global_id_leakage_detected
prompt_global_id_leakage_terms
```

Update `OUTPUT_SCHEMA_V1` or add a schema extension:

```text
OUTPUT_SCHEMA_V1 + citation_constraint_fields
```

Future changes in `minimal_execution_v1.py`:

- record `citation_constraint_version = local_alias_canonical_v1` in summary/manifest only after implementation exists;
- do not alter no-retrieval or structured-path behavior.

## 12. Direct-global-ID and Alias Detector Logic

Alias detector:

```text
valid alias lexical form:
  [E1], [E2], ...
  [P1], [P2], ...

malformed examples:
  [E0]
  [E01]
  [P]
  [X1]
  E1 without brackets
  [E-1]
```

Detector rules:

- normalize answer with NFKC before scanning;
- detect bracketed aliases with a strict regex;
- classify bracketed nonconforming citation-like tokens as malformed;
- exact-lookup aliases against `alias_map.aliases`;
- unknown but well-formed alias is `invalid_alias`;
- direct global IDs are detected with existing `extract_evidence_ids(...)` or a wrapper around it.

Direct global ID policy:

```text
Any direct TV3/PV3/KV3/T/P/K global ID emitted by the model under alias contract is hard fail.
```

The global-ID detector is retained; it becomes both compatibility audit and direct-global-ID violation detector.

## 13. Deterministic Canonical Rendering Logic

`render_canonical_answer(...)` must be deterministic exact replacement only.

Allowed render modes:

| Mode | Example |
|---|---|
| `alias_only` | `[E1]` |
| `canonical_only` | `TV3_009` |
| `alias_plus_canonical` | `[E1]{TV3_009}` |

Recommended audit rendering:

```text
alias_plus_canonical
```

Rules:

- replace only exact alias tokens found in `alias_map`;
- preserve all surrounding text;
- do not rewrite sentences;
- do not remove risky wording;
- do not infer missing citations;
- do not map unknown/malformed aliases;
- if a mapping error occurs, preserve raw output and hard fail.

`rendered_answer` must not become a constrained rewrite or semantic canonicalization layer.

## 14. Failure Precedence/status Rules

Failure precedence from highest to lowest:

1. `fail_alias_map_construction`
2. `fail_prompt_global_id_leakage`
3. `fail_duplicate_alias_key`
4. `fail_mapping_collision`
5. `fail_direct_global_id`
6. `fail_malformed_alias`
7. `fail_unknown_alias`
8. `fail_alias_not_in_current_map`
9. `fail_mapping_failure`
10. `fail_no_valid_alias`
11. `pass`

Blocking policy:

- every failure status above is blocking for clean evidence-constrained success;
- no stochastic retry is part of v1;
- raw artifact preservation is mandatory.

If multiple failures occur, preserve all failure reasons but report the highest-precedence status as `citation_constraint_status`.

## 15. No-citation Policy

V1 no-citation policy:

```text
An evidence-constrained answer with no valid alias citation is blocking.
```

Status:

```text
fail_no_valid_alias
```

Rationale:

- evidence-constrained path is specifically evaluated for traceable evidence use;
- allowing no-citation answers would preserve ambiguity and weaken the method's core claim;
- this avoids a runtime "depending on task" judgment in v1.

Allowed non-citation text:

- the answer may include statements such as "current structured evidence is insufficient", but the answer must still cite at least one alias supporting the insufficiency/boundary claim if evidence was provided in the prompt.

If a future task genuinely requires zero citations, that must be a separate protocol version, not a runtime exception in `local_alias_canonical_v1`.

## 16. Existing `invalid_used_ids` Compatibility

Existing behavior to retain:

- `extract_evidence_ids(...)`;
- `build_evidence_check(...)`;
- `EvidenceIdCheck.invalid_used_ids`;
- malformed/global-ID detection in existing audit outputs;
- hard blocking interpretation of invalid global IDs.

Future compatibility flow:

1. evaluate alias constraint on `raw_alias_answer`;
2. if direct global IDs are found, set citation hard fail;
3. map valid aliases to canonical IDs;
4. check `canonical_citations` against `pre_answer_check.allowed_*`;
5. optionally run `build_evidence_check(...)` on `canonical_answer` for backward-compatible `answer_used_ids` / `invalid_used_ids`;
6. preserve `invalid_used_ids` semantics as global canonical audit, not as the primary model-facing citation check.

Important:

```text
invalid_used_ids must not be removed or replaced by alias-only fields.
```

## 17. Static Inspection Checklist

Before any execution in a later stage, static review must verify:

- alias map is built only after final evidence-scope freeze;
- alias map and `pre_answer_check` use the same frozen triples/paths;
- no set/dict iteration determines alias order;
- duplicate aliases hard fail;
- duplicate canonical IDs are collapsed deterministically;
- prompt no longer exposes global IDs in citation surface;
- raw evidence text leakage diagnostic exists;
- direct global IDs in model output hard fail;
- unknown/malformed aliases hard fail;
- no stochastic retry path was added;
- no semantic detector relaxation was added;
- no no-retrieval or structured-path code was modified;
- raw answer is preserved;
- canonical rendering is exact token replacement only;
- rendered answer is not a rewrite layer;
- `invalid_used_ids` audit remains available;
- protocol record includes citation version and alias-map fields;
- summary/manifest records citation version only when implemented;
- P30_NEW_04 and P30_NEW_05 gate logic remains before alias-map construction;
- v3.4 skeleton selection remains after scope freeze and before prompt rendering.

## 18. Protected Regression Invariants

The future implementation must protect:

1. hold7 second-pass evidence-control gains: do not remove v3.2 gate, hard narrowing, or primary evidence supplementation.
2. `P30_NEW_04` primary evidence behavior: alias map must be built after the same final scope that enforces primary evidence availability.
3. `P30_NEW_05` conflict guard: alias map must be built after `apply_p30_new_05_minimal_fix_filter(...)`, not before.
4. malformed ID detection: existing global-ID and malformed-like detection remains active.
5. `invalid_used_ids` audit: keep backward-compatible evidence check.
6. structured-path isolation: do not change `run_structured_path_tests_v3.py`.
7. no-retrieval isolation: do not change `run_no_retrieval_tests_v3.py`.
8. semantic-boundary separation: do not fold actionization fixes into citation patch.
9. raw artifact preservation: do not overwrite raw model output with canonical/rendered answer.

## 19. Exact Files Proposed for Later Modification

Proposed later code files:

| File | Modification status | Scope |
|---|---|---|
| `run_evidence_constrained_path_tests_v3.py` | must modify | Add citation dataclasses, alias map construction, alias prompt rendering, alias/global detectors, canonical rendering, result fields. |
| `experimental_protocol_v1.py` | must modify | Add optional citation fields to protocol record/schema. |
| `minimal_execution_v1.py` | optional/recommended | Record citation constraint version in future run/cell summary or manifest. |
| `evaluation_engine_v1.py` | optional later | Read citation status after implementation; avoid scoring changes in first code patch unless explicitly planned. |
| `semantic_boundary_taxonomy.py` | no initial modification | Keep semantic boundary separate; later may ignore alias tokens if needed. |

Files explicitly not proposed for citation v1 modification:

- `run_no_retrieval_tests_v3.py`;
- `run_structured_path_tests_v3.py`;
- question TSV files;
- triples TSV files;
- reasoning path files;
- historical result artifacts.

## 20. Implementation Stop Conditions

Future implementation must stop if any of these are true:

- alias map cannot be constructed from frozen scope only;
- alias map requires semantic guessing or nearest-match;
- global IDs must remain model-visible as citation choices;
- raw evidence text contains global-ID-like leakage and no diagnostic policy is available;
- a design requires stochastic retry to pass;
- implementation requires changing no-retrieval or structured-path behavior;
- implementation requires modifying triples/reasoning paths/question TSVs;
- implementation would overwrite historical artifacts;
- implementation would relax semantic detector or convert citation patch into semantic rewrite;
- no-citation policy cannot be enforced uniformly;
- `invalid_used_ids` compatibility would be lost;
- P30_NEW_04 primary evidence or P30_NEW_05 conflict guard would move after alias-map construction.

## 21. Readiness Decision

Readiness:

```text
ready_for_bounded_citation_constraint_code_modification_only
```

This readiness authorizes only a future bounded code-modification stage if explicitly requested. It does not authorize execution, API calls, dry-runs, stability, manual scoring, baseline comparison, dataset expansion, or protected-data modification.

