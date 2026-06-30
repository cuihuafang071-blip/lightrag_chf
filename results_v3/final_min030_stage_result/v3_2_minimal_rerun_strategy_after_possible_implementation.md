# v3.2 Minimal Rerun Strategy After Possible Implementation

This document is a strategy only. No command is run now.

## Preconditions

This strategy may be considered only after:
- A separate explicit implementation authorization is granted.
- Implementation has been completed in the authorized formal files.
- Structural checks have passed.
- The user separately authorizes any post-implementation command execution.

## Phase 0: No Execution In This Turn

Current turn:
- Do not run evaluation.
- Do not run scoring.
- Do not run API calls.
- Do not run project runners.
- Do not touch sealed, baseline, hold or larger-sample artifacts.

## Phase 1: Static Validation First

If later authorized after implementation, start with static local checks:
- TSV field-count validation.
- Formal identifier uniqueness validation.
- Source ID whitelist validation.
- Claim coverage validation.
- Topic gate validation.
- Wording safety grep for recovery and operation-inference risks.
- Path-to-triple reference validation.

Expected outcome:
- Either "structure passes" or a concrete list of rows/sections to fix before any evaluation is considered.

## Phase 2: Minimal Functional Smoke Review

Only if separately authorized:
- Run the smallest local format/parsing check available for the formal triples and paths.
- Prefer checks that do not call external APIs.
- Prefer checks that do not modify result directories.
- Stop after the first failure and report it.

## Phase 3: Evaluation Deferral

Any broader evaluation must be separately authorized after static checks pass.

Not included in this strategy without separate authorization:
- Existing benchmark reruns.
- Sealed set scoring.
- Baseline comparison.
- Hold-style evaluation.
- Frozen sample evaluation.
- Larger sample evaluation.

## Candidate-Specific Review After Implementation

After implementation and static checks:
- Manually inspect CAND_DRAFT_V32_005-derived wording to confirm it uses the tightened testing-trigger boundary.
- Manually inspect water-exchange-management wording to confirm it remains management-only.
- Manually inspect pH-health/stress wording to confirm no feeding-action content was introduced.
- Manually inspect background-only perception wording to confirm it remains non-operational.

## Stop Conditions

Do not proceed to any evaluation if:
- Formal structure fails.
- Any forbidden inference is detected.
- Any source-gap claim appears as implemented content.
- Any adjacent-only claim appears as direct.
- Any excluded source appears in new formal evidence.
