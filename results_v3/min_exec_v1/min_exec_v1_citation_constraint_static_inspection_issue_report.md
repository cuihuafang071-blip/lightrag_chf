# min_exec_v1 Citation Constraint Static Inspection Issue Report

## 1. Current Stage and Scope

Current stage:

```text
citation_constraint_static_inspection_issue_report_only
```

Current readiness entering this stage:

```text
needs_citation_constraint_code_revision
```

This report statically inspects the already modified citation v1 implementation in:

- `run_evidence_constrained_path_tests_v3.py`
- `experimental_protocol_v1.py`

No code was modified in this inspection stage. No Python/import/compile/test, runner, dry-run, API call, stability run, manual scoring, baseline comparison, dataset expansion, or protected-data modification was performed.

This report does not validate citation constraint effectiveness. It only registers static implementation issues.

## 2. Boundary Compliance Review

Boundary-compliant:

- no code repair was performed;
- no execution was performed;
- no `.env`, API key, base URL, token, or secret was read or output;
- no knowledge source, question TSV, triples, reasoning paths, source tags, or topic tags were modified;
- no evaluation or taxonomy file was modified;
- no prompt-stacking, detector relaxation, stochastic retry, silent correction, nearest-match, or invalid-ID guessing is proposed as a fix.

The proper next step is a bounded static revision, not execution.

## 3. Issue-by-issue Static Findings

### Issue 1: retry provenance mutation

Classification:

```text
confirmed defect
```

Exact code location/function:

- file: `run_evidence_constrained_path_tests_v3.py`
- function: `run_records(...)`
- block: inside the per-sample loop after citation constraint evaluation and before result construction
- relevant statements:
  - `citation_retry_disabled_reason = ("disabled_for_local_alias_canonical_v1" if retry_on_invalid_ids else "not_requested")`
  - `retry_on_invalid_ids = False`
  - `id_retry_status = citation_retry_disabled_reason`

Finding:

The loop mutates the function argument / loop-scope variable `retry_on_invalid_ids` by assigning `False`. In a multi-sample run where the caller passes `retry_on_invalid_ids=True`, the first sample can record `citation_retry_disabled_reason=disabled_for_local_alias_canonical_v1`, but subsequent samples will see the mutated `retry_on_invalid_ids=False` and record `not_requested`.

Impact:

- retry provenance can differ between sample 1 and later samples within the same run;
- result-level `retry_on_invalid_ids` can no longer faithfully reflect the original call-level request;
- this affects artifact truthfulness, not model behavior, because alias v1 should disable legacy retry for all samples.

Required revision direction:

Use an immutable per-run value such as `requested_retry_on_invalid_ids = retry_on_invalid_ids` before the loop, and never mutate the input variable inside the loop.

### Issue 2: dry-run false citation failure

Classification:

```text
confirmed defect
```

Exact code location/function:

- file: `run_evidence_constrained_path_tests_v3.py`
- function: `run_records(...)`
- block: dry-run answer assignment followed by `evaluate_citation_constraint(..., require_citation=True)`
- relevant behavior:
  - dry-run uses `v3_4_dry_run_placeholder_answer(...)`;
  - placeholder contains no `[E#]` or `[P#]`;
  - citation check requires at least one valid alias;
  - status becomes `fail_no_valid_alias`;
  - gate status later becomes `fail_citation_constraint`.

Finding:

The dry-run placeholder is not a model answer and is not intended to demonstrate citation compliance. Treating it as a real answer causes false citation failure.

Impact:

- dry-run structural validation becomes polluted by answer-compliance failure;
- future dry-run artifacts would likely report `fail_no_valid_alias` even if prompt/alias construction is structurally correct;
- this can obscure whether alias-map construction and prompt rendering are valid.

Required boundary distinction:

- dry-run should validate structure/provenance/prompt construction;
- API-run should validate real answer citation compliance.

Revision constraint:

Do not add fake `[E1]` citation to the placeholder. Do not relax real API `fail_no_valid_alias`. Instead, dry-run should use a separate citation status such as structural-only/not-applicable while preserving API strictness.

### Issue 3: duplicate path policy / dangling `path_alias`

Classification:

```text
confirmed defect
```

Exact code location/function:

- file: `run_evidence_constrained_path_tests_v3.py`
- function: `build_citation_alias_map(...)`
- helper: inner `add_entry(...)`
- path alias block:
  - creates path alias;
  - calls `add_entry(...)`;
  - unconditionally executes `path_aliases.append((alias, path))`.

Finding:

`add_entry(...)` collapses duplicate canonical IDs generically. This means a duplicate path canonical ID can be silently collapsed rather than hard-failing, even though the implementation plan required duplicate path hard fail.

Additionally, `path_aliases.append((alias, path))` is executed even if the path entry was not actually inserted into `alias_map`. That can leave a path alias in `path_aliases` that does not exist in `alias_map`.

Impact:

- duplicate path policy violates the design contract;
- supporting triples can be assigned provenance with a dangling `path_alias`;
- artifact alias provenance can become internally inconsistent;
- path-supported triple metadata may point to an alias never exposed to the model.

Required revision direction:

Path aliases must only be appended after successful insertion. Duplicate path canonical IDs should hard-fail rather than collapse silently.

### Issue 4: malformed alias coverage

Classification:

```text
confirmed defect
```

Exact code location/function:

- file: `run_evidence_constrained_path_tests_v3.py`
- function: `detect_citation_aliases(...)`
- relevant patterns:
  - valid: `r"\[(?:E|P)[1-9]\d*\]"`
  - bracketed candidates: `r"\[[A-Z]+\d*\]"`
  - unbracketed: `r"(?<!\[)\b(?:E|P)[1-9]\d*\b(?!\])"`

Required contract examples:

- `[E0]`
- `[E01]`
- `[P]`
- `[X1]`
- `E1`
- `[E-1]`
- lowercase alias-like forms

Static coverage assessment:

| Form | Current handling | Issue |
|---|---|---|
| `[E0]` | detected as malformed | OK |
| `[E01]` | detected as malformed | OK |
| `[P]` | detected as malformed | OK |
| `[X1]` | detected as malformed | OK |
| `E1` | detected as malformed via unbracketed pattern | OK |
| `[E-1]` | not covered by bracketed candidate pattern | Defect |
| `[e1]` / `[p1]` | not covered because patterns are uppercase only | Defect or at least unregistered malformed alias-like output |

Impact:

- some malformed alias-like forms can escape citation-failure accounting;
- lowercase or hyphenated malformed aliases can be absent from both valid and malformed lists;
- this weakens the lexical contract.

Required revision direction:

Keep strict valid aliases uppercase `[E#]` / `[P#]`, but broaden malformed detection to catch lowercase and hyphenated bracketed alias-like forms.

### Issue 5: exact token canonical replacement

Classification:

```text
suspected risk
```

Exact code location/functions:

- file: `run_evidence_constrained_path_tests_v3.py`
- function: `render_canonical_answer(...)`
- function: `canonical_answer_for_legacy_audit(...)`
- relevant behavior: `rendered = rendered.replace(entry.alias, replacement)`

Finding:

Using `.replace(entry.alias, ...)` is exact substring replacement for bracketed aliases, and the bracketed form prevents common `[E1]` versus `[E10]` prefix collisions. However, it is not context-aware token replacement.

Risk examples:

- aliases inside nested malformed text such as `[[E1]]` will still be replaced;
- aliases inside code-like or quoted diagnostic text will still be replaced;
- canonical rendering can occur even when citation status is already hard-fail.

Impact:

- this is not a confirmed severe collision for `[E1]` / `[E10]`, because the closing bracket prevents that prefix replacement;
- it is still weaker than a regex-based exact alias-token replacement with failure-aware rendering control.

Required revision direction:

Use a regex over the valid alias token pattern and map only full alias tokens. Preserve raw output regardless. Consider suppressing or marking canonical rendering when citation hard-fails, while still preserving diagnostics.

### Issue 6: protocol metadata truthfulness

Classification:

```text
confirmed defect
```

Exact code location/function:

- file: `experimental_protocol_v1.py`
- constant: `INSTRUCTION_STYLE_BASELINE_V1`
- field: `core_prompt_content`
- current value: `owned by each existing runner and left unchanged`

Finding:

The evidence-constrained prompt citation surface was changed by alias v1. Therefore protocol metadata saying prompt content is "left unchanged" is no longer truthful for the modified evidence-constrained path.

Impact:

- protocol logs can misrepresent prompt/protocol state;
- later artifact review may incorrectly assume validation-layer-only changes;
- this is a provenance metadata defect, not a model behavior defect.

Allowed revision scope:

Update protocol/provenance metadata to represent citation constraint prompt changes. Do not modify structured/no-retrieval prompts to make the text true.

## 4. Exact Code Locations/functions

Primary affected code locations:

| Issue | File | Function/constant |
|---|---|---|
| retry provenance mutation | `run_evidence_constrained_path_tests_v3.py` | `run_records(...)` |
| dry-run false citation failure | `run_evidence_constrained_path_tests_v3.py` | `run_records(...)`, `evaluate_citation_constraint(...)` call |
| duplicate path / dangling alias | `run_evidence_constrained_path_tests_v3.py` | `build_citation_alias_map(...)`, inner `add_entry(...)` |
| malformed alias coverage | `run_evidence_constrained_path_tests_v3.py` | `detect_citation_aliases(...)` |
| canonical replacement risk | `run_evidence_constrained_path_tests_v3.py` | `render_canonical_answer(...)`, `canonical_answer_for_legacy_audit(...)` |
| stale protocol metadata | `experimental_protocol_v1.py` | `INSTRUCTION_STYLE_BASELINE_V1` |

## 5. Confirmed Defect vs Suspected Risk Classification

Confirmed defects:

1. retry provenance mutation;
2. dry-run false citation failure;
3. duplicate path policy / dangling `path_alias`;
4. malformed alias coverage gaps for `[E-1]` and lowercase alias-like forms;
5. protocol metadata truthfulness issue.

Suspected risks:

1. exact token canonical replacement is not context-aware;
2. validation-layer compatibility risk after moving answer citation surface to aliases.

## 6. Impact on Dry-run/API Readiness

Dry-run readiness:

```text
not ready
```

Reason: dry-run placeholder currently becomes `fail_no_valid_alias`, causing false citation failure and misleading `fail_citation_constraint` status.

API readiness:

```text
not ready
```

Reasons:

- duplicate path/dangling alias provenance can corrupt alias map semantics;
- retry provenance mutation can make multi-sample artifacts inconsistent;
- malformed alias coverage is incomplete;
- protocol metadata is stale;
- validation adapter risk remains unresolved.

No execution should occur until bounded static revision is completed and then inspected.

## 7. Protected Implementation Gains

The current implementation still contains important protected gains worth preserving:

- alias map is constructed after the final evidence-scope freeze point;
- alias map and `pre_answer_check` use the same frozen triples/paths;
- answer is preserved as `raw_alias_answer`;
- `answer = raw_alias_answer`;
- `canonical_answer` is deterministic rendering, not semantic rewrite;
- legacy invalid-ID retry is disabled under alias v1;
- direct global ID is treated as hard fail;
- existing `extract_evidence_ids`, `build_evidence_check`, and `invalid_used_ids` audit remain present;
- structured/no-retrieval paths were not modified;
- v3.2 gate, hard narrowing, primary evidence supplementation, and P30_NEW_05 filter remain in place before alias map construction.

The revision should preserve these gains while fixing the defects above.

## 8. Validation-layer Compatibility Risk

Classification:

```text
suspected risk requiring independent plan
```

Risk:

- `evaluation_engine_v1.py` still detects global IDs from `answer`;
- after alias v1, `answer=raw_alias_answer` contains `[E#]/[P#]`, not global `TV3/PV3` IDs;
- evidence scoring may incorrectly see no global evidence IDs;
- taxonomy also consumes `answer=raw_alias_answer`;
- existing validation layer output wiring still calls current evaluation/taxonomy functions.

Do not fix this by globally relaxing scoring or detector behavior.

Recommended later stage:

```text
citation_validation_adapter_plan_only
```

Purpose:

- define how evaluation reads `canonical_citations`, `citation_constraint_status`, and `canonical_answer`;
- keep semantic taxonomy separate;
- avoid using alias migration as a hidden score change.

## 9. Minimal Revision Surface Recommendation

Recommended bounded revision surface:

- `run_evidence_constrained_path_tests_v3.py`
  - preserve original `retry_on_invalid_ids` request provenance;
  - separate dry-run structural citation status from API answer citation compliance;
  - hard-fail duplicate paths instead of silent collapse;
  - only append `path_aliases` after successful path alias insertion;
  - broaden malformed alias detection;
  - improve canonical rendering to regex exact alias-token mapping.

- `experimental_protocol_v1.py`
  - update protocol/provenance metadata so it no longer claims prompt content is unchanged for evidence-constrained citation alias mode.

Do not modify:

- `evaluation_engine_v1.py`;
- `semantic_boundary_taxonomy.py`;
- structured/no-retrieval runners;
- knowledge/data files.

## 10. Stop Conditions

Stop revision if any proposed change would:

- re-enable stochastic retry under alias v1;
- add fake citations to dry-run placeholders;
- relax real API `fail_no_valid_alias`;
- introduce semantic nearest-match or silent correction;
- alter structured/no-retrieval behavior;
- relax semantic detectors;
- modify triples/reasoning paths/question TSVs;
- overwrite historical artifacts;
- convert citation rendering into semantic rewrite/canonicalization;
- remove existing `invalid_used_ids` global-ID audit;
- move alias map construction before final evidence-scope freeze.

## 11. Readiness Decision

```text
ready_for_bounded_citation_constraint_static_revision_only
```

This readiness authorizes only a future bounded static code revision stage if explicitly requested. It does not authorize execution, compile, tests, dry-run, API calls, stability, manual scoring, baseline comparison, or protected-data modification.

