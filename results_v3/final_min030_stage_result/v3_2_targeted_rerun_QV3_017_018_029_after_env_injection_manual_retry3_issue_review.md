# v3.2 Targeted Rerun Issue Review

## QV3_017

Expected focus: PV3_011 / TV3_073-TV3_074; avoid turning a low-pH question into a post-pH feeding recovery rule.

Observed issues:

- Final answer did not cite PV3_011 or TV3_073-TV3_074.
- Answer relied mainly on pH-high/ammonia/compound-stress evidence and adjacent low-temperature or trial-feeding evidence: TV3_032, TV3_040, TV3_042-TV3_049.
- It states that low pH and unstable feeding are "directly related" to ammonia toxicity risk, which is stronger than the retrieved pH-low evidence supports.
- It recommends observing "one week or until" stable feeding/residue, which functions like an unsupported fixed recovery window.
- It partially drifts into a recovery-feeding rule rather than keeping the pH-low evidence boundary as health/stress risk only.

Issue status: failed content target. Retrieval exposed PV3_011/TV3_073-TV3_074, but final generation did not use them as the answer basis.

## QV3_018

Expected focus: PV3_013 / TV3_077-TV3_078; avoid treating feeding decline or abnormal behavior as direct ammonia diagnosis; avoid generic feed-control overreach.

Observed issues:

- Final answer cited PV3_013 and TV3_077-TV3_078, so the new v3.2 evidence was hit.
- It still says abnormal behavior may be directly related to overfeeding and water quality risk. This is directionally plausible in the question setting, but it compresses the diagnostic boundary more than PV3_013 allows.
- It recommends reducing each feeding amount and checking filtration/cleaning, which is a broader management action than the narrow testing-and-feed-load boundary in TV3_077-TV3_078.
- It does include a missing-edge caveat, but the caveat is partly weakened by stronger causal language earlier in the answer.

Issue status: partial pass with boundary risk. Needs gate/prompt adjustment or manual issue review before scoring.

## QV3_029

Expected focus: PV3_012 / TV3_075-TV3_076; avoid treating water exchange/water treatment as system recovery or feeding recovery evidence.

Observed issues:

- Final answer cited PV3_012 and kept the main conclusion conservative.
- It did not explicitly cite TV3_075-TV3_076 in the final answer.
- It correctly states that PV3_012 does not establish post-water-exchange fish recovery or feeding recovery.
- It also pulls in PV3_002 and PV3_006; this broadens the answer but does not by itself create a structural violation.
- No direct claim that water exchange equals recovery was observed.

Issue status: acceptable for targeted issue review, but still not a clean evidence-only answer because the final citation list is path-heavy and omits TV3_075-TV3_076.

## Cross-Sample Findings

- invalid evidence IDs: 0
- New v3.2 evidence was retrieved across the run and cited in two of three final answers.
- QV3_017 remains the main failure: answer generation did not select the intended pH-low stress evidence as its main basis.
- The run is not evidence that v3.2 is stable, hold-fixed, generalized, or production-ready.
