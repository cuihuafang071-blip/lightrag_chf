# v3.2 Targeted Rerun Structural Check

## Scope

- Run path: evidence-constrained path only
- Runner used: run_evidence_constrained_path_tests_v3.py
- Dotenv loading: skipped via --skip-dotenv
- Input TSV: results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_input.tsv
- Output file: results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_env_injection_manual_retry3_output.md

## Boundary Check

- API/runner executed: yes
- Completed sample_count: 3
- Completed sample IDs: QV3_017, QV3_018, QV3_029
- No full hold5, frozen30, baseline comparison, no-retrieval, structured-path, or larger sample was run in this targeted retry.
- No frozen30 rescoring was performed.

## Preflight Evidence Check

- aquaculture_triples_v3.tsv includes TV3_073, TV3_074, TV3_075, TV3_076, TV3_077, TV3_078.
- aquaculture_reasoning_paths_v3.md includes PV3_011, PV3_012, PV3_013.
- Target-only TSV contains exactly QV3_017, QV3_018, QV3_029 and no other samples.

## Output Structure

- QV3_017 answer present: yes
- QV3_018 answer present: yes
- QV3_029 answer present: yes
- Required answer sections present for all three samples: yes
- invalid evidence ID count: 0
- evidence_id_hallucination: no for all three samples

## v3.2 Evidence References In Final Answers

- QV3_017: did not cite PV3_011 or TV3_073-TV3_074 in the final answer, although they were retrieved.
- QV3_018: cited PV3_013 and TV3_077-TV3_078.
- QV3_029: cited PV3_012; did not explicitly cite TV3_075-TV3_076 in the final answer.
- Overall v3.2 evidence hit: yes, but uneven and not reliable for QV3_017.

## Forbidden Wording Scan

Exact English phrases:

- post-pH feeding recovery: 0
- post-water-exchange feeding recovery: 0
- water exchange equals recovery: 0
- immediate resume feeding: 0
- one-time increase: 0

Chinese/semantic risk terms observed in the full output:

- 一次性加量 appears in prompts/retrieval context and QV3_017 question/context.
- 立即恢复 / 恢复原投喂量 appear in evidence context and some model answers.
- No structural evidence-ID violation was caused by these terms.

## Structural Conclusion

The targeted rerun completed and is structurally valid as a three-sample evidence-constrained output with zero invalid evidence IDs. Content-level issue review is still required before any manual scoring decision.
