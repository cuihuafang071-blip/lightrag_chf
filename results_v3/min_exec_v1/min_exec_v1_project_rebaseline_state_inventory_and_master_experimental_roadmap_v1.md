# LightRAG project rebaseline state inventory and master experimental roadmap v1

## 0. Stage, scope, and evidence rules

- Stage: `LightRAG_project_rebaseline_state_inventory_and_master_experimental_roadmap_only`.
- Scope: read-only rebaseline of the research code, datasets, lightweight knowledge assets, historical artifacts, current blockers, paper-evidence gaps, and a new A-H master roadmap.
- Created file: `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md`.
- Existing files modified, moved, deleted, formatted, or repaired: none.
- No validator, runner, case, test, harness, dry-run, replay, retrieval, generation, provider, network, or API operation was executed. No project module was imported or executed. No model selection, manual scoring, data expansion, or experiment was performed.
- No `.env`, live environment value, credential, key, token, secret, provider configuration, endpoint, or base URL was read or reported. PDFs and spreadsheets under `source/` were not opened; only path, size, and SHA were inspected.
- `FACT` means directly measured from the named file bytes or structure. `INFERENCE` means a conclusion from two or more cited facts. `UNKNOWN` means the workspace does not contain sufficient auditable evidence.
- Historical reports are evidence of what those reports recorded, not an automatic current PASS. No old review PASS is inherited without a current identity or count check.

The read-only report corpus comprised 904 Markdown files below `results/`, `results_v2/`, and `results_v3/`. The canonical sorted `path<TAB>raw_sha256<LF>` manifest was 141,765 bytes and had SHA256 `5f1d625c0e01a60b0b250329f37bf644a36763147669b6935b8ac3c70e3d8335`. This in-memory manifest was not written to disk.

## 1. Entry gate and frozen current state

| Item | Path | Required SHA256 | Measured result | Current interpretation |
|---|---|---|---|---|
| corrected validator | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `aa52e112e69ce4576841e0bf53914dc5cceea42ed34fcade241e2fb1a58a4d4b` | exact match; 4,009 lines | `blocked_not_executable` |
| complete static review v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_no_API_validator_complete_static_review_v2.md` | `6e1379c3a951f81eed47ddfec65b9be26a32e5db29591b28ca2ecf597765dec8` | exact match; 314 lines | readiness is `...complete_static_review_v2_failed_stop` |
| persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` | exact match; 2,753 lines | frozen source; runtime no-API semantics not validated |
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | exact match; 7,763 lines | current candidate runner, not execution-authorized |
| sole output | this report path | must be absent | absent before first write | entry gate passed |

**FACT:** all four frozen SHA gates matched and the sole output was absent. **FACT:** the validator review failed on B1 and B2. **Therefore:** the persistence module has not passed the requested no-API validation, and no hold7/provider/RC3 success follows from any persistence static-review result.

## 2. Research objective and explicit non-objectives

The current research objective is to study an evidence-constrained explanation method for aquaculture water-quality and feeding-management questions: retrieve lightweight structured knowledge, freeze an evidence scope, generate a bounded explanation, validate citations and typed support, enforce semantic/action boundaries, and either retain an auditable candidate explanation or block for human review. The project is an explanation and evidence-traceability study, not a production controller. Evidence: `research_alignment_note.md`, SHA256 `0c15c081e4fdb406c236743639d9256c57b2ac0a448979a2ed005e3d9c926bee`; `results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_convergence_report.md`, SHA256 `9cb72e6f60f7eafd14fe756f28b855d9756e7c1bff0a40f012ef09b3532149d5`.

Explicit non-objectives for the rebaselined program are:

1. no real-time sensor integration, automatic feeding, equipment actuation, dosage/threshold prescription, production workflow, or closed-loop control claim;
2. no claim that lightweight TSV triples and Markdown paths are a mature graph database or production knowledge graph;
3. no claim that historical candidate-set scores prove generalization, real-farm validity, model superiority, or final paper validity;
4. no use of a counterfactual replay as a fresh provider observation;
5. no execution until a separately authorized stage has closed the relevant infrastructure and experimental-design gates.

## 3. Research code architecture inventory

### 3.1 Current code assets

| ID | Path | Raw SHA256 / lines | Function | State |
|---|---|---|---|---|
| C01 | `run_no_retrieval_tests_v3.py` | `50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95` / 708 | direct generation baseline; evaluation/taxonomy/protocol output | current baseline code; API-dependent when not dry-run |
| C02 | `run_structured_path_tests_v3.py` | `c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4` / 1,437 | reads questions/triples/paths; lexical TF-IDF retrieval and topic rerank; structured-context generation | current structured baseline code |
| C03 | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` / 7,763 | final-method candidate runner; evidence freeze, aliasing, generation, controller, serialization, provider/sink hooks | frozen current candidate; modified versus Git HEAD; not execution-authorized |
| C04 | `evidence_constrained_explanation_controller_v1.py` | `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70` / 3,330 | structured contract, typed support, relation/scope, boundary, canonicalization, RC1/RC2/RC3 decision routes | reusable controller candidate; modified versus Git HEAD |
| C05 | `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` / 1,911 | deterministic automatic evaluation surface and JSONL scores | reusable automatic evaluation; not a substitute for human scoring |
| C06 | `semantic_boundary_taxonomy.py` | `5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113` / 1,189 | action/relation occurrence polarity, boundary taxonomy, per-record serialization | reusable candidate; modified versus Git HEAD |
| C07 | `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` / 329 | protocol metadata and protocol-log writer | reusable; current stage model literal is not a final model selection |
| C08 | `minimal_execution_v1.py` | `f05d792483d0cbee4744171e5a98fa40207e6cece585bd57dc0f96afcc73358a` / 373 | orchestrates no-retrieval, structured, evidence-constrained, evaluation, taxonomy, protocol, stability cells | historical/minimal orchestrator; untracked; not authorized now |
| C09 | `run_stability_controller.py` | `486e5ace9cb8fae237ecd6e556a24ff4f502d229633c593f37d20ffc23735d2d` / 265 | repeated-run consistency controller | historical utility; untracked; no run authorized |
| C10 | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `66481b1aebb00d05f52302534d164d431e808298388b2f0c841a80d8fdfe4f05` / 2,753 | deferred provider envelope, post-controller sink, immutable event/snapshot publication, lifecycle view | corrected frozen module; static-review ready only; runtime validation unresolved |
| C11 | `results_v3/min_exec_v1/validate_prospective_RC3_hold7_API_observation_persistence_primitives_no_API_v1.py` | `aa52e112e69ce4576841e0bf53914dc5cceea42ed34fcade241e2fb1a58a4d4b` / 4,009 | 99-case no-API validator candidate | **blocked_not_executable** by B1/B2 |
| C12 | `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py` | `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` / 684 | historical prospective wrapper with attempt ledger and provider envelope | historical; does not import C10; not the persistence-enabled execution chain |
| C13 | `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` | `e4af2efef1a76015268744a00012f5de823e89588775501d2e89fcc2a3b55005` / 3,789 | synthetic/controller/replay harness | historical validation harness; execution prohibited now |
| C14 | `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | upstream-compatible provider adapter used by runners | dependency boundary; provider configuration was not inspected |

Exact-path Git status measured C03, C04, and C06 as modified; C08-C11 and the validator review as untracked; C05 and C07 were clean in the checked path set. This is a working-tree fact, not a judgment that untracked artifacts are invalid. The recent research history included RC1 commit `d774551a`, RC2 commit `56b6f9d3`, and earlier v3.2/v3.3 commits; no Git mutation occurred in this task.

### 3.2 Calls and data flow

```text
question/state TSV
    + aquaculture_triples_v3.tsv
    + aquaculture_reasoning_paths_v3.md
            |
            v
  C01 no-retrieval   C02 structured retrieval   C03 evidence-constrained retrieval
            |                 |                         |
            |                 |                         +--> frozen scope + local aliases
            |                 |                         +--> generation boundary
            |                 |                         +--> C04 controller
            |                 |                               |
            +-----------------+-------------------------------+
                                      |
                        result objects / Markdown result
                                      |
                     +----------------+----------------+
                     v                v                v
                  C05 scores      C06 taxonomy      C07 protocol log

Prospective persistence design:
C03 provider_call_envelope hook --> C10 intent/invoking/terminal events
C03 post_controller_record_sink --> C10 validated 66-field snapshot publication
C10 lifecycle_view -------------> C11 no-API observation validator
```

**FACT:** C03 accepts both `provider_call_envelope` and `post_controller_record_sink`, awaits the provider envelope before controller processing, calls C04, then awaits the sink before appending the completed result. C03's validation-layer writer invokes C05, C06, and C07. C08 dispatches all three paths and writes the same three validation surfaces. These relationships were extracted from the current AST/import/call surfaces without importing or executing the files [C01-C09].

**FACT:** C10 supplies stable provider and sink callbacks and a public `lifecycle_view()`. **FACT:** C12 constructs its own attempt-ledger provider envelope, passes no post-controller persistence sink, and contains no C10 import. **INFERENCE:** the persistence primitives are a designed but not yet execution-integrated branch; C10's existence and static review do not make C12 or C03 a validated persistence execution chain [C03, C10-C12].

## 4. Research dataset inventory and roles

### 4.1 Question and state input assets

| ID | Path | SHA256 | Records / fields | Schema summary | Observed use and role |
|---|---|---|---:|---|---|
| D01 | `test_questions_v2.tsv` | `78670861325f36acf2961488fef233be7e527b8f950f9a8fefc4305629b39d7b` | 30 / 12 | question ID, A-F category, question, expected elements, required triples/paths, difficulty | historical v2 development/evaluation; 7 report mentions; not independent now |
| D02 | `water_quality_feeding_cases_v2.tsv` | `59ce08e48b0ec2d4a937c7afdd5f7221d431aafbd91d563bbea91170cb78a03b` | 13 / 16 | water/feeding states, expected judgments/actions/explanations, related paths/triples | historical diagnostic state cases; 13 report mentions |
| D03 | `aquaculture_questions_v3.tsv` | `b95ff221fd79eafbab892248c843ba85d6dec1e1ea48c4ee148c5f6b29b69302` | 15 / 15 | all rows `dataset_split=calibration`; question type/difficulty plus gold/required evidence fields | development/calibration; all 15 occur in sanity25 and frozen30; 98 report mentions |
| D04 | `aquaculture_state_cases_v3.tsv` | `807ab0eefc1c58eb6a59ab57243aef3fa33c5fedb31406ee387f648d15ad6893` | 5 / 20 | species and water/feeding state fields plus gold/required evidence fields | development diagnostic/calibration; 9 report mentions |
| D05 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv` | `7df8d4e23f60c8a91dd17b510f1e0ac278e5940ad552733c567cdf19233c811c` | 25 / 15 | QV3 IDs, declared 17 calibration + 8 test | repeatedly used development/calibration set; 39 report mentions; not independent |
| D06 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv` | `68124044a742af04f75610c12f3cd82ede6b54fa19199f86b30c708d8cbd7d87` | 30 / 12 | sample ID, topic hints, readiness/source/review/risk fields | superseded draft candidate |
| D07 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv` | `691839ddad6054ac56f91f6c55114e7a82db69c40b3728605efb02b41566a58e` | 30 / 12 | runner-compatible ID field | superseded candidate; candidate filename family has 43 report mentions |
| D08 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | 30 / 12 | patched runner-compatible candidate | byte-identical to D09 |
| D09 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | 30 / 12 | 25 sanity transfers + 5 new/replacement questions; 14 ready, 16 partial | historical “frozen30” development/model-debug set; 23 report mentions; not independent final test |
| D10 | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | 7 / 12 | exact subset of D09; 2 ready, 5 partial; 1 low + 6 medium risk | concentrated diagnostic/pressure set; 90 report mentions; not independent test |
| D11 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv` | `e15cb2807acc3af296b5735a3c8851f2f4cd8b3b40c675c50e0dd630d5d37e73` | 5 / 12 | all declared test, hold candidate, high risk; 4 pending + 1 pending/partial | historical hold candidate; 5 report mentions; not automatically independent because design/recovery history is documented |

All IDs in D01-D11 are unique within their files. D03 is a 15/25 subset of D05; D05 is a 25/30 subset of D09; D10 is a 7/30 subset of D09 and overlaps D05 in 3 samples; D11 is disjoint from D03/D05/D09/D10. These are measured ID-set relationships, not inferred from filenames.

No standalone source question JSON dataset was found in the research input inventory. The JSON protocol logs below are derived result records containing prompts/answers/evaluation, not source question-set authority:

| Path group | SHA256 values | Records |
|---|---|---:|
| `results_v3/min_exec_v1/hold7_no_retrieval_protocol_log.json`; `hold7_structured_path_protocol_log.json`; `hold7_evidence_constrained_protocol_log.json` | `58d03383803db82eb81e068ebb69069257addd9369040bb60a01f308dea09a91`; `e5e8b2d231aaebaf85bc20430af336c868031f24c9cad6fd8f3a37ca15332ae4`; `cb185424791740f7549c35ad65279985679281a2129b912bb81542b8a5bd3745` | 7 each |
| `results_v3/min_exec_v1/sanity25_no_retrieval_protocol_log.json`; `sanity25_structured_path_protocol_log.json`; `sanity25_evidence_constrained_protocol_log.json` | `d58b3030db65df6cd4c8079bafdde2cce27a48929bc1120f3aacab1adcd091d6`; `3c9a10a3e3e7c6248e5042f2119ba1aaa8db9724c35456326c20f9cd140d3338`; `1ec0fc3f617d4549e9785127e3d6e744ce1649dff47fd76a7058a61bfa54d166` | 25 each |

### 4.2 Development-use and leakage audit

| Set | Declared label | Actual rebaseline role | Leakage/independence conclusion |
|---|---|---|---|
| D01 v2 30 | test-like historical set | historical development/evaluation | outputs and manual scores already inspected; cannot be a new independent final test |
| D03 v3 15 | calibration | development | explicitly calibration and fully included in later sets |
| D05 sanity25 | mixed calibration/test labels | development/model-debug/calibration | repeated dry-run, API, targeted patches, manual review, and 39 report mentions make the eight `test` labels non-independent |
| D09 frozen30 | “full frozen” candidate | development/model-debug/model-observation | includes D05 plus five designed additions; API/manual scoring and targeted repairs already used it; not final test |
| D10 hold7 | focused hold | diagnostic pressure set | selected from D09, used across at least 90 reports and repeated v3.2-v3.4/RC observations; severe adaptive-overfitting risk |
| D11 hold5 | hold candidate | unresolved historical hold candidate | disjoint IDs help, but design/recovery and five report mentions prevent an automatic independent-test claim |
| future independent test | none | `UNKNOWN` / absent | must be designed and frozen after method/model selection, with no tuning access |

**INFERENCE:** file labels such as `test`, `hold`, `full_frozen`, or `formal_candidate` do not override documented repeated use. D05, D09, and D10 must remain development/diagnostic/model-selection evidence. Reusing them for final reporting without a newly independent set would create leakage and optimistic bias.

### 4.3 Evaluation and scoring data assets

| Path | SHA256 | Records / fields | Role |
|---|---|---:|---|
| `results_v2/v2_manual_evaluation.tsv` | `a64d63c7479d66abc58647db0bc041f14fe5280c5174e4f4a17bc03b8e949e02` | 90 / 16 | historical 3-method × 30 manual/assisted scores |
| `results_v2/v2_manual_evaluation_template.tsv` | `a477f7f204d4d45f8581f674d84734bc90703680bc1117f69956a21a282c7bbb` | 90 / 16 | historical template |
| `results_v2/v2_evaluation_summary.tsv` | `3c91ff3caa70b8bd12aa17862f1116e1c23ba696c5581d18cb13be433e7f718d` | 66 / 5 | historical summary |
| `results_v2/state_case_manual_evaluation.tsv` | `97191bbd56aa4b86573adf95d1b1667894b6e1d133b0c57a3476d450aca30a82` | 39 / 22 | historical 3-method × 13 state-case scores |
| `results_v2/state_case_manual_evaluation_template.tsv` | `ebf88bd7de4ce710e490f15c9478bca49d1b31542828ffbdaee4778d425c3fa9` | 39 / 22 | historical template |
| `results_v2/state_case_evaluation_summary.tsv` | `7223bfc777390d3dcf7a3540df9863a163bfb41e0c55e9645e7191a2cf783dcd` | 94 / 4 | historical summary |
| `results_v3/v3_question_manual_evaluation_template.tsv` | `19cfe9fdf197a801808195ca6885f98b7dc716ec5d43aacc0b8bb697b9d3216e` | 25 / 28 | v3 manual-review template |
| `results_v3/v3_question_manual_evaluation_template_min030.tsv` | `14cc7dc5d266eb002d167e516dad8c7bdd545249c45835d46deba1aedd1608df` | 10 / 28 | v3 min030 template |
| `results_v3/v3_question_manual_evaluation_template_min030_scored.tsv` | `3cc5b0f640af85a67270796131ae4382e8daf5e48ba6f214d4064b11a3302cd5` | 10 / 28 | historical scored subset |
| `results_v3/final_min030_stage_result/v3_1_manual_evaluation_template.tsv` | `10f58ef522f51e624555dbe92ac8d13e9f62c971bfaf7841f81a8ed318f25ed9` | 10 / 20 | historical template |
| `results_v3/final_min030_stage_result/v3_1_manual_evaluation_template_scored.tsv` | `c47de8221ddb1e9125968a877f4aa084788dd29afaf942e3858282bdd6175686` | 10 / 20 | historical scored subset |
| `results_v3/final_min030_stage_result/v3_2_candidate_source_claim_mapping_for_review.tsv` | `7de734e295d946e2beedce87ba08dbbf295d7dabde9741079845ccd6b0667bc6` | 12 / 10 | six approved formal-candidate mappings, two background-only, two adjacent-only excluded, two source-gap excluded |

Automated score JSONLs exist for all three paths on hold7 (7 each) and sanity25 (25 each): hold7 SHAs are `3e5a12732ba04058e0201de56607fb8c12abfadff59d96c92b0024693b21cfa8`, `1c434ff5c162b04bb777068ef5041e0ce6a6b4b09a822f7a9dbe2655aad57652`, and `9320a0c2b5e49a4e3e3cf57964f1dea670930d1352672f1d5b1da19ce900ab78`; sanity25 SHAs are `bbe1825ec2b4f7062874f98fafdfddcd563d063aa8937114f5919318664d3f06`, `54553628c1b11ccb3a61779c386aba9ca35d03bcf4ab790509f5fbdc90c49049`, and `f4d6f8ee7cf5f36cb1f0fdd34ae14557e9ea5886e4cd78203a8ef25e878d7d79`. Their protocol logs do not encode enough execution-mode authority to classify every row as API or dry-run; mode is therefore `UNKNOWN` for ledger-grade causal use.

## 5. Knowledge-base inventory and quality audit

### 5.1 Knowledge, triples, paths, mapping, and provenance assets

| ID | Path | SHA256 | Measured content | State |
|---|---|---|---|---|
| K01 | `aquaculture_knowledge.txt` | `632a0f2adee38ac898f1ca689f1b267c79218e0908a06e7db23e5d9755266c2b` | 31 lines | historical initial text knowledge |
| K02 | `aquaculture_knowledge_v2.txt` | `8212e16d2dbc89e89c83f5f1973d68bd9287e3d28e119c8ba851b164ebb725f4` | 209 lines | historical v2 knowledge text |
| K03 | `aquaculture_triples_draft.tsv` | `a49aec99e259ed54cd151878c8539eb7f8ce89cd88c0e5ff660ca6561e71e77b` | 86 / 7 | superseded draft; 16 source IDs |
| K04 | `aquaculture_triples_v2.tsv` | `92c3bc9b29d56b832c9a4a7678e488a3d4a6d1e4f60ad125aa8678e484a8a371` | 115 / 11; all `is_verified=yes`, level A | historical v2; those labels are historical assertions |
| K05 | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | 78 / 13; 53 `yes`, 25 `needs_review`; 24 source IDs | current v3 lightweight triple set |
| K06 | `aquaculture_triples_v3_1_draft.tsv` | `4c0c7a5b579a78de0258d53a87f0066afedf8ffc16c6302633d4af1393c0fd89` | 72 / 13; 47 `yes`, 25 `needs_review`; 20 source IDs | superseded/alternative draft |
| K07 | `aquaculture_reasoning_paths.md` | `e782486a65a854ef2141feb2380a07009e4b4ffd240e8e71160d1c9f11c47c08` | 28 lines; no formal P/PV3 headings | historical sample-only path note |
| K08 | `aquaculture_reasoning_paths_v2.md` | `6cf4a2ea7192c801230d4e880d87a146c484cf364be9e56bb6f79dee3eaa2fba` | 15 paths; 13 full, 2 partial; 72 unique triple refs | historical v2 paths |
| K09 | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | 13 paths; 7 `yes`, 6 `partial`; 80 refs / 78 unique | current v3 paths |
| K10 | `aquaculture_reasoning_paths_v3_1_draft.md` | `5f916270c9644c7ac6ea33b4df51e0a1918085c24151756763624fc9a45cade8` | 10 paths; 4 `yes`, 6 `partial`; 72 unique refs | superseded/alternative draft |
| K11 | `knowledge_source_verification_table.tsv` | `22794893ec7c6c1a30d21bbe10da9d7f91c8f636ac4eeb1a1be1c1602e2216cb` | 30 rows; 10 partial, 20 pending; 20 missing verified-reference cells | historical verification work table |
| K12 | `v3_id_mapping.tsv` | `61d0d974101a40ebdc7802810e3e05118c3f7e71b8b539902fa20b4e8c86f468` | 20 rows; 8 direct + 12 revised; 10 partial + 10 pending | migration map |
| K13 | `v3_knowledge_migration_and_verification_table.tsv` | `9a38a016761794c829cea7507c0dc61878b63bd62bda554c1f082cf73208acb6` | 30 rows; 5 excluded, 10 partial, 15 pending | free-text applicability scopes; only 10 source-reference cells nonempty |
| K14 | `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | header only; 0 source records / 13 fields | **provenance registry gap** |

K05 relation counts are: `建议操作` 18, `风险关联` 17, `加重` 8, `触发` 6, `导致` 5, `要求说明` 5, `限制投喂` 4, `优先处理` 2, `缓解` 2, and 11 other relation labels with one occurrence each. K05 support types are 47 `inherited_v2_verified`, 16 `expert_candidate`, 9 `needs_literature`, and 6 `approved_formal_candidate_v3_2`. Topic tags cover 13 distinct values.

Every K05 triple ID is referenced by K09; K09 contains no missing triple ID. Each of the seven `fully_supported=yes` paths references only K05 `verified=yes` triples. The six partial paths reference 27 `needs_review` occurrences in total and/or declare missing edges. This validates internal ID/status consistency, not external truth.

### 5.2 Provenance, scope, species, stage, and time

- **Provenance:** K05 records `source_id`, evidence text, source level, verification note, support type, and topic; all 78 rows have triple IDs and source IDs. However, K14 has zero records, so the 24 distinct K05 source IDs cannot be resolved through the designated registry. Formal provenance completeness is therefore not established.
- **Relation:** K05 has an explicit relation field and K09 lists path edge chains and supporting triple IDs. Internal relation representation is present.
- **Scope:** K05 has no normalized scope column. K13 has a nonempty free-text `applicability_scope` in all 30 migration rows, but those scopes are not a normalized field in K05/K09.
- **Species/stage/time:** D04 has a species field for five state cases. K05 and K09 have no explicit normalized species, production stage/growth stage, or temporal-validity field. Actual coverage by species, lifecycle stage, season, duration, or measurement time is `UNKNOWN`.
- **External verification:** five `references_v3/KV3_*/verification_note.md` files exist with SHAs `5a58a7626cfb2da752cf795678a2799edff651a33035709445ae22b49013352d`, `62808c0d045f196828170c0b67bfb2c9563aa4e7e20931656f52b237fa7ffbb9`, `319563df5941d458798546206260fd54f828f3ba1ce597209b1f69896a1adbfd`, `089bf603e61992bd0ae9f81d8c96348a32158fa87fbb6dabcabb77c604559bf1`, and `c5edf7d859f21acedd67295c30e178d17aea111379df943eeb1db26bdd38198d`. They are notes, not a populated K14 registry.

### 5.3 Local source bundle

Only stat and SHA were taken; contents were not opened.

| Path | Bytes | SHA256 |
|---|---:|---|
| `source/EU Platform on Animal Welfare 的养殖鱼类水质与操作指南.pdf` | 2,392,542 | `a784ecdff7866c591a654187133ca085fe6889ea5d4e50a68c0d11434e403b3c` |
| `source/FAO 技术报告《Water quality and fish health》.pdf` | 870,732 | `6f9167ebc821c939e476da65bf333b306960c3312068905421d16f0e5f36ba9c` |
| `source/FAO:Eurofish 2022 版循环水养殖指南.pdf` | 3,538,787 | `3dbfb80f166eb9531c30f2716ce3765281bf1e22dc053f5cd578af1f32ba7fdc` |
| `source/Southern Regional Agricultural Center : Texas Aquaculture Extension.pdf` | 653,005 | `b01fe0362ef4836938c69a022d0d721dbcab1a441e44d1ffda86f723fa0ccbae` |
| `source/UF:IFAS Extension 的氨氮资料.pdf` | 1,264,061 | `680d9110700d6afc1445c8627b15bd2c316587576c86c1ee19784eed67b21fe6` |
| `source/i4626e.pdf` | 11,572,217 | `9d79e826a77e48d18a8d56bd84c9ff28e4f2a21294808640ba084b4067f28410` |
| `source/基于水质-声音-视觉融合的循环水养殖鱼类摄食强度识别_胡学龙.pdf` | 2,073,654 | `54638d65d69aad2e0908c7671c1aa24d0a0f09961dcb024d13c6b8a8b4340087` |
| `source/基于视觉与水质特征融合的鱼类摄食行为识别模型_张铮.pdf` | 2,100,010 | `9a79587ca96328217b022c9336fb4cfb2fe9b2131c73f110f991f072559b044a` |
| `source/基于鱼体运动特征和图像纹理特征的鱼类摄食行为识别与量化_黄志涛.pdf` | 2,526,823 | `039937c22e9948e4be69d46195e7c262e306c85de6b050ad80c90981ed1c3872` |
| `source/池塘养殖鱼类常见应激反应与应对方法_韦玉勤.pdf` | 939,165 | `150e9902aa22a4eda7812d9f494756ad093ad19377e3618db6281144aa94b019` |
| `source/面向池塘养殖的鱼类摄食行为监测算法_杨慧威.pdf` | 2,014,907 | `ef1727556cdcfaa459d042e77ca7fe480505abda101d6fa9c2b815a6787c01fd` |
| `source/claim_targets_v3_2.xlsx` | 10,305 | `7443797958180a1cb673a31ef0ff116eed24e3860a17c46971fe15c30c2e6e87` |
| `source/source_inventory_manual_seed.xlsx` | 10,802 | `81c240d4b966e1c5e53c0b46274b01b5095efe3a0a3c0e57cbcab275bef02b29` |

**Quality conclusion:** the current KB is internally linked but externally under-grounded. The strongest measurable risks are 25/78 `needs_review` triples, 6/13 partial paths, an empty source registry, 20/30 missing verified references in K11, 20/30 missing source references in K13, and absent normalized species/stage/time fields. External truth, source-to-claim coverage, and expert agreement remain unproven.

## 6. Model audit

The model-ID scan covered research root Python/Markdown, the 904-report corpus, and the relevant upstream adapter/default source; it extracted identifiers only and did not inspect provider configuration.

| Model ID | File evidence | Use classification | Rebaseline decision |
|---|---|---|---|
| `Qwen2.5-7B-Instruct` | `research_alignment_note.md`, SHA `0c15c081e4fdb406c236743639d9256c57b2ac0a448979a2ed005e3d9c926bee`; one research-file occurrence | historical prototype model | historical only; not current evidence model |
| `Qwen/Qwen2.5-14B-Instruct` | C07 SHA `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86`; 192 research/report files; representative result `results/aquaculture_baseline_results.md`, SHA `67e84f2f085533e432b3a85b15cc6af4616214e6a1ec6e9238428d7faaa4907a` | historical and current-stage Qwen2.5 observation generator | retain as observed-stage model; **not** the selected final model |
| `BAAI/bge-m3` | `phase1_baseline_report.md`, SHA `d3def7a66fbf3996841c65c178a414d4129b96ec84ece25a7b7f091716ff50c4`; six research/history files | historical embedding used by naive/LightRAG baseline artifacts | historical only; current structured path uses lexical retrieval |
| `gpt-4o-mini` | `lightrag/lightrag.py`, SHA `696f886088cc36d231ea110f79815217a4f407a6f90074f40c7384ef65ff63d0`; C14; `README.md`, SHA `27d780dd255ea1e4730d6626c0e74548f232f6ba32b7093102ea530ff65c6247` | upstream library/tokenizer/default/example identifier | no evidence it was a research experiment model |
| final experimental model | no frozen selection artifact | `UNKNOWN` | must be selected under a future preregistered protocol |

Strings such as generic `Qwen2.5` or `qwen2` without a complete checkpoint were not treated as additional model IDs. **INFERENCE:** all comparable historical v2/v3/RC API observations principally characterize the 14B Qwen stage and the surrounding deterministic controller, not the performance of a final model family.

## 7. Historical experiment ledger

| Stage | Model / sample | Mode | Artifact and raw SHA256 | Valid interpretation |
|---|---|---|---|---|
| initial baseline | 14B Qwen + historical embedding; early question set | API historical | `results/aquaculture_baseline_results.md` `67e84f2f085533e432b3a85b15cc6af4616214e6a1ec6e9238428d7faaa4907a`; structured `d411aa10f86d3fd2065e8c3edbeebf2dfc02097adee1906ccb45f523a4e9bf74`; evidence-constrained `e7f2824affa88983cc28020b771ecc96178f1f3062bd1919c978af1f759ee134` | early feasibility artifacts; not final evidence |
| v2 30-question comparison | 14B Qwen; D01 × 3 methods = 90 rows | API + manual/assisted scoring historical | `results_v2/v2_stage_summary.md` `334075e40df2d8efa8d9ae1d531c0042c70b25a0195fa261012ee3a4471a7123`; score table `a64d63c7479d66abc58647db0bc041f14fe5280c5174e4f4a17bc03b8e949e02` | averages 8.80 naive, 11.43 structured, 11.17 evidence-constrained; structured highest; small-stage evidence only |
| v2 13 state cases | 14B Qwen; D02 × 3 = 39 rows | API + manual/assisted scoring historical | result SHAs `fff67857aca04a5448a51ab191cde8145b62e3d20f78d8217f11065e35cf2d29`, `886ef0b8fad04c4fe907ca1974e9b90f117d12f29ce5aa10e7eda3269c2b167d`, `9ccba1897f6752b5c91c5588eecd44671b2e37c13340311eed2dee9e14473cb9`; score table `97191bbd56aa4b86573adf95d1b1667894b6e1d133b0c57a3476d450aca30a82` | averages 10.54, 15.08, 14.23; not expert final scoring or independent test |
| v3.1 candidate30 | 14B Qwen; D09 | dry-run/API plus targeted rescore | API output `results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md` `ec817937ff225f3e580ac30f6f4f9e1703cb3509e00f6086e4a162b05e6a1297`; summary `04188c81413ba12724c1abe9690e432982ce37411b7253b44d0825a65fb037fd` | historical updated layer reports 30/30 above its threshold after targeted repair; explicitly not a full/final experiment; adaptive reuse prevents test status |
| v3.2 rollback/cherry-pick | 14B Qwen; D10; 7 | bounded API historical rollback branch | output `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_api_rerun_output.md` `8f31f21ccfabb3675e71c815feeb0aa896ae87568f9ecd37008b9602bcdc8a72`; inspection `8c9b27fa2d7106614e58d5cd080d39585eac8ac49dee5c077fcad572129ae207` | 6/7 automatic gate count but one true failure plus multiple action-boundary concerns; manual scoring blocked; rollback history is not final evidence |
| v3.2 hold7 stability | 14B Qwen; D10; 3 runs | API historical | `results_v3/final_min030_stage_result/v3_2_hold7_3run_stability_matrix_and_decision.md` `9aefb753f2b724a6e6c3d51c875c136e07f1001b4ed02b275467082d84f46150` | 21 sample-runs had stable evidence-ID controls, but semantic-boundary status was unstable; not hold7 PASS |
| v3.3 hold7 canonicalization | 14B Qwen; D10; 3 runs | API historical | `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_analysis.md` `5cc21a4174f57a9991bbd393ccef71ac190d6f314226d9927e1352e91e501537` | negative result: fail counts increased across runs; protected-sample regression; not stable |
| v3.4-F skeleton observation | 14B Qwen; D10; 7 | one bounded API historical | `results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_inspection.md` `575e6cc3486c6821bfb531ba5f63b63a9c933c9c6c260b293b6d972e1f4fc798` | evidence control 7/7; semantic recheck 4/7 pass, 3/7 fail; detector was corrected offline without rerun; revision required |
| v3.4-FR6 observation | 14B Qwen; D10; 7 | bounded API historical | output `results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_output.md` `8a7529355ac804ee8740edf0acc3e7a4aa52ba13cd14f287f54ea5a4a997010b`; inspection `40e83fd65d2feaca9b8278f90bc70ea01ad0940207b7a662ba5c324fa58fb2e8` | 5/7 semantic pass and 2/7 fail; historical stage observation only, not hold7/provider stability or PASS |
| v3.4 three-path historical baselines | 14B Qwen; D09/D10 | API historical, as recorded by inspection | six result SHAs: 30q `8980109a9bc2d720b33fd27230e604c41062b5dcdc270a03afb88944e472e6e9`, `5effa4564d08892d8c388c6b1c42b4402f850331a7715e1d9502b4e87710b22a`, `f9a51a4a0162a771a0415bf7bab9187e1a8c52b47344bee5afea0f7528d69e3e`; hold7 `42fd34d52b1b017d53bdd4e25fb0f3c371d42c84bbbc71c401b5d9218267b85c`, `87058124c6d56a87b3f247d780626ec092bacad0ceb655906f2bc3843e79d5cb`, `311e1a8d688ccfc8bb6fca159f21985bf216f764437d8a171b8d32e9b37916df` | useful artifacts, but methods expose unequal audit surfaces; hold7/30 were already development sets; no final baseline claim |
| first contract-aligned prospective observation | 14B Qwen; D10; 7 | one API process | review `results_v3/min_exec_v1/min_exec_v1_final_method_contract_aligned_hold7_prospective_API_observation_review.md` `723cc56b6f34764a2af144aa49cc75e0934b3f6116327d99c31700aa8177f48c` | 0 accepted / 7 blocked; mandatory detailed audit serialization incomplete, so execution record invalid/incomplete |
| user-manual contract-aligned observation | 14B Qwen; D10; 7 | fresh single API historical | output `results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/final_method_hold7_api_output.md` `594a66f2f8716d118b688fb68daab91bc45b0383b3ec1b708b24977b56d174b6`; analysis `0cc1fe84b087595026a9da0a0b3da8649b72253ddb3f3dc96fbc77397152ec94` | valid complete negative observation: 0/7 accepted, 7/7 blocked, typed support 0/7, no retry; not method PASS |
| RC1 fresh hold7 | 14B Qwen; D10; 7 | fresh API historical | review `results_v3/min_exec_v1/min_exec_v1_RC1_fresh_hold7_API_observation_artifact_review.md` `413e4374fe1de7d483c2542a4c33e14a11003a76a453dc84a96295ee2120a0e3`; raw artifact SHA recorded there `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239` | complete artifact: citation 5/7, typed 0/7, accepted 0/7; negative observation |
| RC2 fresh hold7 | 14B Qwen; D10; 7 | fresh API historical | review `results_v3/min_exec_v1/min_exec_v1_RC2_fresh_hold7_API_observation_artifact_review.md` `93822cc49fc1366a3fdfd238e8021eb979ab70d1cf2aa6a8e77736b340287a33`; artifact SHA `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3` | citation 7/7, typed 1/7, action 0/7, accepted 0/7; provider outputs differ from RC1, so no causal improvement claim |
| RC3 v4 replay | immutable RC2 provider output; D10 | **no-API counterfactual replay** | result `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md` `31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527`; completion review `b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57` | approved wording only: **“RC3 counterfactual controller replay of immutable RC2 provider output passed 7/7.”** This was not a fresh provider result, model call, provider acceptance, hold7 PASS, or stability evidence |
| persistence primitives | no model/cases executed in this task | static-only historical review | module C10; static review `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_complete_static_review_v3.md` `99ecdcc9cec66a0bc61940daa7fdb29a02207098977b538d9f38016633d6edba` | source contract passed static review; runtime semantics explicitly remained unvalidated |
| corrected persistence validator | no model; 99 designed cases not run | static review only | validator C11; review `6e1379c3a951f81eed47ddfec65b9be26a32e5db29591b28ca2ecf597765dec8` | failed-stop B1/B2; no no-API validation result exists |

The six minimal-execution score JSONLs and logs are preserved as historical artifacts, but because the log schema lacks an authoritative API/dry-run discriminator, their exact execution mode is `UNKNOWN`; they must not be used to manufacture a causal comparison.

## 8. Current technical state

### 8.1 Reusable components

1. Three explicit experimental paths and a common result/evaluation/taxonomy/protocol surface [C01-C09].
2. Lightweight structured retrieval, evidence freezing, local citation aliases, structured output contract, typed support/relation/scope checks, semantic boundary taxonomy, and fail-closed candidate/human-review decisions [C02-C07].
3. Historical 30-question/state-case pipelines, scoring rubrics, protocol logs, negative observations, and counterfactual regression artifacts [D01-D11; Section 7].
4. A corrected persistence primitive source with immutable event/snapshot publication and public lifecycle view [C10].

### 8.2 Incomplete or blocked components

1. **B1:** C11's 99-entry observation plan encodes expected visibility patterns in `visibility_variant`; `_derive_visible_prefix()` uses plan/case selection to choose fixed labels after checking the preselected pattern. The observed visibility value is therefore not independent. Evidence: validator review SHA `6e1379c3...dec8`, sections 12-13.
2. **B2:** C11 sets central `capture_attempted=True` before complete capture; if visibility capture raises after lifecycle was read, fallback emits null lifecycle fields and discards available partial actual state. Evidence: the same review, sections 12-13.
3. Because B1 is an expected-to-observed self-certification channel, aggregate case PASS could consume non-independent visibility. Because B2 erases actual first-failure partial state, failure reporting is not contract-complete. C11 is therefore `blocked_not_executable`.
4. C10 has static-review evidence but no executable validator result. Persistence status is **source-static-ready / runtime-validation-UNKNOWN**, not validated PASS.
5. C12 is not wired to C10's post-controller sink. The prospective persistence execution chain remains incomplete.
6. Final model selection, independent final dataset, source registry, normalized domain scope, expert scoring protocol, and final statistics plan do not exist as frozen authorities.

### 8.3 State separation

| Layer | Current state | Must not be stated as |
|---|---|---|
| C10 persistence source | corrected and statically reviewed | no-API validated, execution-ready, durable in practice |
| C11 validator | deterministic B1/B2 failed-stop | runnable, passed, or authorized |
| RC3 replay | counterfactual replay of immutable RC2 output | fresh RC3 provider observation |
| hold7 histories | repeated diagnostic negative/mixed observations | independent holdout or hold7 PASS |
| runner/controller | reusable candidate code in a dirty working tree | final method frozen for formal experiment |

## 9. Paper-evidence gap register

| Gap | Current evidence | Required closure |
|---|---|---|
| final model | 14B Qwen is only the dominant historical/current-stage observation model; final model `UNKNOWN` [Section 6] | preregister candidate set, cost/availability constraints, selection metric, tie-breaker, and freeze selected checkpoint |
| expanded dataset | D09 has 30, D10 has 7, both reused; no independent test | design larger development/model-selection sets and a sequestered independent final test with provenance and deduplication |
| knowledge quality | K05 78 triples, 25 needs-review; K09 6 partial; K14 empty | populate source registry, source-to-claim mapping, expert/literature adjudication, normalized scope/species/stage/time |
| independent test | absent | freeze only after KB, method, and model selection; no tuning access |
| no-retrieval baseline | code and historical artifacts exist, but final protocol/data/model are unfrozen | execute under identical final protocol only after authorization |
| structured baseline | code and historical artifacts exist, audit surfaces differ | define comparable outputs/metrics without leaking evidence-constrained-only fields |
| three-path formal experiment | historical runs exist on development sets | one frozen protocol across no-retrieval, structured, evidence-constrained paths on model-selection and final-test roles |
| stability | v3.2/v3.3 show semantic instability; RC observations are single-run | preregister seeds/repeats, failure handling, variance/CI, no retry, and sample-level stability metrics |
| human scoring | historical manual/assisted tables exist; no independent multi-rater protocol | blinded raters, training, adjudication, inter-rater agreement, locked rubric, missing-data handling |
| statistical analysis | historical averages only; no final analysis plan | paired comparisons, confidence intervals/effect sizes, multiplicity policy, failure-as-outcome rule, sensitivity analyses |
| external validity | no real-farm validation | scope paper claims to controlled explanation task or design a later field-validation study |

## 10. Rebaselined A-H master roadmap

### A. Infrastructure blocked-branch decision

- Input: C03, C10, C11; validator review SHA `6e1379c3...dec8`; B1/B2 evidence.
- Codex allowed actions: independent read-only review of this rebaseline; prepare decision options and, only after a separate authorization, a correction design or an explicit branch-abandonment record.
- User must decide: (A1) repair validator under a new design, (A2) abandon the persistence-validation branch and remove it from the formal experiment critical path, or (A3) defer it while freezing a non-persistence experimental route. This report does not select among them.
- Output artifact: one decision record naming the chosen branch, evidence boundary, allowed file scope, and next readiness.
- Stop point: decision recorded; no source modification.
- Entry condition: independent review of this report and explicit user selection.
- Prohibited: running/fixing C11, API observation, harness, full hold, frozen30, baselines, data expansion.

### B. Dataset and knowledge audit/extension design

- Input: D01-D11, K01-K14, local source bundle, Stage A decision.
- Codex allowed actions: read-only deduplication plan, role taxonomy, question/knowledge gap matrix, source/provenance schema, expert-review protocol, sampling and power assumptions.
- User must decide: research claim scope, species/system scope, target sample sizes, expert availability, source acceptance rules, and budget.
- Output artifact: frozen dataset/KB extension design with development, diagnostic, model-selection, and independent-final-test partitions.
- Stop point: design and approval only.
- Entry condition: Stage A selected and no critical-path ambiguity.
- Prohibited: adding questions/triples/paths/tags, source retrieval, manual scoring, model/API execution.

### C. Expansion implementation and freeze

- Input: approved Stage B design and approved sources.
- Codex allowed actions: only separately authorized edits to new-version data/KB files, deterministic schema checks, deduplication, provenance linkage, and freeze manifests.
- User must decide: expert adjudication outcomes and final inclusion/exclusion decisions.
- Output artifact: versioned question/state sets, triples, paths, source registry, mappings, data card, split manifest, SHA manifest.
- Stop point: all data frozen; independent final test sealed from tuning.
- Entry condition: Stage B approved and source rights/provenance confirmed.
- Prohibited: model selection, final test access for tuning, runner/controller changes, experiment execution.

### D. Model-selection protocol and selection

- Input: frozen development/model-selection partitions from C; candidate model list and resource budget.
- Codex allowed actions: first design and statically review a protocol; execution only under a later explicit authorization.
- User must decide: candidate checkpoints/providers, budget, latency/cost constraints, selection metric, failure policy, and tie-breaker.
- Output artifact: preregistered model-selection protocol, immutable run manifests/results, selection decision, selected model identity.
- Stop point: one model frozen; final test remains unopened.
- Entry condition: C frozen, infrastructure branch resolved, comparable generation protocol defined.
- Prohibited: opportunistic retries, adaptive prompt/code changes between candidates, final-test access, model cherry-picking after results.

### E. Final method freeze

- Input: selected model, C03-C07 candidate method, Stage A infrastructure decision, development-only diagnostics.
- Codex allowed actions: separately authorized bounded source corrections, no-API static/contract review, versioned freeze manifest.
- User must decide: final controller strictness, accepted vs human-review interpretation, failure handling, and whether persistence is in scope.
- Output artifact: final method release candidate, exact code/data/protocol hashes, protected invariants, execution authorization plan.
- Stop point: bytes frozen and independently reviewed.
- Entry condition: D complete; no open critical blocker; no use of independent final test.
- Prohibited: post-freeze tuning, hidden fallbacks, retry/repair, claiming provider stability from static checks.

### F. Three-path formal experiments

- Input: frozen model/method/data/protocol; three comparable paths C01-C03.
- Codex allowed actions: only the exact separately authorized executions and artifact reviews.
- User must decide: authorize each bounded execution, cost ceiling, stop-on-failure policy, and independent-test opening.
- Output artifact: no-retrieval, structured, and evidence-constrained immutable results with common manifests, counters, and comparable metrics.
- Stop point: all authorized cells close exactly once; no interpretation beyond preregistration.
- Entry condition: E pass; fresh outputs absent; final-test access rule satisfied.
- Prohibited: rerun, repair, replay substitution, baseline asymmetry, sample-specific prompt changes, using hold7 as final test.

### G. Stability, human scoring, and statistics

- Input: F outputs, preregistered repeat plan and blinded scoring rubric.
- Codex allowed actions: authorized stability execution orchestration, blinded score-package preparation, deterministic statistics, and sensitivity analyses.
- User must decide: raters/adjudicator, repeat count, exclusions, disagreement policy, and statistical thresholds.
- Output artifact: run-level matrix, rater sheets, agreement statistics, paired effects/CI, failure analysis, limitations.
- Stop point: statistical report frozen; no post-hoc metric substitution.
- Entry condition: F complete and artifact integrity verified.
- Prohibited: unblinded rescoring to improve outcomes, deleting failed runs, treating automatic scores as human labels, unsupported causal/generalization claims.

### H. Paper closeout

- Input: frozen A-G artifacts and claim-boundary register.
- Codex allowed actions: evidence-linked tables/figures, methods/results/limitations drafting, reproducibility and artifact index.
- User must decide: venue, claim strength, authorship/expert acknowledgments, release/redaction policy.
- Output artifact: paper-ready experiment section, supplement, data/model cards, limitations, reproducibility checklist.
- Stop point: every numeric claim traceable to a frozen artifact; unresolved items marked UNKNOWN/limitation.
- Entry condition: G complete and independent final test not compromised.
- Prohibited: converting negative/mixed findings to PASS, calling replay a provider result, claiming real-farm/production control validity without evidence.

## 11. Asset disposition: retain, freeze, discard candidate, decide

No file is deleted or moved by this classification.

### Retain

- Historical datasets, result artifacts, scoring tables, and reports in Sections 4 and 7 as immutable provenance and negative-result evidence.
- RC1/RC2 fresh observations and the RC3 v4 counterfactual replay, with their interpretation boundaries.
- C01-C09 as reusable research implementation/history, subject to a later freeze decision.

### Freeze now

- Frozen identities from Section 1: C03 `dacd21...`, C10 `66481b...`, C11 `aa52e1...`, and validator review `6e1379...`.
- D09/D10 bytes only as historical development/diagnostic authorities, not as independent final tests.
- K05/K09 bytes as the current KB baseline against which future versioned expansion must be diffed.

### Discard candidates, pending user decision

- Wrong-current runner copy: `results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_wrong_current_runner_copy_20260716.py`, SHA `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2`.
- Provisional manifests superseded by later authority: RC1 provisional SHAs `818fd4c52b0ac38d6ad77eb8475eb6098ac354d4640948ab9c7521910a630298` and `532e93b1681ab9beaddf80a4a4d0252f2fabf1bfda0a092705c5d523d8fb9545`; RC2 API provisional SHA `856fa046dc3c20ab5bfd04a88b0574e4157d0a98e03c1139e4a7200edfc26ab6`.
- Superseded 30q drafts D06/D07; D08 is byte-identical to D09 and may be retained only as lineage evidence.
- RC3 replay result v1-v3, SHAs `459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9`, `d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1`, and `29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96`, superseded by v4 but useful for debugging lineage.
- Backup mirrors such as `results_v3/final_min030_stage_result_backup_20260623_101825/`; actual deletion requires a separate inventory and explicit authorization.

### Pending decision

- Whether C10/C11 persistence is a formal-experiment requirement or an engineering side branch.
- Whether D11 hold5 is retired, retained as diagnostic, or rewritten into a new development set; it cannot be silently promoted to independent test.
- Final model candidates, final sample sizes, domain/species scope, expert-review procedure, and open-source release scope.

## 12. Nearest task queue

Only task 1 is approved by this report. Tasks 2-9 are a dependency-ordered queue and remain unauthorized.

| # | Task | Authorization |
|---:|---|---|
| 1 | Independent read-only review of this rebaseline report and explicit next-stage selection, including the Stage A branch decision | **APPROVED NEXT TASK ONLY** |
| 2 | Stage A infrastructure blocked-branch decision record | not authorized |
| 3 | Stage B dataset/KB audit and extension design | not authorized |
| 4 | Stage C dataset/KB expansion implementation and freeze | not authorized |
| 5 | Stage D model-selection protocol design | not authorized |
| 6 | Stage D model-selection execution and selection | not authorized |
| 7 | Stage E final method freeze and independent review | not authorized |
| 8 | Stage F three-path formal execution | not authorized |
| 9 | Stage G stability/human-scoring/statistics, then Stage H paper closeout | not authorized |

## 13. Current non-authorization and stop boundary

This report does **not** authorize:

- any Qwen2.5 API observation;
- any API harness or provider/network action;
- validator, runner, case, test, dry-run, replay, retry, repair, or failure injection;
- full hold, hold7, hold5, frozen30, baseline, or three-path execution;
- data/question/triple/path/tag/source expansion;
- model-selection execution, manual scoring, or statistical execution;
- fixing B1/B2 or changing any existing file.

The project is rebaselined to a decision point, not to execution readiness. The first required action is independent review and user selection of the next bounded stage.

## 14. File-change inventory and verification

Created by this task, and only this file:

`results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md`

Existing files modified/deleted: none. Exact-path Git status and no-index diff-check are performed after final content freeze. No temporary file, case/root directory, JSON artifact, receipt, or auxiliary manifest is created.

## 15. Report identity

For the embedded reproducible identity, replace the 64 hexadecimal characters after `normalized_self_sha256=` with 64 ASCII zeroes and hash the resulting final UTF-8 bytes. Directly embedding a final raw whole-file SHA is circular; the actual final raw SHA is frozen and reported out of band after the last write.

`normalized_self_sha256=e1f62fd475ea536998a38a360d7fc15c60ccf1c229c73ea8d6deac34e0557bb6`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 16. Readiness

`ready_for_independent_LightRAG_project_rebaseline_review_and_next_stage_selection_only`
