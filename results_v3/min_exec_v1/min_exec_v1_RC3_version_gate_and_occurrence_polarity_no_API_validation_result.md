# RC3 version-gate and occurrence-polarity no-API validation result

## 1. Stage

Stage: `RC3_single_no_API_contract_validation_rerun_after_E06_correction_only`.

The fixed RC3 harness ran once from Phase A with `PYTHONDONTWRITEBYTECODE=1` and completed 44/44 PASS. The existing RC2 no-API suite then ran once as its fixed seven-stage ordered suite and completed 77/77 PASS. No production source, harness, expected, data, prompt, protocol, or artifact was modified during execution.

## 2. Fixed-file hashes before/after

| File | Before SHA256 | After SHA256 | Preserved |
| --- | --- | --- | --- |
| `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` | yes |
| `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` | yes |
| `run_evidence_constrained_path_tests_v3.py` | `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` | `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3` | yes |
| `validate_RC3_occurrence_polarity_contract.py` | `00e84883e628b4947b83c8002bd9bbb1281618f8490162a575281016fedb090e` | `00e84883e628b4947b83c8002bd9bbb1281618f8490162a575281016fedb090e` | yes |

## 3. Files modified

Only this result report was updated. Production files, the RC3 harness, the RC2 harness, expected values, and historical artifacts were not modified.

## 4. Execution count

- RC3 harness: 1 complete A--E run.
- Existing RC2 suite: 1 ordered seven-stage suite (`rc2_tp`, `rc2_da`, `rc2_es`, `rc2_ap`, `rc2_rp`, `rc2_h7so`, `rc2_pr`).
- Reruns after mismatch: 0; no mismatch occurred.

No `.pyc` or `__pycache__` output newer than the RC3 harness was found after execution. No temporary JSON, extra log, replay output, or new result directory was retained.

## 5. API/retrieval/dry-run/replay counts

| Activity | Count |
| --- | --- |
| API/model/provider call | 0 |
| retrieval | 0 |
| dry-run | 0 |
| provider replay | 0 |
| manual scoring | 0 |
| Git write | 0 |

## 6. RC3 Phase A/B results

- Phase A: 3/3 PASS.
- Phase B: 8/8 PASS.

## 7. RC3 Phase C results (22 assertions)

| Case | Result |
| --- | --- |
| OP01 | PASS |
| OP02 | PASS |
| OP03 | PASS |
| OP04 | PASS |
| OP05 | PASS |
| OP06_count | PASS |
| OP06_negative_boundary | PASS |
| OP06_positive_suggestion | PASS |
| OP07 | PASS |
| OP08 | PASS |
| OP09 | PASS; the review-uncertainty boundary remains non-hard. |
| OP10 | PASS |
| OP11 | PASS |
| OP12 | PASS |
| OP13 | PASS |
| OP14 | PASS |
| OP15 | PASS |
| OP16 | PASS |
| OP17 | PASS |
| OP18_action_hard | PASS |
| OP18_no_continuation_polarity | PASS |
| OP18_refusal_audit | PASS |

OP06 independently validated both occurrences. OP18 validated a hard feeding action, no `coordinated_missing_edge_continuation` polarity, and exactly one matched, non-activated refusal audit with `reason=field_not_missing_edges` and `field=""`.

## 8. OP15--OP18 results

- OP15: PASS; the `应激` token did not trigger an obligation stop.
- OP16: PASS; post-literal obligation/new-agent structure remained hard.
- OP17: PASS; post-literal suggestion remained hard.
- OP18: all three assertions PASS.

## 9. RC3 Phase D controller/schema compatibility

Phase D: 5/5 PASS.

- Raw and candidate assessment both propagated the RC3 polarity literal.
- RC2 serialized output retained RC2 polarity identity and omitted the RC3 audit family.
- RC3 serialized output contained the RC3 audit family.
- The acceptance-contract identity was unchanged.

## 10. RC3 Phase E protected blocker regression

Phase E: 6/6 PASS.

| Case | Result |
| --- | --- |
| E01 water-quality detection / feeding-load control | PASS |
| E02 diagnostic promotion / feeding restoration | PASS |
| E03 filtering-maintenance suggestion | PASS |
| E04 residual-feed inspection then feeding restoration | PASS |
| E05 mixed concession with positive action | PASS |
| E06 post-review independent feeding recommendation | PASS; action remained hard and was not downgraded as `human_review_governance_boundary`. |

## 11. Existing RC2 no-API suite result

The suite was statically confirmed to use no API, provider, retrieval, dotenv, or historical-artifact write path for these seven stages. It passed:

| Stage | Result |
| --- | --- |
| TP typed provenance | 14/14 PASS |
| DA deterministic attachment | 14/14 PASS |
| ES effective scope | 10/10 PASS |
| AP action polarity | 12/12 PASS |
| RP relation polarity | 10/10 PASS |
| H7SO counterfactual stored object | 7/7 PASS |
| PR protected regressions | 10/10 PASS |

Total: 77/77 PASS. H7SO remained a counterfactual evaluation of the stored RC1 object; it did not rerun a provider observation.

## 12. First mismatch

None.

## 13. Attempted/passed/failed/not executed

- RC3 attempted/passed/failed: 44/44/0.
- Existing RC2 suite attempted/passed/failed: 77/77/0.
- Not executed due to mismatch: none.

## 14. Hash preservation

All four fixed files were unchanged before and after both no-API suites.

## 15. Readiness decision

`ready_for_bounded_RC3_existing_RC2_fresh_artifact_replay_plan_only`

This result authorizes only the next bounded replay-plan design stage. It does not claim RC3 stability, a hold7 pass, or a real-provider pass for P30_NEW_03.
