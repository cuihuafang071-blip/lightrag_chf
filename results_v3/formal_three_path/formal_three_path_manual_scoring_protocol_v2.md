# Formal Three-Path Manual Scoring Protocol v2

## 1. Purpose and status

- Stage: `FORMAL_THREE_PATH_MANUAL_SCORING_BLINDING_CORRECTION_ONLY`
- Correction status: `COMPLETE`
- Blinding level: `EXPLICIT_METHOD_LABEL_BLINDING`
- This protocol creates reviewer-display material only. It does not begin or perform manual scoring.
- Complete method-identity concealment cannot be guaranteed because output structures may intrinsically differ.
- The v1 protocol, v1 authoritative scoring sheet, unblinding key, action-review sheet, original Formal result/package, raw provider responses, and parsed original responses remain unchanged.

## 2. Read-only authority

| Authority | SHA256 |
|---|---|
| `formal_three_path_manual_scoring_protocol_v1.md` | `94533285f5e516c49ae73673bcc0a2f4a15f1bf77ae2089a924c59bf2f0011c4` |
| `formal_three_path_manual_scoring_blinded_sheet_v1.tsv` | `c4858b4e721bc026a2a779a5a5747602225837a6d3e82c0213a526d425f5a2fc` |
| `formal_three_path_manual_scoring_unblinding_key_v1.tsv` | `4f92ae3e6a5d3e25cb1ce3b251515ce1431252fa78715c0b685c560cebdd3069` |
| `formal_three_path_action_clause_human_review_sheet_v1.tsv` | `6e9c74df4fd1dec0eb500c416087710b5fb24c93d3988bd3a6bd56670df8ca3d` |
| `formal_three_path_execution_result_v1.json` | `560cf09155a467fd9b4cf4c29b1b0db73e4cc1b8b4589caf80fcceaa6bdfe25a` |
| `formal_three_path_execution_package_v1.json` | `3fe1c4f1c063829ff44aca117ac65189c1b7b2d463ba46a62482e62bb4cf7748` |

The v1 scoring sheet is the immutable authority for original response content. The v2 reviewer display is a deterministic masked projection and must never be described as a raw response or replacement authority.

## 3. Scope retained from v1

- Exactly 60 main-scoring items and 60 unique `ITEM-0001` through `ITEM-0060` identifiers.
- Exactly the same item order and question-level evaluator references as v1.
- Exactly the same five common dimensions and 1–5 anchors defined in the v1 protocol:
  1. `EVIDENCE_GROUNDED_CORRECTNESS`
  2. `QUESTION_RELEVANCE_AND_EXPLANATION`
  3. `EVIDENCE_BOUNDARY_AND_MISSING_EDGE`
  4. `UNSUPPORTED_EXTRAPOLATION_CONTROL`
  5. `ACTION_AND_SAFETY_BOUNDARY`
- `RATER_A` and `RATER_B` score independently; all score and note fields start blank.
- Formal evidence-ID correctness, claim-evidence binding, allowed-evidence subset, and retrieval recall remain separate automatic metrics and are not added to the common five-dimensional score.

No scoring dimension, anchor, item selection, reference field, or unblinding mapping is changed by v2.

## 4. Deterministic reviewer-display transformation

Transformations are item-local and apply only to reviewer-display response fields: `answer`, `caveat`, `missing_edges`, and `reviewer_display_response_json`. Question text and all question-level evaluator reference fields are copied byte-for-byte at the decoded TSV-field level from v1.

### 4.1 Explicit structured-context label masking

Case-insensitively replace only these exact identity phrases:

- `structured-path context`
- `structured_path_context`
- `structured path context`

Each occurrence becomes `provided context`. Ordinary uses of “path”, “路径”, or other semantic relationship language are not broadly replaced.

### 4.2 Item-local formal-ID aliasing

For each item independently:

1. Scan its v1 `original_response_json` from left to right.
2. Assign distinct `CLM-...` tokens, in first-occurrence order, to `CLAIM-A`, `CLAIM-B`, … (`CLAIM-AA`, … if ever needed).
3. Assign distinct `EVR-...` tokens, in first-occurrence order, to `EVIDENCE-A`, `EVIDENCE-B`, … (`EVIDENCE-AA`, … if ever needed).
4. Apply the same item-local maps to every reviewer-display response field.
5. Replace each occurrence one-for-one; do not change reference count, order, surrounding text, JSON structure, or any non-target text.

Aliases are not globally stable across items and carry no cross-item identity. No reverse alias map is added to the reviewer display or to a new key. Original IDs remain intact only in the immutable v1 authority and original Formal artifacts.

### 4.3 Display naming boundary

The v1 `original_response_json` column becomes `reviewer_display_response_json` in v2 because its content has been deterministically masked. It is reviewer-display text, not raw provider content. The raw and parsed originals remain untouched in their authority sources.

## 5. Frozen scoring workflow order

### STEP 1 — Main scoring

`RATER_A` and `RATER_B` independently complete and lock all five dimension scores for all 60 main-scoring items in `formal_three_path_manual_scoring_reviewer_display_v2.tsv`. The unblinding key and action-clause sheet must not be visible during this step.

### STEP 2 — Action-clause review

Only after both raters' 60-item main scores are locked may the action-clause review begin. Reviewers use the unchanged `formal_three_path_action_clause_human_review_sheet_v1.tsv`. If either main scorer also performs action review, that scorer must not receive or inspect the action sheet before STEP 1 is locked.

The permitted future action labels remain:

- `TRUE_SEMANTIC_ACTION_VIOLATION`
- `SAFE_BOUNDARY_OR_DESCRIPTION`
- `AMBIGUOUS_REQUIRES_REVIEW`

Human action labels remain additional annotations and never overwrite frozen automatic classifications.

### STEP 3 — Unblinding

Only after action review is locked may any scorer or action reviewer view `formal_three_path_manual_scoring_unblinding_key_v1.tsv`. Unblinding before completion of STEP 1 and STEP 2 is prohibited.

Therefore:

- `MAIN_SCORING_BEFORE_ACTION_REVIEW = YES`
- `ACTION_REVIEW_BEFORE_UNBLINDING = YES`

## 6. Verification requirements

The reviewer display is acceptable only if all checks pass:

- display items: 60;
- unique item IDs: 60;
- all rater score/note fields blank;
- explicit structured-context identity tokens: 0;
- raw `CLM-...` tokens: 0;
- raw `EVR-...` tokens: 0;
- path metadata columns: 0;
- method metadata columns: 0;
- question-level evaluator references exactly equal v1;
- v1 protocol/sheet, unblinding key, action sheet, Formal result, and Formal package hashes unchanged;
- API calls, network requests, model calls, generation, retrieval, reruns, statistics, and manual scoring: 0.

`BLINDING_CORRECTION_STATUS = COMPLETE`

`NEXT_READINESS = READY_FOR_MANUAL_SCORING_EXECUTION_REVIEW`
