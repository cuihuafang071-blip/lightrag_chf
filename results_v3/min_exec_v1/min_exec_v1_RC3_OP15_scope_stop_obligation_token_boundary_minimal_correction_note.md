# RC3 OP15 scope-stop obligation-token-boundary minimal correction note

## 1. Stage

Stage: `RC3_OP15_scope_stop_obligation_token_boundary_minimal_correction_only`.

## 2. Root cause

The RC3 no-API run first stopped at `C:OP15`. `_RC3_SCOPE_STOP` contained a bare `应` alternative, so the character inside `应激` matched the obligation stop branch and produced `scope_stop_marker_present`.

## 3. Exact pattern before

The relevant alternatives were:

```python
r"(?:但|然而|不过|仍|却|虽然|尽管|即使|建议|推荐|应当|应|需要|需|必须|请|"
```

The unbounded `应` alternative was the sole corrected token.

## 4. Exact minimal pattern after

The bare alternative is replaced by a bounded explicit-obligation token family:

```python
r"(?:但|然而|不过|仍|却|虽然|尽管|即使|建议|推荐|应当|"
r"应(?:由|予|先|立即|进行|检查|控制|调整|恢复|停止|暂停|执行|安排)|需要|需|必须|请|"
```

This retains explicit obligation forms such as `应由`、`应予`、`应先`、`应立即`、`应进行`、`应检查`、`应控制`、`应调整`、`应恢复`、`应停止`、`应暂停`、`应执行` and `应安排`, while eliminating a no-context single-character match.

## 5. False-positive words protected

`应激` no longer satisfies the obligation branch because the following character is not in the bounded obligation suffix set. The same token-boundary property prevents internal-character matches in `适应`、`响应` and `反应`.

## 6. Genuine obligation forms preserved

`应当` remains an explicit alternative. The compact `应(?:...)` branch preserves the listed obligation structures, including `应恢复投喂` and `应由养殖者执行`.

## 7. Other semantic patterns unchanged

No other `_RC3_SCOPE_STOP` marker was changed. Missing markers, connectors, evidence-object checks, action and management patterns, classifier ordering, audit structures, version routing, and RC1/RC2 branches were not changed.

## 8. Files modified

- Modified: `semantic_boundary_taxonomy.py`.
- Created: this correction note.

`results_v3/min_exec_v1/validate_RC3_occurrence_polarity_contract.py`, `evidence_constrained_explanation_controller_v1.py`, and `run_evidence_constrained_path_tests_v3.py` were not modified in this stage. Harness and expected values were preserved.

## 9. Execution performed

No Python import, harness, test, dry-run, replay, API, retrieval, or other validation execution was performed. Static inspection was text-level only.

## 10. File identities

| File | SHA256 before | SHA256 after |
| --- | --- | --- |
| `semantic_boundary_taxonomy.py` | `5eb5890a1d5a939a77bdeaf4c9a91218c87bf1c0a51983e944a88a00bd0967d8` | `84715f8e4e728d9a47aded3f322fcbfdee8634c39e13926b5de907cc30af94e0` |
| `validate_RC3_occurrence_polarity_contract.py` | `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a` | `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a` |

## 11. First mismatch

The pre-correction first mismatch remains `C:OP15`, observed as `activated=false` with `reason=scope_stop_marker_present`. This correction does not claim validation success and did not execute OP15.

## 12. Readiness decision

`ready_for_one_RC3_no_API_contract_validation_rerun_after_OP15_correction_only`
