# Stage2G-A Inference, Independence, and Retrieval Policy v1

## 1. Status

~~~text
POLICY_CLASS = STAGE2G_A_DESIGN_POLICY
EXECUTION_MODE = DESIGN_ONLY
RETRIEVAL_RECORDS_CREATED = 0
EMBEDDINGS_CREATED = 0
~~~

This policy does not change Stage2F-D, E0, or E records. It defines conservative
behavior for a future rebuildable downstream projection.

## 2. Recomputed frozen-input populations

~~~text
formal claims = 104

inferential_null_claim_allowed = YES: 63
inferential_null_claim_allowed = NO: 41

dataset families = 18
independence clusters = 18
count-eligible clusters = 16
unresolved-do-not-count clusters = 2

claims mapped to count-eligible clusters = 96
claims mapped to unresolved clusters = 8
~~~

Every dataset family maps to exactly one independence cluster. Every independence
cluster maps to exactly one counting-eligibility value.

The unresolved claims are:

~~~text
INDEPENDENCE_CLUSTER_LI_2019_SHARED_LOOP_FLOW = 7 claims
SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY = 1 claim
~~~

Stage2G-A does not resolve either cluster.

## 3. Three independent policy axes

The downstream design must retain three distinct fields:

### 3.1 inferential_status

Authority: verbatim Stage2F-D semantic field.

It records the frozen semantic/test status and must not be overwritten by a
retrieval or counting decision.

### 3.2 retrieval_eligibility

Authority class: Stage2G-A derived policy field.

Decision for the currently admitted 104-claim population:

~~~text
retrieval_eligibility = ELIGIBLE_WITH_BOUNDARY
~~~

This permits deterministic retrieval representation. It does not permit a new
causal or prescriptive claim.

For the 63 records where inferential_null_claim_allowed is YES:

~~~text
downstream_inference_permission =
BOUNDARY_ONLY_NO_AUTOMATIC_RELATION_PROMOTION
~~~

### 3.3 counting_eligibility

Authority: verbatim independence_count_eligibility from the frozen successor
semantic ledger, reconciled by exact independence cluster.

Allowed values in the current population:

~~~text
COUNT_AS_INDEPENDENT
UNRESOLVED_DO_NOT_COUNT
~~~

Retrieval eligibility must not change counting eligibility.

## 4. Mandatory boundary bundle

The frozen successor semantic ledger has no field literally named
missing_relation_boundary. Stage2G-A therefore must not invent one.

The mandatory frozen boundary bundle is:

~~~text
support_statement_type
experimental_unit_structure
causal_confounding_boundary
critical_conditions
allowed_conclusion
forbidden_extrapolation
inferential_status
inferential_null_claim_allowed
~~~

Every claim-transaction retrieval record must retain these fields as labeled,
machine-readable metadata. Deterministic display text may quote their frozen
values without paraphrasing.

## 5. Inferential-null behavior

All 63 inferential-null-allowed claims remain present in the proposed graph and
retrieval projection so that formal population coverage remains 104/104.

They may be retrieved only with:

1. formal_claim_id;
2. formal_source_id;
3. both formal evidence IDs;
4. allowed_conclusion;
5. forbidden_extrapolation;
6. the complete boundary bundle;
7. dataset family and independence cluster;
8. counting eligibility.

The graph or retrieval layer must not automatically create or imply:

~~~text
CAUSES
LEADS_TO
REQUIRES_ACTION
IMPLIES_FEEDING_CHANGE
HAS_NO_EFFECT_OUTSIDE_TESTED_SCOPE
GENERALIZES_TO_OTHER_SPECIES_OR_SYSTEMS
~~~

A model-visible retrieval hit does not upgrade evidence semantics. Any future
answer layer must resolve formal IDs back to the lossless sidecar before treating
retrieved text as evidence.

## 6. Independence and counting contract

Permitted reporting units are:

~~~text
formal claims
formal evidence supports
formal sources
dataset families
independence clusters
count-eligible independence clusters
~~~

Every reported number must name its unit.

Forbidden substitutions include:

~~~text
104 claims = 104 independent studies
208 evidence supports = 208 independent sources
18 sources = 18 count-eligible clusters
96 count-eligible claims = 96 independent studies
8 unresolved claims = 2 resolved independent studies
~~~

For aggregation:

1. group claims by exact independence_cluster;
2. assert one unique counting eligibility per cluster;
3. exclude UNRESOLVED_DO_NOT_COUNT clusters from independent-study counts;
4. never deduplicate by title text or author;
5. never split one cluster because it contains multiple claims;
6. retain claim-level results without presenting them as independent replicates.

## 7. Deterministic retrieval unit

The proposed retrieval unit is one complete formal atomic transaction:

~~~text
1 formal CLAIM
1 formal SOURCE
1 DIRECT_RESULT EVIDENCE_SUPPORT
1 METHOD_BOUNDARY EVIDENCE_SUPPORT
1 dataset family
1 independence cluster
~~~

Expected retrieval records in a future Stage2G-C build:

~~~text
EXPECTED_RETRIEVAL_RECORDS = 104
~~~

This is an expected materialization invariant, not an executed count.

### 7.1 Required machine metadata

Each record must contain:

~~~text
record_id = formal_claim_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
successor_candidate_key
exact upstream locator keys
source_artifact_sha256
dataset_family_id
independence_cluster
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
derived_generation_id
derived_schema_version
~~~

### 7.2 Deterministic retrieval text

If later authorized, retrieval text must use a versioned fixed-label order:

~~~text
[FORMAL_CLAIM_ID]
[SOURCE]
[FACTOR]
[OUTCOME]
[RESULT_CLASS]
[ALLOWED_CONCLUSION]
[CRITICAL_CONDITIONS]
[CAUSAL_CONFOUNDING_BOUNDARY]
[FORBIDDEN_EXTRAPOLATION]
[DIRECT_RESULT_LOCATOR]
[METHOD_BOUNDARY_LOCATOR]
[INFERENTIAL_STATUS]
[RETRIEVAL_ELIGIBILITY]
[COUNTING_ELIGIBILITY]
~~~

Values are inserted verbatim or by a frozen deterministic display rule. A model
must not create the retrieval record, fill missing fields, summarize the claim,
or select which boundary to omit.

## 8. Fields excluded from embedding text

The following should remain machine metadata or sidecar lineage and should not be
embedded by default:

~~~text
full SHA-256 fingerprints
visible identity tokens when duplicated by formal IDs
local filesystem paths
manifest hashes
raw provenance bundle
transaction commit state
internal generation paths
~~~

Formal IDs remain mandatory machine metadata even when not included in semantic
embedding text.

## 9. Answer-layer boundary

No answer layer is authorized in Stage2G-A. A future answer contract must:

- cite formal IDs, not only internal vector IDs;
- keep allowed conclusion and forbidden extrapolation together;
- label the aggregation unit;
- exclude unresolved clusters from independent-study counts;
- distinguish source count from claim and evidence-support counts;
- treat model output as non-authoritative.

## 10. Policy decision

~~~text
INFERENTIAL_NULL_GRAPH_INCLUSION = APPROVED_AS_DESIGN
INFERENTIAL_NULL_RETRIEVAL = ELIGIBLE_WITH_BOUNDARY
AUTOMATIC_CAUSAL_PROMOTION = FORBIDDEN
COUNTING_UNIT = INDEPENDENCE_CLUSTER
UNRESOLVED_CLUSTER_COUNTING = FORBIDDEN
RETRIEVAL_MATERIALIZATION = NOT_PERFORMED
~~~
