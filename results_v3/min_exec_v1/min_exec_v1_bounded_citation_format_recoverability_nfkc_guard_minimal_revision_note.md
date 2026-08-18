# 1 current stage

`bounded_citation_format_recoverability_nfkc_guard_minimal_revision_and_resumed_validation`

# 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_citation_format_recoverability_nfkc_guard_failure_analysis.md`
- residual fix base plan and approved revision
- residual implementation note, actual diff review, and failed validation result
- current `run_evidence_constrained_path_tests_v3.py`
- current `evaluation_engine_v1.py`

# 3 files modified

Code:

- `run_evidence_constrained_path_tests_v3.py`

Created:

- `results_v3/min_exec_v1/min_exec_v1_bounded_citation_format_recoverability_nfkc_guard_minimal_revision_note.md`

# 4 exact function changed

Only:

`build_citation_format_recoverability_audit(...)`

No adjacent helper was required.

# 5 raw scanner revision

The helper now:

1. defines `raw = raw_alias_answer or ""`;
2. runs `CITATION_BARE_ALIAS_PATTERN.finditer(raw)`;
3. obtains candidate token contents and half-open spans only from raw matches;
4. uses each exact raw token to form `[token]` for alias-map membership.

C2 no longer scans an NFKC surface.

When the raw scanner finds no candidate but the unchanged raw validator reports
a malformed token after its own normalization, C2 now fails closed with no
recoverable surface. This prevents full-width `Ｅ１`/`ｅ１` from being
normalization-discovered or recovered by C2.

# 6 raw output-base revision

The recovered surface now starts from `raw`.

Eligible edits remain right-to-left and replace only the exact raw token span
with the same token surrounded by `[` and `]`. Characters outside those raw
spans remain unchanged.

# 7 removed broad authority

Removed from C2:

- answer-wide `normalized != raw_alias_answer` blocking authority;
- normalized candidate-span authority;
- normalized recovered-output base.

No normalization-based token discovery remains in the C2 helper.

# 8 fail-closed behavior retained

Unchanged:

- uppercase `E/P` eligibility;
- lowercase blocking;
- exact alias-map membership;
- allowed evidence-scope check;
- alias-map construction failure;
- prompt leakage failure;
- direct-global failure;
- invalid/unknown alias failure;
- unhandled malformed failure;
- non-format failure;
- all-or-nothing behavior;
- right-to-left edit ordering.

# 9 authority untouched

Untouched:

- `detect_citation_aliases(...)`;
- its existing NFKC behavior;
- `evaluate_citation_constraint(...)`;
- `CITATION_BARE_ALIAS_PATTERN`;
- raw citation fields and raw citation blocking;
- gate construction;
- semantic fail count;
- manual readiness;
- canonical citation authority.

# 10 unrelated scope untouched

No evaluation code, A1, A2, A3, A4, actionization, certainty, prompt, source,
question, knowledge, taxonomy, penalty, or QV3_022 ownership code was changed.

# 11 execution performed

No validation, Python import, replay, API, retrieval, dry-run, runner main,
hold7, manual scoring, baseline, or stability execution was performed while
making this revision.

# 12 actual diff gate

Result: `PASS`

- This stage modified only `run_evidence_constrained_path_tests_v3.py`.
- The code change is confined to
  `build_citation_format_recoverability_audit(...)`.
- `evaluation_engine_v1.py` was not modified by this stage.
- The validator and raw regex remain unchanged.
- Raw citation/gate/count/manual-readiness authority remains unchanged.
- A1/A2/A3 code was not changed.
- C2 candidate scanning and edit spans are raw-surface based.
- C2 recovered output starts from raw text.
- No normalized candidate scanner or normalized output base remains in C2.

The repository has pre-existing cumulative runner changes and an untracked
evaluation file, so git cannot attribute the entire worktree diff to this
stage. The exact stage patch and current-source inspection establish the scope
above.

# 13 post-gate readiness

`ready_for_resumed_ncf_validation`

This note records implementation and diff-gate status only. Subsequent
validation outcomes are recorded separately.
