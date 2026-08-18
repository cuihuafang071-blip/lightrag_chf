# RC3 E06 post-review positive-action guard minimal correction note

## 1. Stage

Stage: `RC3_E06_post_review_positive_action_guard_minimal_correction_only`.

## 2. Root cause

The prior RC3 no-API run first stopped at `E:E06`. In `human_review_boundary`, the existing `review_boundary` branch classified a concrete feeding literal as a non-hard governance boundary whenever the clause contained `人工复核`, unless a limited contrast marker was present. It did not distinguish a question about whether to act from a review-followed explicit recommendation to act.

## 3. Why E06 is a real positive action

In `人工复核后建议恢复投喂`, `人工复核` precedes the action literal and `建议` occurs in the intervening clause segment. That is an independent positive recommendation, not an uncertainty question. It must not receive the human-review governance-boundary exemption.

## 4. Existing review-boundary behavior

The review-boundary branch remains available for a `human_review_boundary` clause containing `人工复核`, subject to its existing contrast check. The correction only prevents that branch from applying when RC3 identifies a bounded explicit positive marker after review and before the target literal.

## 5. RC3-only guard design

For each discovered occurrence, the classifier now computes `rc3_post_review_positive_action` only when all of the following hold:

- the resolved polarity contract is RC3;
- `field == "human_review_boundary"`;
- the nearest `人工复核` in the current clause precedes the target occurrence; and
- the substring after that review literal and before the occurrence contains a bounded explicit positive marker.

When true, it only adds `and not rc3_post_review_positive_action` to the existing `review_boundary` condition. The normal hard branch then remains responsible for the action result.

## 6. Positive markers covered

The local RC3 guard recognizes `建议`, `推荐`, `应当`, bounded `应由/应先/应立即/应恢复/应执行/应安排`, `可以直接`, `安排`, and `执行`. It uses only the current-clause post-review prefix; it has no sample ID, fixed sentence, or absolute-position rule.

## 7. Question/uncertainty protection

`是否`, `能否`, and `可否` are not positive guard markers. Therefore a question such as `需人工复核是否恢复投喂` has no post-review positive marker and retains the existing non-hard review-boundary route.

## 8. OP09 preservation

The OP09-style review-uncertainty representation remains outside this positive guard because its post-review prefix is uncertainty-only. The correction neither changes its input nor modifies any harness expectation.

## 9. RC1/RC2 preservation

The new boolean is explicitly gated on `RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION`; it is false for RC1/default RC2/explicit RC2 routes. The pre-existing review-boundary condition therefore evaluates identically on those routes.

## 10. Files modified

- Modified: `semantic_boundary_taxonomy.py`.
- Created: this correction note.

The controller, runner, evaluation, RC3 harness, RC2 harness, expected values, and historical artifacts were not modified.

## 11. Execution performed

No Python import, harness, test, dry-run, replay, API, retrieval, or other validation execution was performed. Static inspection was text-level only.

## 12. Harness/expected preservation

The RC3 harness and all expected values were preserved. Phase C, Phase D, and E01--E05 harness code was not modified.

## 13. Hashes before/after

| File | SHA256 before | SHA256 after |
| --- | --- | --- |
| `semantic_boundary_taxonomy.py` | `1747e3d997244f50ce7b8c27e9e8ac355658ce91b1615f77598fe524e4533d1e` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` |
| `validate_RC3_occurrence_polarity_contract.py` | `00e84883e628b4947b83c8002bd9bbb1281618f8490162a575281016fedb090e` | `00e84883e628b4947b83c8002bd9bbb1281618f8490162a575281016fedb090e` |

## 14. First mismatch

The pre-correction first mismatch remains `E:E06`, observed as `hard=false` with `reason="human_review_governance_boundary"`. This correction does not claim E06 or full RC3 validation success and did not execute the harness.

## 15. Readiness decision

`ready_for_one_RC3_no_API_contract_validation_rerun_after_E06_correction_only`
