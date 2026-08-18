# RC3 OP16 post-literal obligation-scope minimal correction note

## 1. Stage

Stage: `RC3_OP16_post_literal_obligation_scope_minimal_correction_only`.

## 2. Root cause

The prior RC3 no-API run stopped at `C:OP16`. The helper checked `_RC3_SCOPE_STOP` only from the explicit absence predicate through the action literal, so a same-sentence post-literal obligation/new-agent sequence (`应由养殖者执行`) was outside the checked range. The occurrence therefore activated as `coordinated_missing_edge_continuation`.

## 3. Previous scope range

```python
text[predicate_start:end]
```

`end` is the action literal end offset.

## 4. Corrected scope range

```python
text[predicate_start:sentence_end]
```

The existing `_RC3_SCOPE_STOP` call and refusal reason remain unchanged.

## 5. Same-sentence boundary guarantee

`sentence_end` is the helper's existing occurrence sentence boundary. The new range ends there and cannot cross the existing sentence delimiters (`。！？!?；;:\n`). This is a same-sentence range expansion only; it is not an answer-wide scan.

## 6. Post-literal obligation/new-agent protection

The bounded same-sentence range now includes action-literal suffixes. Existing stop tokens therefore continue to reject post-literal `应由...` obligations, suggestions/commands, and named new-agent structures such as `养殖者`、`管理者` and `工作人员` with `scope_stop_marker_present`.

## 7. OP15 token-boundary preservation

`_RC3_SCOPE_STOP` itself was not changed. The prior bounded `应(?:由|予|先|立即|进行|检查|控制|调整|恢复|停止|暂停|执行|安排)` token family remains intact, so `应激` is not reintroduced as a bare obligation stop match.

## 8. Other patterns unchanged

No connector, missing marker, evidence-object, action, management, classifier-order, audit-dataclass, version-routing, RC1, or RC2 logic changed. The successful activation branch and all refusal reasons other than the expanded same-sentence input range are unchanged.

## 9. Files modified

- Modified: `semantic_boundary_taxonomy.py`.
- Created: this correction note.

The RC3 harness, controller, runner, evaluation, expected values, and historical artifacts were not modified.

## 10. Execution performed

No Python import, harness, test, dry-run, replay, API, retrieval, or other validation execution was performed. Static inspection was text-level only.

## 11. File identities

| File | SHA256 before | SHA256 after |
| --- | --- | --- |
| `semantic_boundary_taxonomy.py` | `84715f8e4e728d9a47aded3f322fcbfdee8634c39e13926b5de907cc30af94e0` | `1747e3d997244f50ce7b8c27e9e8ac355658ce91b1615f77598fe524e4533d1e` |
| `validate_RC3_occurrence_polarity_contract.py` | `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a` | `d6bfdc9d35c1fe4d5c8c99d1479767c803e8007521e88b70a9dbab369bdc2e1a` |

## 12. First mismatch

The pre-correction first mismatch remains `C:OP16`: the observed occurrence was `activated=true` with `reason=coordinated_missing_edge_continuation`. This correction does not claim OP16 or full RC3 validation success and did not execute the harness.

## 13. Readiness decision

`ready_for_one_RC3_no_API_contract_validation_rerun_after_OP16_correction_only`
