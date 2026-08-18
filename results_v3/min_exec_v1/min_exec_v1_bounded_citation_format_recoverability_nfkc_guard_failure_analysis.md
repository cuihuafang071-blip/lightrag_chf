# 1 current stage

`bounded_citation_format_recoverability_nfkc_guard_failure_analysis_only`

# 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_actual_diff_review.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_validation_result.md`
- `run_evidence_constrained_path_tests_v3.py`

# 3 validation failure fact

NCF01:

`依据 [E1]；说明 E1 仍需复核`

Frozen expected:

- raw citation remains `fail_malformed_alias`;
- one exact bare `E1` occurrence is recoverable as `[E1]`;
- audit status is `applied`;
- non-token text remains unchanged;
- the recoverable surface passes the unchanged validator.

Observed:

- raw citation remained correctly blocking;
- C2 returned `blocked_unhandled_malformed`;
- the first core mismatch stopped NCF and all later validation stages.

The frozen expected contract is internally consistent with the approved raw-span, bracket-insertion-only design. The failure is a runner C2 implementation deviation, not an expectation defect.

# 4 current NFKC dataflow

There are two distinct normalization paths relevant to citation handling.

## Existing raw validator

`detect_citation_aliases(answer)`:

1. computes `normalized = unicodedata.normalize("NFKC", answer or "")`;
2. detects valid aliases on `normalized`;
3. detects malformed bracketed candidates on `normalized`;
4. detects bare malformed tokens on `normalized`;
5. returns token values, not occurrence spans.

This existing behavior is outside the fix scope and remains the raw citation authority.

## C2 recoverability audit

`build_citation_format_recoverability_audit(...)` currently:

1. computes `normalized = unicodedata.normalize("NFKC", raw_alias_answer or "")`;
2. runs `CITATION_BARE_ALIAS_PATTERN.finditer(normalized)`;
3. obtains candidate token contents and spans from `normalized`;
4. forms `replacement = f"[{token}]"` from the normalized token;
5. performs alias-map membership lookup with that normalized-derived replacement;
6. stores edit coordinates from the normalized surface;
7. initializes `blocked = normalized != raw_alias_answer`;
8. if eligible, initializes `recovered = normalized`;
9. applies edits to the normalized surface.

Therefore the current C2 authorities are:

- candidate detection: normalized;
- alias membership token: normalized-derived;
- edit coordinates: normalized;
- output base surface: normalized.

The raw answer is retained separately, but C2 does not currently use it as its span or edit authority.

# 5 NCF01 span analysis

Raw text:

`依据 [E1]；说明 E1 仍需复核`

NFKC changes the full-width semicolon:

`； -> ;`

Static character analysis:

- `；` is one Python character.
- `;` is one Python character.
- The replacement does not change string length.
- The bare `E1` raw span remains `[11,13)`.
- The bare token content remains exact `E1`.
- The exact replacement candidate remains `[E1]`.
- Exact `[E1]` alias-map membership is unaffected.

There is no citation-coordinate ambiguity in NCF01. The only normalization difference is a same-length non-token punctuation change outside the candidate span.

Non-token punctuation inequality is not equivalent to citation span ambiguity. Span ambiguity exists only when the coordinate system or token identity used for an edit cannot be mapped exactly to the immutable raw surface. Here, both token identity and coordinates remain unchanged.

# 6 contract vs implementation

The approved contract requires:

- C2 processes only bare malformed occurrences recognized by the frozen token language;
- original raw spans are retained;
- only brackets are inserted;
- all text outside candidate spans remains identical;
- normalization that makes raw coordinates unsafe must fail closed.

The current guard:

`blocked = normalized != raw_alias_answer`

is broader than a coordinate-changing normalization guard. It blocks every NFKC difference, including same-length non-token punctuation changes that do not affect a candidate token or its span.

It also exposes a second deviation: successful C2 output starts from `normalized`, so non-token NFKC changes would enter the recoverable surface. That conflicts with the bracket-insertion-only and non-token-text-unchanged contracts.

## Full-width citation-like surfaces

The existing raw validator internally normalizes before detection. Therefore standalone `Ｅ１` and `ｅ１` are not necessarily invisible to the raw validator: after NFKC they can be reported as normalized malformed token values.

Current C2 also scans normalized text. If the broad inequality guard were simply deleted:

- `Ｅ１` could become normalized `E1`;
- C2 could discover it as an uppercase candidate;
- exact `[E1]` lookup could succeed;
- output could replace the full-width token with normalized ASCII plus brackets;
- this would do more than insert brackets around an exact raw token.

Thus deleting only the broad guard would introduce normalized-token discovery and semantic surface rewriting risk. It would violate the approved raw-token and non-token immutability contract.

# 7 option A/B/C comparison

| direction | token-language consistency | span safety | false recovery risk | plan conformity | complexity |
|---|---|---|---|---|---|
| A: retain answer-wide equality guard | Uses normalized scanner but rejects every normalized difference | Conservative but over-broad | Low false recovery, high false blocking | Fails NCF01 and is broader than approved | Lowest |
| B: coordinate-preservation guard | Still permits normalized token discovery unless separately constrained | Can establish equal length/span mapping | Full-width citation-like tokens may become normalized recoverable aliases; normalized non-token output also needs separate prevention | Partial; requires several additional rules | Medium/high |
| C: raw-text scanner and raw-text edits | Exact frozen regex applied to immutable raw text | Spans are native raw half-open coordinates | Lowest: no token is created by normalization | Best match to approved raw-span/bracket-only contract | Low |

Direction A preserves the implementation mismatch.

Direction B fixes NCF01 only if it distinguishes harmless normalization from unsafe normalization, but coordinate preservation alone is insufficient. It still allows normalization to discover or alter citation tokens and requires a second output-base correction.

Direction C removes the source of ambiguity rather than trying to map normalized coordinates back to raw text.

# 8 recommended bounded direction

Recommended direction: `C`.

C2 must be a raw-surface recoverability audit:

- the unchanged raw validator remains authoritative;
- C2 eligibility is restricted to exact occurrence spans found by applying the frozen bare-token regex directly to `raw_alias_answer`;
- NFKC must not discover a C2 candidate;
- alias membership uses the exact raw token plus inserted brackets;
- edit coordinates are raw coordinates;
- recovered output starts from raw text;
- edits insert only `[` and `]`.

This is narrower than a generalized coordinate-preservation layer and directly implements the approved contract.

# 9 exact fix contract

Implementation owner and location:

- only `run_evidence_constrained_path_tests_v3.py`;
- only `build_citation_format_recoverability_audit(...)`, with an optional adjacent raw-span helper if needed;
- no validator, gate, count, or manual-readiness change.

Exact contract:

1. Let `raw = raw_alias_answer or ""`.
2. Run `CITATION_BARE_ALIAS_PATTERN.finditer(raw)`.
3. Candidate token and `[start,end)` come only from each raw match.
4. Do not run the C2 scanner on an NFKC-derived surface.
5. Do not use an NFKC token for alias membership.
6. Form only `replacement = "[" + raw_token + "]"`.
7. Require raw token initial to be exact uppercase `E` or `P`.
8. Require exact replacement membership in the current sample alias map.
9. Preserve existing allowed-ID, construction-error, direct-global, invalid-alias, unknown-alias, unhandled-malformed, and non-format-failure checks.
10. Initialize the recovered surface from `raw`, not normalized text.
11. Apply eligible edits right-to-left using raw spans.
12. Every character outside edited raw spans must remain identical.
13. All-or-nothing behavior remains.

Full-width behavior:

- raw `Ｅ１` and `ｅ１` do not match the ASCII frozen C2 regex;
- C2 must not normalize them into candidates;
- the unchanged validator may still report a normalized malformed token;
- C2 returns no recovery for that surface, and raw hard failure remains.

Lowercase behavior:

- raw `e1`/`p1` match the frozen scanner;
- they produce blocked lowercase audit records;
- no uppercasing and no handled surface.

Unknown behavior:

- raw uppercase unknown token such as `E99` gets an occurrence record;
- exact bracketed alias lookup fails;
- audit remains blocked with no handled surface.

NCF01 after the fix:

- raw span: `E1 [11,13)`;
- one recoverable edit;
- recovered surface: `依据 [E1]；说明 [E1] 仍需复核`;
- full-width semicolon remains unchanged;
- audit status: `applied`;
- recoverable validator: `pass`;
- raw citation status remains blocking.

# 10 protected C2 cases

- NCF03: unknown `E99` remains blocked.
- NCF04: bracketed unknown `[E99]` is not a bare C2 candidate; raw hard failure remains.
- NCF05: direct global ID is never a C2 candidate; raw hard failure remains.
- NCF07: `PE1` does not satisfy the frozen word boundaries; no edit.
- NCF08: raw `E1` span alone receives brackets; Chinese punctuation and surrounding text remain byte-for-character identical.
- NCF09: two raw `E1` occurrences retain two distinct raw spans and two edits.
- NCF10: lowercase `e1` remains blocked.

NCF02 and NCF06 also remain frozen:

- NCF02 applies two exact raw-span edits.
- NCF06 remains `not_needed` and byte-identical.

# 11 preserved A results

The prior attempted results remain valid and are not reopened:

- A1 / NSA: `5/5 PASS`
- A2 / NCT: `11/11 PASS`
- A3 / NCG: `8/8 PASS`
- total A1/A2/A3: `24/24 PASS`

# 12 unvalidated stages

Still unvalidated:

- NCF01-NCF10 as a complete matrix;
- protected AF/PR/SC/CTS/CTP/CTX matrix: `0/50 attempted`;
- fixed five-answer replay: `0/5 attempted`.

Hold7 is not allowed.

# 13 execution performed

No Python, import, test, replay, API, dry-run, retrieval, runner execution, hold7, manual scoring, full, frozen, baseline, or stability execution was performed.

No code or existing artifact was modified.

# 14 readiness decision

`ready_for_bounded_citation_format_recoverability_nfkc_guard_minimal_implementation_revision_only`
