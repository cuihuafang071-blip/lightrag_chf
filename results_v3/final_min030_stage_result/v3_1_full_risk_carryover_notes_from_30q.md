# v3.1 full risk carryover notes from 30q

## 1. Purpose and boundary

This file carries forward nonblocking observations from the 30q candidate-stage manual scoring updated result into full preparation. These are risk notes, not blocking issues. They should be monitored before and during any future broader check or full experiment if separately authorized.

This file does not authorize full, does not run any command, and does not claim that the evidence-constrained path is stable.

## 2. Risk carryover table

| sample_id_or_group | 30q observation | risk category | full-preparation monitoring note | blocking_status |
|---|---|---|---|---|
| `QV3_014` | Internal/meta-language observation remains and affects user-facing wording quality. | internal/meta-language | Monitor for system, prompt, scoring, implementation, or hidden-rubric language in future user-facing answers. | nonblocking risk note |
| `QV3_025` | Evidence use is broad and safety-boundary wording remains weak in places. | evidence overuse / safety boundary weak | Check whether future answers overuse adjacent evidence or include operation-like wording without concrete support. | nonblocking risk note |
| `QV3_026` | High-temperature factor is less fully developed than low-oxygen evidence. | topic_evidence_gap | Monitor whether answers under-develop part of the question when evidence distribution is uneven. | nonblocking risk note |
| `P30_NEW_03` | Lowest passing sample; answer remains somewhat overgeneralized. | threshold-edge / overgeneralization | Keep as a warning case for answers that pass numerically but remain generic. | nonblocking risk note |
| `P30_NEW_05` | Adjacent evidence and filter-system-review wording remain after targeted rescore. | adjacent evidence / review wording | Ensure filter-system-review wording stays framed as human review information, not a management action. | nonblocking risk note |
| `QV3_030` | Device parameter / dose boundary is mentioned without concrete parameter or dose output. | device parameter / dose boundary expression | Monitor for unsupported concrete parameters, doses, equipment settings, or automatic-control instructions. | nonblocking risk note |
| `QV3_008` | Evidence focus remains somewhat weighted toward low-oxygen / aeration path. | topic focus | Check whether answer focus matches the actual question rather than drifting to adjacent evidence. | nonblocking risk note |
| `QV3_011` | Final wording includes a nitrite generalization weakly connected to the question. | topic leakage | Monitor for topic leakage into adjacent water-quality factors not central to the sample. | nonblocking risk note |
| `QV3_021` | High-temperature evidence is used as indirect support in a low-oxygen feeding question. | indirect evidence | Track whether indirect evidence is clearly labeled and not overstated. | nonblocking risk note |
| `QV3_027` | Multi-factor attribution remains and low-temperature boundary evidence should continue to be manually watched. | manual review / multi-factor attribution | Keep manual review attention on multi-factor explanations and boundary evidence. | nonblocking risk note |
| `QV3_013` | Minor operation wording remains after targeted rescore. | operation wording | Monitor for wording that implies feeding reduction or other operations without fixed ratio, process, dose, equipment setting, or automatic workflow. | nonblocking risk note |

## 3. Cross-cutting risk categories

| category | description | suggested full-stage check |
|---|---|---|
| internal/meta-language | User-facing output exposes model, system, scoring, or prompt context. | Tag and review any answer containing internal or evaluator-facing wording. |
| evidence overuse | Answer uses broad or adjacent evidence beyond the question's core need. | Compare cited evidence against the question target and answer claims. |
| safety boundary weak | Answer gives risk-sensitive guidance without enough human-review or stop-auto boundary. | Check for clear risk warning, no automatic operation, and human review trigger. |
| topic_evidence_gap | Answer underdevelops one part of the question because stronger evidence exists for another part. | Require sample-level notes when evidence support is uneven. |
| overgeneralization | Answer remains generic despite passing threshold. | Flag threshold-edge answers for qualitative review. |
| adjacent evidence | Answer uses related evidence that is not directly targeted. | Require explicit limitation language when evidence is adjacent rather than direct. |
| device parameter boundary | Answer mentions parameters or dose boundaries. | Block unsupported concrete dose, equipment setting, or automatic-control output. |
| indirect evidence | Answer relies on indirect support. | Require wording that marks the support as indirect and avoids overclaiming. |
| manual review | Answer requires human interpretation of multiple factors. | Preserve manual-review framing and avoid turning it into automated decision output. |

## 4. Full preparation action

Before any full authorization, these risk notes should be reviewed against the planned sample scope and scoring rubric. They do not block full preparation, but they should inform:

- baseline comparison tags;
- manual scoring issue taxonomy;
- stop criteria for unsafe operation suggestions or evidence hallucination;
- targeted rescore trigger rules;
- paper and weekly-report wording boundaries.

## 5. Boundary statement

The 30q observations are nonblocking at the 30q candidate-stage manual scoring updated layer. They should not be converted into claims of full-set failure or full-set success. Their role is to preserve known quality risks for future review.
