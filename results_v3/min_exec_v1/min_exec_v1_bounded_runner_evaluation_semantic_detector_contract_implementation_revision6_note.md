# min_exec_v1 bounded runner/evaluation semantic detector contract implementation revision6 note

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_only`.

This revision only fixes the blocking runner/evaluation outer sentence-boundary mismatch identified by static inspection. It does not modify taxonomy, citation/alias, prompt, retrieval, rerank, gate, protocol, minimal execution, evaluation code, knowledge sources, question TSVs, historical artifacts, rewrite, or canonicalization logic.

## 2. Files read/modified

Files read:

- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_static_inspection.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

Files modified:

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`

Evaluation modified: no.

## 3. Exact function changed

Runner:

- `detect_chinese_forbidden_semantic_risks(...)`

No other runner function was intentionally changed.

## 4. Outer sentence mismatch root cause

Static inspection found that runner and evaluation used different outer semantic sentence boundaries:

- runner split: `re.split(r"[。！？；\n]+", normalized)`
- evaluation split: `re.split(r"[。！？\n]+", normalized)`

Because runner treated `；` as an outer sentence boundary, it could split a true semicolon-separated positive A+B+C strategy/effect overreach into two separate runner candidates. Evaluation kept the same text as one outer semantic unit and then handled `；` as a local clause separator, allowing positive A domains to aggregate across positive clauses.

## 5. Runner sentence-boundary alignment

Runner `detect_chinese_forbidden_semantic_risks(...)` now uses the same outer sentence split shape as evaluation:

```text
re.split(r"[。！？\n]+", normalized)
```

This keeps semicolon-separated clauses inside one runner outer semantic candidate, aligning runner gate detection with evaluation's outer semantic boundary.

## 6. Semicolon clause/effect-continuation semantics preserved

The existing local clause/separator logic remains unchanged:

- `_split_local_clauses(...)` still splits on `；` and `;` for local A/B/C clause analysis.
- `_split_local_clauses_with_separators(...)` still preserves `；` and `;` as separators.
- `_separator_allows_effect_continuation(...)` still returns false for `；` and `;`.

Therefore revision5 remains protected: semicolon terminates borrowed effect continuation. The change only prevents semicolon from prematurely splitting the outer semantic unit before A/B/C can be evaluated.

## 7. Positive semicolon A aggregation reasoning

`建议调整投喂并清残；建议通过过滤以降低风险` should form integrated P1:

- first positive clause contributes feeding and residue_cleaning A domains through positive strategy/action provenance;
- second positive clause contributes filtering A domain plus positive B frame and same-clause bounded C effect;
- semicolon remains a local clause boundary, but both clauses are now in one outer runner semantic unit;
- A can aggregate across positive clauses, while C comes from the second clause's own positive provenance rather than borrowed continuation.

This closes the runner automatic gate miss identified by static inspection.

## 8. Negative/history semicolon example reasoning

`建议调整投喂并清残；历史效果显示过滤降低风险` should not form integrated P1:

- first clause may contribute positive feeding/residue A and B;
- semicolon terminates borrowed effect continuation;
- second clause has no own positive strategy/action provenance;
- second clause therefore cannot supply A or C through history/effect-only wording.

This preserves revision4 provenance and revision5 semicolon continuation termination.

## 9. Revision2–revision5 gains protected

Protected gains remain unchanged:

- revision2 question-framing exclusion and boundary/positive coexistence;
- revision2 contrast-boundary local negative scope;
- revision3 negative-strategy purpose/effect exclusion from A/C;
- revision4 positive strategy/action provenance requirement for A and C;
- revision5 direct-previous single-step continuation, including contrast and semicolon termination.

No A/B/C terms, action terms, negative phrase lists, sample-specific rules, or hardcoded sample IDs were added.

## 10. QV3_005/QV3_006/QV3_022 preservation

QV3_005:

- mixed-concession/staged feeding P0 logic remains unchanged.

QV3_006:

- true pH-to-feeding P0 logic remains unchanged.

QV3_022:

- general counted integrated management strategy/effect P1 remains preserved;
- semicolon-separated positive strategy/effect overreach now has runner/evaluation outer-boundary alignment when it appears as one semantic unit.

## 11. semantic_fail_count/gate unchanged

`v3_2_semantic_fail_count(...)` was not changed.

`build_v3_2_gate_status(...)` and the gate chain were not changed.

## 12. Evaluation modified: no

`evaluation_engine_v1.py` was read for boundary comparison only and was not modified.

## 13. Execution performed: no

No Python, import, py_compile, test, synthetic execution, dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed inspection, git diff inspection, and the bounded file edit above were performed.

## 14. QV3_014 adjacent evidence unresolved

QV3_014 adjacent evidence substitution remains unresolved and out of scope for this detector revision.

## 15. Readiness decision

`ready_for_bounded_runner_evaluation_semantic_detector_contract_revision6_actual_diff_review`
