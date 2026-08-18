# RC2 post-tag identity and fresh hold7 API observation authorization plan

## Stage

`RC2_post_tag_identity_review_and_fresh_hold7_API_observation_authorization_design_only`

## Identity review

- Branch: `aquaculture-v2-experiments`
- HEAD / RC2 commit: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`
- Parent / RC1 commit: `d774551a438679acb136c4bac41868eeab4de448`
- RC1 annotated tag peeled target: `d774551a438679acb136c4bac41868eeab4de448`
- RC2 annotated tag peeled target: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`
- RC2 tag object type: `tag`.
- The RC2 commit diff-tree has exactly the seven frozen authority paths.
- Tracked worktree diff relative to RC2: empty. Existing untracked historical files are outside RC2 identity and were not committed.

## Tree and dependency hashes

All seven authority-tree SHA256 values match the final RC2 authority manifest:

- controller: `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e`
- runner: `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e`
- taxonomy: `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc`
- harness: `e4af2efef1a76015268744a00012f5de823e89588775501d2e89fcc2a3b55005`
- design: `80509a10fe84ac2126a0a6a943205424dd336ac060f5dd297d757bb51dded9ea`
- plan: `d9d8bb21da91a940fa4fd9ad6ed282b20d80b6eea89e7cfee8d9167d28d40167`
- final validation report: `8ad7496a6e946a6d1160f8c0b63013c4ffaf870aa68cba8747145f2ce57f0a9a`

Frozen dependencies also match: protocol `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86`; wrapper `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95`; evaluation `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114`; hold7 input `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf`; triples `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644`; paths `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69`.

## Explicit contract isolation

The runner parser exposes `--final-method-rc2-acceptance-contract` as a standalone false-by-default flag. RC2 classifier and controller contract selection occur only when that flag is set. It is not implied by the RC1 protocol, sample IDs, answer text, or ambient state. The command below separately enables `--final-method-rc1-protocol` to retain the frozen generation protocol; absent the RC2 flag, that same RC1 protocol remains on the RC1 default acceptance path.

## Fixed observation scope

The only ordered sample sequence is:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

The committed hold7 input is in this order and the RC1 preflight rejects any observed order mismatch.

## Frozen generation and failure contract

- Model: `Qwen/Qwen2.5-14B-Instruct`
- Temperature/top-p/max-tokens: `0.0 / 1.0 / 2048`
- Stream: `false`; requested seed: `0`; frequency/presence penalty: `0.0 / 0.0`; stop: `null`; n: `1`
- Timeout: `180.0` seconds
- SDK retry, wrapper/network retry, application regeneration, citation retry: `0 / 0 / 0 / 0`
- Concurrency: `1`
- Cache read/write: `false / false`
- Fresh output required; per-sample rerun forbidden; provider determinism is not guaranteed.
- The dedicated RC completion wrapper has a closed payload, no cache parameter, no retry decorator/loop, a client retry count of zero, and rejects empty/invalid responses.
- The runner preflight rejects dry-run, citation retry, historical prompt modes, stability, non-unit concurrency, absent skip-dotenv, and validation-layer output. It requires a fresh parent output directory; final output is written through a sibling temporary file and atomic replace.
- A failure aborts the one observation. Neither a failed sample nor a completed observation may be rerun.

## Output and pre-execution stops

Proposed output directory: `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/`

Proposed final output: `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md`

The proposed directory is currently absent; no directory, final file, or temporary file was created by this review.

Before manual execution, the user must reconfirm all of the following. Any failure means do not run:

- HEAD and RC2 tag still resolve to the frozen RC2 commit, and its parent remains RC1.
- Authority and dependency hashes remain those above.
- The proposed output directory, final output, and sibling temporary output are absent.
- The ordered seven sample IDs are exact.
- Protocol hash is `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5`.
- RC1 protocol and explicit RC2 contract flags are both present.
- The command has zero retry, disabled cache through the RC1 protocol, concurrency one, and `--skip-dotenv`.
- Required credentials are already available only in the user's execution shell; this plan neither inspects nor records them.

## One manual command

The command is a single, one-time manual execution instruction. Its UTF-8 SHA256, with no trailing newline, is `483ff35eab0a988d33b3a1fbfcf1586a81b6f7eb208deaead6cee1b567ddc208`.

```sh
/Library/Frameworks/Python.framework/Versions/3.13/bin/python3 /Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py --questions /Users/cuihuafang/projects/LightRAG/results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --triples /Users/cuihuafang/projects/LightRAG/aquaculture_triples_v3.tsv --paths /Users/cuihuafang/projects/LightRAG/aquaculture_reasoning_paths_v3.md --output /Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md --sample-ids P30_NEW_01,QV3_006,P30_NEW_04,QV3_013,P30_NEW_03,QV3_019,P30_NEW_05 --final-method-convergence-mode --final-method-rc1-protocol --final-method-rc2-acceptance-contract --skip-dotenv --disable-validation-layer --max-id-retry 0 --concurrency 1
```

Do not append resume, overwrite, retry, stability, baseline, full-question, dry-run, or alternate-model options. The command intentionally does not set a model environment override; the frozen RC1 protocol fixes the model.

## Required post-execution artifact review

A later read-only review must require an atomic final output with no residual temporary file and exactly seven ordered samples. For every sample it must inspect:

- commit/tag identity, protocol hash, non-sensitive fixed parameters, rendered-prompt hash, and attempt count;
- retry/cache audit;
- raw and selected answers;
- raw/candidate citation audits and structured contract;
- typed support, effective scope, relation scope, action polarity, attachment plan, selected-answer provenance, and final decision;
- automatic-control raw-surface count separately from the controller emission flag.

The review must not predeclare any accepted count, pass result, or stability conclusion and must not perform manual scoring.

## Readiness

`ready_for_user_manual_single_RC2_fresh_hold7_API_observation`

