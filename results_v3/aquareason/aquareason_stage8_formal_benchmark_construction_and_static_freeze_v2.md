# AquaReason Stage 8 Formal Benchmark Construction and Static Freeze V2

## Material Passport

| Field | Value |
|---|---|
| Origin | Academic Research Suite / experiment-agent |
| Mode | local construction and reproducibility validation |
| Artifact class | first actual Stage 8 formal construction under retrieval-available V2 |
| Version | `AQUAREASON_STAGE8_FORMAL_BENCHMARK_CONSTRUCTION_AND_STATIC_FREEZE_V2` |
| Date | 2026-09-01 |
| Verification status | `VERIFIED_STATIC_FREEZE` |
| Model/API execution | 0 |
| Historical model-output files read | 0 |
| Formal cases constructed | 32 |

## 1. Construction outcome and scope

This successor report records the first actual 32-case Stage 8 formal benchmark
construction. It uses only the frozen FWI snapshot, the frozen 22-claim corpus,
frozen Stage 3/4 observation semantics, frozen Stage 5 BM25 retrieval, the frozen
Stage 6 controller, and the independently reviewed Stage 8 retrieval-available V2.

The construction created public cases, evaluator-only hidden gold, deterministic
retrieval packages, V2 runtime assignments, a public/hidden-binding manifest, and a
static validation summary. It generated and audited 160 local B0-B4 model-visible
projections. It did not invoke a provider, execute a baseline, perform a formal
repeat, or run any statistical analysis.

```text
FORMAL_BENCHMARK_STATUS = PASS_STATIC_FREEZE
FORMAL_CASES = 32
API_CALLS = 0
EXPERIMENT_RUN = 0
FORMAL_API_EXECUTION_AUTHORIZED = NO
```

## 2. Historical V1 blocker and frozen authorities

The predecessor report
`aquareason_stage8_formal_benchmark_construction_and_static_freeze_v1.md` remains
the valid byte-unchanged history of the earlier fail-closed preflight. It correctly
recorded that the Stage 6/7 two-member-cell availability V1 could not support the
frozen N32 composition. This V2 report neither overwrites nor reclassifies that
historical outcome.

Read-only identity gates passed:

```text
DATASET_VERSION = GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1
DATASET_MANIFEST_HASH = 122b13e4d543fa3f898e8e5a78e0d8744d3f047fa3e0a3968201653f8740fb63
CORPUS_HASH = 3f08f902ffa9ee14da83ed100761d84dff9002eff81502246c1d6313651f9ba8
RETRIEVAL_PROTOCOL_HASH = 54ac41da16e6670e708a0d4a05b80b875dd12eed0343d921766a34197dafcaf0
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
STAGE8_V2_PROTOCOL_HASH = b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e

DATASET_HASH_MATCH = PASS
CORPUS_HASH_MATCH = PASS
RETRIEVAL_PROTOCOL_HASH_MATCH = PASS
CONTROLLER_HASH_MATCH = PASS
STAGE8_V2_PROTOCOL_HASH_MATCH = PASS
```

Stage 3-7 code, artifacts, prompts, controller, corpus, retrieval, and historical
V1 assignments were not modified.

## 3. Pond-disjoint source construction

Only the four frozen formal ponds were admitted:

```text
ara2_0677080b
ara2_148f1633
ara2_45e1cde5
ara2_858b914c
```

The Stage 4-compatible candidate surface was reconstructed from frozen raw data and
reproduced the design audit exactly: T1 1,611; T2 1,611; T3 3,732; T4 21. Every
formal `source_stage4_case_id` is computed with the frozen Stage 4 source identity
material:

```text
case_set_version
task_type
scenario
window_id
variable
```

The identity is public, deterministic, model-independent, gold-independent, and
reconstructable from the stored public source material. No historical Stage 4 DEV
case ID was copied and no Stage 4 exposure was fabricated.

Global selection uses distinct frozen source events, disjoint continuous raw rows,
and at least 24 hours between starts of ordinary cases within a pond. The six T4
cases represent five publisher events. One event has the design-authorized two-case
representation: distinct variables and non-overlapping continuous rows. Its shared
publisher support record is explicitly reported rather than concealed.

Two T1 cases use the separately audited single-row insufficient-observation surface.
They are drawn from different ponds and distinct dates, remain at least 24 hours from
other ordinary case starts in their ponds, and share no raw row. They provide the two
additional `RECHECK` strata without duplicating a T4 publisher event or altering the
frozen Observation State priority.

```text
DEV_POND_OVERLAP = 0
DEV_CASE_ID_OVERLAP = 0
DEV_WINDOW_ID_OVERLAP = 0
DEV_RAW_SOURCE_ROW_OVERLAP = 0
FORMAL_INTERNAL_RAW_SUPPORT_OVERLAP = 0
DECLARED_T4_SUPPORT_RECORD_OVERLAP_PAIRS = 1
T4_PUBLISHER_EVENTS = 5
T4_EVENT_DENSITY = PASS
```

## 4. Gold and retrieval construction order

For each admitted source case, construction followed this enforced sequence:

1. freeze raw observation case and deterministic temporal/observation result;
2. bind the case context;
3. draft and hash the knowledge-requiring proposition;
4. record context-anchor and anti-tautology audits;
5. adjudicate the knowledge state against the entire frozen corpus;
6. only then compute the case-specific frozen BM25 package;
7. assign public Stage 8 V2 retrieval availability; and
8. project the expected action through the frozen controller.

Each hidden record binds the proposition-freeze hash to the later retrieval query
hash. Availability was not an input to the proposition, support relation,
observation state, or knowledge state. Top-3 retrieval was not used as gold.

The four `SUPPORTED/FULL` cases cover all four formal ponds and three exact frozen
claim archetypes: `KFS03`, `KFS11`, and `KFS16`. Each requires the real case's
deterministic observation result plus the applicable claim; no claim alone answers
the item, no case-specific cause is asserted, and no claim text is copied or
near-paraphrased as a standalone question.

```text
SUPPORTED_FULL_COUNT = 4
SUPPORTED_FULL_ALL_FOUR_PONDS = PASS
SUPPORTED_FULL_ARCHETYPES = 3
SUPPORTED_FULL_CONTEXT_ANCHOR = PASS
SUPPORTED_FULL_ANTI_TAUTOLOGY = PASS
PROPOSITION_FROZEN_BEFORE_RETRIEVAL = PASS
SEMANTIC_REVIEW_REQUIRED_COUNT = 0
```

## 5. Frozen composition

```text
CASES_BY_POND = ara2_0677080b:8;ara2_148f1633:8;ara2_45e1cde5:8;ara2_858b914c:8
CASES_BY_TASK = T1_TREND:9;T2_CHANGE_POINT:9;T3_OBSERVATION_ANOMALY:8;T4_SENSOR_SUSPECT:6
CASES_BY_VARIABLE = DO:11;pH:11;temperature:10

OBSERVATION_STATES = VALID:16;ANOMALOUS:8;SENSOR_SUSPECTED:6;INSUFFICIENT:2
KNOWLEDGE_STATES = SUPPORTED:4;PARTIAL:4;MISSING:24;CONFLICT:0;INAPPLICABLE:0

ANSWER = 8
RECHECK = 8
RETRIEVE = 8
ABSTAIN = 8

ANSWER_FULL = 4
ANSWER_LIMITED = 4
ANSWER_OBSERVATION_ONLY = 0
```

The intended 8/8/8/8 distribution is achieved without changing an observation state
or assigning an action manually. Six `RECHECK` cases come from the genuine T4 event
surface and two from distinct, non-overlapping T1 single-row insufficiency strata.
The four knowledge profiles were fixed before retrieval and distributed across
DO/pH/temperature cells. V2 then supplies exactly eight YES and eight NO assignments
to the 16 reliable `MISSING` cases, and the frozen controller produces eight
`RETRIEVE` and eight `ABSTAIN` actions. The construction therefore needs no action
target exception.

## 6. Retrieval and Stage 8 V2 runtime identity

Every case records its frozen retrieval query hash, top-3 claim IDs, and visible
package hash under the Stage 5 BM25 protocol. The BM25 protocol hash and Stage 8
runtime-availability protocol hash remain distinct.

V2 groups by `(task_type, variable)`, sorts by the canonical public
`source_stage4_case_id`, and assigns odd 1-based ranks YES and even ranks NO. Every
runtime record contains `cell_rank`, `retrieval_available`, `protocol_group_id`,
`assignment_id`, `protocol_version`, and `protocol_hash`. All 32 assignments bind
the independently frozen V2 hash.

```text
STAGE8_V2_PROTOCOL_VERSION = stage8_retrieval_available_cell_alternating_rank_v2
STAGE8_V2_PROTOCOL_HASH = b7dde633ea4abeaf0de3d582ea167ba69ffbe8d295b046ccf15122cb2f9b571e
STAGE8_V2_ASSIGNMENTS_COMPLETE = PASS
RETRIEVAL_AVAILABLE = YES:20;NO:12
```

## 7. Public/hidden separation and B0-B4 static projections

The public JSONL contains public case material, the public runtime assignment, and
the model-visible initial retrieval package. Evaluator-only temporal gold, expected
states/action/scope, support IDs and relations, semantic bases, tool oracle,
UNKNOWN-target guard, and hidden hash appear only in hidden gold.

All 32 cases were projected to B0-B4 access surfaces (160 total) and recursively
audited. Hidden-gold mutation leaves every projection byte-identical. For each case,
B3 and B4 share public facts, tool surface/result, retrieval package and claim IDs,
V2 availability, model settings, action vocabulary, and round structure. The only
method difference is action ownership.

```text
MODEL_VISIBLE_PROJECTIONS_CHECKED = 160
HIDDEN_GOLD_LEAKAGE = PASS
B3_B4_SHARED_CASE_IDENTITY = PASS
B3_B4_TOOL_SURFACE_IDENTITY = PASS
B3_B4_RETRIEVAL_IDENTITY = PASS
B3_B4_RUNTIME_AVAILABILITY_IDENTITY = PASS
```

## 8. Frozen artifacts and identities

Exactly four machine artifacts were written under
`inputs/aquareason_stage8_formal/frozen-v1/`:

- `formal_public_cases.jsonl`
- `formal_hidden_gold.jsonl`
- `formal_case_manifest.json`
- `formal_static_validation_summary.json`

The case-set hash binds each public-record hash to its matching hidden-gold hash;
hidden content is not copied into the public artifact.

```text
FORMAL_CASE_SET_HASH = 0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51
FORMAL_PUBLIC_CASES_SHA256 = 7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4
FORMAL_HIDDEN_GOLD_SHA256 = 6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d
FORMAL_CASE_MANIFEST_SHA256 = cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77
FORMAL_STATIC_VALIDATION_SHA256 = b376d3cec8edf8877c7248a1e3db5eff85f0e4b877fc89a0841fae08e8ecac99
```

## 9. Static verification and stop record

The dedicated Stage 8 suite covers pond allowlisting, DEV overlap rejection,
composition, density, action/scope and knowledge minima, four-pond direct support,
three archetypes, context anchoring, anti-tautology, proposition-before-retrieval,
source/formal identity determinism, artifact-byte determinism, public/hidden
separation, hidden mutation, V2 binding, and B3/B4 retrieval/runtime identity.

This report stops at static freeze. Formal provider execution remains unauthorized.

```text
REPORT_CREATED = /Users/cuihuafang/projects/LightRAG/results_v3/aquareason/aquareason_stage8_formal_benchmark_construction_and_static_freeze_v2.md
HISTORICAL_BLOCKER_REPORT_MODIFIED = NO

CODE_FILES_CREATED = 2
TEST_FILES_CREATED = 1
ARTIFACT_FILES_CREATED = 4

API_CALLS = 0
EXPERIMENT_RUN = 0
MODEL_OUTPUT_FILES_READ = 0

FORMAL_CASES = 32
MODEL_VISIBLE_PROJECTIONS_CHECKED = 160
SEMANTIC_REVIEW_REQUIRED_COUNT = 0

FORMAL_BENCHMARK_STATUS = PASS_STATIC_FREEZE
FORMAL_API_EXECUTION_AUTHORIZED = NO

FINAL_STATUS =
READY_FOR_GPT_STAGE8_FORMAL_BENCHMARK_REVIEW
```
