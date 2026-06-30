# v3.2 Hold7 Bounded Canonicalization Code Modification Note

## 1. Scope

Implemented a bounded, flag-gated canonicalization / safe rewrite code patch for v3.2 fixed hold7 semantic-fail answers.

No API call, dry-run, experiment, rerun, manual scoring, full hold, frozen30, or baseline was run.

## 2. Files Modified

Modified files:

* `run_evidence_constrained_path_tests_v3.py`

Created files:

* `results_v3/final_min030_stage_result/v3_2_hold7_bounded_canonicalization_code_modification_note.md`

No triples, reasoning paths, question TSV, source/topic tags, knowledge sources, retrieval/rerank logic, API configuration, or manual scoring logic were modified.

## 3. Implementation Summary

Implemented:

* added CLI flag `--v3-2-canonicalize-semantic-fails`, default off.
* added output metadata field `v3_2_canonicalize_semantic_fails`.
* added fixed hold7 scope guard for `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, and `P30_NEW_05`.
* added rewrite eligibility classification categories A/B/C/D.
* added hard stops for invalid/malformed/hallucinated evidence IDs, missing primary evidence, blocked IDs in prompt, dosage, equipment start/stop, fixed threshold, fixed feeding percentage, water-exchange percentage, automatic-control instruction, explicit workflow, and uncertain eligibility.
* added deterministic canonical replacement helpers for bounded negative/boundary/prohibition contexts.
* added post-generation semantic-fail rewrite/re-gate flow after the existing semantic gate and before final gate status assignment.
* re-runs evidence ID check, semantic gate, primary evidence hit check, and final gate status calculation after rewrite.
* added per-sample audit fields, including original answer, rewritten answer, evidence IDs before/after, invalid IDs before/after, semantic risks before/after, primary evidence hit before/after, hard stop reason, and final gate status after rewrite.

When the flag is off, no rewrite is attempted and behavior remains equivalent except for harmless metadata/audit fields.

## 4. Safety Protections

Evidence IDs:

* canonicalization is considered only after the initial evidence ID check passes.
* rewritten answers are rechecked with the same evidence ID checker.
* evidence IDs are not rewritten or deleted by replacement rules.
* rewritten output is accepted only if invalid IDs remain none and evidence hallucination remains no.

Malformed ID prevention:

* malformed evidence ID text such as `KV3_PV3_011` is a hard stop for rewrite-to-pass.

Primary evidence:

* missing primary evidence is a hard stop.
* primary evidence hit is checked again after rewrite.
* rewritten output is accepted only if primary evidence remains present.

QV3_006 real action advice:

* direct positive action recommendations remain category C and are not simple-replaced into pass.
* outputs that keep recommending gradual feeding recovery remain blocked unless fully rewritten into pure boundary wording and re-gated.

QV3_019 mixed concession/action:

* mixed concession plus positive action remains category C.
* such outputs are not simple-replaced into pass.

P30_NEW_04 primary evidence:

* rewrite can only be considered after primary evidence is present.
* rewrite acceptance requires preserving primary evidence hit after recheck.

P30_NEW_05 conflict/evidence-boundary guard:

* negated boundary wording can be canonicalized only under boundary/prohibition context.
* action-management drift is not silently downgraded; uncertain or unsafe eligibility remains blocked.

## 5. Static Inspection Needed

The next step must be static inspection only, not dry-run and not API.

Static inspection should verify flag default behavior, fixed hold7 scope guard, hard stops, evidence ID preservation, audit fields, and that real action advice is not downgraded into pass.
