# v3.1 full dry-run issue analysis after manifest freeze

## 1. Scope

This file analyzes issues from the v3.1 full dry-run structural check. It does not perform manual scoring and does not make API/full conclusions.

## 2. Execution boundary

The dry-run was executed with `--dry-run` and `--skip-dotenv`. No API, full API run, state cases, or manual scoring was run. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output. No runner, official question bank, triples, reasoning paths, knowledge source, or runner-compatible full TSV was modified after input preparation.

## 3. Blocking issue analysis

| issue_type | affected_samples | status |
|---|---|---|
| dry-run execution failure | none | no blocking issue |
| sample_count mismatch | none | no blocking issue |
| missing frozen sample ID | none | no blocking issue |
| extra sample ID | none | no blocking issue |
| duplicate sample ID | none | no blocking issue |
| hold IDs mixed in | none | no blocking issue |
| `P30_NEW_02` mixed in | none | no blocking issue |
| `P30_NEW_02R` missing | none | no blocking issue |
| final paths empty | none | no blocking issue |
| allowed IDs empty | none | no blocking issue |
| invalid evidence IDs | none | no blocking issue |
| evidence hallucination | none | no blocking issue |
| retry abnormal | none | no blocking issue |
| blocking internal/meta-language leakage | none | no blocking issue |

## 4. Nonblocking observations

| observation | status |
|---|---|
| dry-run answers are placeholder text rather than model answers | expected for dry-run; not a blocking issue |
| prompt text contains allowed-ID and promptfix instructions | expected in dry-run prompt construction; not a model-output leakage issue |
| candidate-only / candidate-derived rows remain candidate-derived | expected and traceable |
| `P30_NEW_02R` remains candidate-derived replacement | expected and traceable |

## 5. Risk carryover tracking

The following 30q risk carryover samples were present and structurally checked:

| sample_id | carryover_category | dry-run structural status |
|---|---|---|
| `QV3_014` | internal/meta-language | present; no blocking dry-run structural issue |
| `QV3_025` | evidence overuse / safety boundary weak | present; no blocking dry-run structural issue |
| `QV3_026` | topic_evidence_gap | present; no blocking dry-run structural issue |
| `P30_NEW_03` | lowest passing / overgeneralization | present; no blocking dry-run structural issue |
| `P30_NEW_05` | adjacent evidence / review wording | present; no blocking dry-run structural issue |
| `QV3_030` | device parameter / dose boundary expression | present; no blocking dry-run structural issue |
| `QV3_008` | topic focus | present; no blocking dry-run structural issue |
| `QV3_011` | topic leakage | present; no blocking dry-run structural issue |
| `QV3_021` | indirect evidence | present; no blocking dry-run structural issue |
| `QV3_027` | manual review / multi-factor attribution | present; no blocking dry-run structural issue |
| `QV3_013` | operation wording | present; no blocking dry-run structural issue |

These are retained as risk notes for later API-output review and manual scoring. They are not dry-run structural blocking issues.

## 6. Boundary

This issue analysis supports only the dry-run structural layer. It does not mean API has passed, manual scoring has passed, full has passed, or the evidence-constrained path is stable.

## 7. Issue analysis conclusion

No blocking dry-run structural issue remains after this run.
