# v3.2 Targeted Dataset Knowledge Upgrade Plan After Hold5

## Boundary

This is a planning document only.

- No v3.2 execution was performed.
- No triples, reasoning paths, topic tags, TSV rows, code, sources, sealed results, baseline results, or hold scoring files were modified.
- Candidate triples are described only by type; no new triple content is written here unless already present and traceable in the inspected v3 files.
- All proposed knowledge additions require source review before implementation.

## Upgrade Need

v3.2 targeted upgrade is needed before any larger hold expansion or new execution, because hold5 exposed content-level evidence alignment failures that structural and ID checks did not catch.

## Evidence Topics To Prepare

| Priority | Evidence topic | Affected samples | Current gap | Upgrade need | Human review required |
|---|---|---|---|---|---|
| P0 | pH-low feeding recovery boundary | QV3_017 | Current inspected pH evidence focuses on pH-high/ammonia interaction, not pH-low plus unstable feeding. | Prepare source-grounded evidence for low-pH stress, feeding recovery caution, observation-first framing, and limits of inference. | yes |
| P0 | water-exchange relief and feeding recovery boundary | QV3_029 | No direct water-exchange recovery path was found in inspected triples/paths. | Prepare source-grounded evidence for post-exchange water-quality relief, residual/rebound risk, and why immediate unique feeding recovery is unsupported. | yes |
| P1 | strong ammonia plus abnormal fish behavior boundary | QV3_018 | Existing ammonia path is relevant but skewed toward mild ammonia and general nitrogen-load reasoning. | Prepare evidence differentiating mild/general ammonia caution from stronger abnormal-behavior scenarios, with explanation-only output limits. | yes |
| P1 | pH-high plus ammonia toxicity and feeding boundary | QV3_028 | On-topic evidence exists, but composite interaction path remains partial and action wording is risky. | Review whether pending pH-ammonia interaction entries can be verified or should remain candidate-only. | yes |
| P2 | nitrite risk and feeding boundary | QV3_020 | Existing nitrite entries are needs-review and path is partial. | Verify nitrite risk evidence or keep as explicit candidate boundary; do not treat as fully supported without source upgrade. | yes |

## Candidate Triple Types

These are candidate types only, not new triples:

| Priority | Candidate triple type | Purpose | Affected samples |
|---|---|---|---|
| P0 | pH-low condition to feeding-recovery caution | Prevent pH-high evidence from being used as direct support for pH-low questions. | QV3_017 |
| P0 | unstable feeding behavior plus water-quality stress to observation-first recovery | Support small-observation framing without fixed dosing or schedules. | QV3_017 |
| P0 | water exchange as partial relief, not full recovery proof | Directly support QV3_029's "not unique/immediate conclusion" target. | QV3_029 |
| P0 | post-water-exchange monitoring / rebound-risk explanation boundary | Distinguish water-quality relief from feeding recovery authorization. | QV3_029 |
| P1 | strong ammonia plus abnormal behavior to conservative explanation boundary | Avoid overusing mild-ammonia evidence for stronger scenarios. | QV3_018 |
| P1 | pH-high and ammonia toxicity to candidate feeding caution | Preserve QV3_028 relevance while avoiding direct operational commands. | QV3_028 |
| P2 | nitrite risk to feeding-decision uncertainty boundary | Reduce dependence on fully pending nitrite evidence. | QV3_020 |

## Candidate Reasoning Path Types

| Priority | Candidate path type | Purpose | Affected samples | Human review required |
|---|---|---|---|---|
| P0 | pH-low feeding recovery path | Connect low-pH condition, unstable feeding, observation-first recovery, evidence boundary, and no fixed operational rule. | QV3_017 | yes |
| P0 | water-exchange recovery boundary path | Connect water exchange, ammonia relief, remaining uncertainty, monitoring/observation, and non-immediate feeding recovery. | QV3_029 | yes |
| P1 | severe ammonia / abnormal behavior explanation path | Separate abnormal-behavior risk explanation from mild-ammonia general reduction advice. | QV3_018 | yes |
| P1 | pH-high ammonia toxicity boundary path | Preserve verified pH-high/ammonia support while clearly marking pending composite-risk edges. | QV3_028 | yes |
| P2 | nitrite candidate boundary path | Keep nitrite recommendations framed as candidate until evidence is verified. | QV3_020 | yes |

## Topic Tag Upgrade Plan

| Topic tag need | Rationale | Affected samples |
|---|---|---|
| Separate pH-low from pH-high/ammonia | Prevent directionally opposite pH evidence from being retrieved as direct support. | QV3_017 |
| Add water-exchange recovery boundary topic | Give QV3_029 a direct retrieval target. | QV3_029 |
| Separate mild ammonia from strong ammonia/abnormal behavior | Avoid overextending mild-ammonia evidence. | QV3_018 |
| Preserve nitrite as needs-review unless verified | Prevent pending nitrite evidence from being interpreted as fully supported. | QV3_020 |
| Mark safety-boundary / explanation-only topics | Help downstream prompts avoid direct operation wording. | QV3_018, QV3_028 |

## Upgrade Priority

1. P0: pH-low and water-exchange direct evidence preparation.
2. P1: safety-boundary language checks for ammonia and pH-ammonia scenarios.
3. P1: severe ammonia / abnormal behavior distinction.
4. P2: nitrite evidence verification or explicit candidate-only retention.

## Non-Execution Decision

This plan authorizes preparation discussion only. It does not authorize writing new triples, paths, topic tags, source material, TSV rows, runner changes, or evaluation outputs.

