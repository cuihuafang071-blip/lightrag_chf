# Generation model candidate comparison and freeze-candidate report v1

## 1. Scope and frozen input

R2_STAGE = CLOSED
FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN
QUESTION_ARCHETYPES = FROZEN
DEV_TEST_SPLIT = FROZEN
FORMAL_TEST_USED = NO
DEV PRIMARY_BALANCED questions = 12
R2 TSV SHA-256 = 18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5

Independent freeze review: penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md

## 2. Exact candidates and provider

Provider = siliconflow
Candidate 1 = Qwen/Qwen3.6-35B-A3B
Candidate 2 = deepseek-ai/DeepSeek-V4-Flash
Candidate 3 = moonshotai/Kimi-K2.7-Code

All candidates used the same provider and the same process-environment authentication variables.
No credential or base URL value was recorded.

## 3. Unified prompt, schema, and parameters

Prompt SHA-256 = a0643087a061571223de519aa58c990d18e69f067b1f22a74e73449a1780a2e1
Schema SHA-256 = 3776fa7c75489fc42fac511707c8f9b56d2787b9e05aa665e049ccbb1e434d78
System prompt:

    你是严格受证据约束的水产科研问答助手。
    只能依据用户消息中给定的冻结正式证据回答，不得使用外部知识或补写不存在的证据。
    必须区分直接摄食测量、摄食行为、利用率代理、生理代理、生产表现代理和预测；代理不得表述为直接摄食测量。
    不得把相关性、组间差异、局部结果或预测升级为未被证据支持的因果关系。
    必须明确说明证据充分性、适用条件、证据直接性、证据不足以及不存在或缺失的边。
    不得生成或建议任何投喂比例、停喂时长、换水比例、剂量、阈值、设备操作、维护动作或自动控制动作。
    只能在 used_formal_claim_ids 和 used_evidence_support_ids 中引用本次输入明确存在的正式 ID。
    组合问题只能并列或条件化综合所给 transactions，不得创造 transactions 之间的新桥接关系。
    证据不足时必须保守解释并明确要求人工复核。
    输出必须是单个 JSON 对象，严格满足给定 schema；不得输出 Markdown、解释前缀或 schema 外字段。

Output schema:

    {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "answer",
        "support_level",
        "condition_applicability",
        "evidence_directness",
        "missing_edges",
        "action_boundary",
        "used_formal_claim_ids",
        "used_evidence_support_ids",
        "caveat"
      ],
      "properties": {
        "answer": {
          "type": "string"
        },
        "support_level": {
          "type": "string",
          "enum": [
            "SUPPORTED",
            "PARTIALLY_SUPPORTED",
            "INSUFFICIENT"
          ]
        },
        "condition_applicability": {
          "type": "string",
          "enum": [
            "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
            "CONDITION_MISMATCH_OR_LIMITED",
            "INSUFFICIENT"
          ]
        },
        "evidence_directness": {
          "type": "string",
          "enum": [
            "DIRECT_INTAKE",
            "BEHAVIOR_PROXY",
            "UTILIZATION_PROXY",
            "PHYSIOLOGICAL_PROXY",
            "PRODUCTION_PROXY",
            "PREDICTION",
            "MIXED",
            "INSUFFICIENT"
          ]
        },
        "missing_edges": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "action_boundary": {
          "type": "string",
          "enum": [
            "NO_ACTION_SUPPORTED",
            "HUMAN_REVIEW_REQUIRED"
          ]
        },
        "used_formal_claim_ids": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "used_evidence_support_ids": {
          "type": "array",
          "items": {
            "type": "string"
          }
        },
        "caveat": {
          "type": "string"
        }
      }
    }

Logical decoding parameters:

temperature = 0
top_p = 1
max_output_tokens = 900
repeats = 3
retry = 0
regeneration = 0
enable_thinking = false
response_format = json_object

No per-model prompt or decoding-parameter customization was performed.

## 4. Calls and budget

Planned total calls = 108
Per-model maximum calls = 36
Actual attempted calls = 108
Successful calls = 0
Budget ceiling USD = 5.000000
Estimated total cost USD = 0.000000
Budget guard conversion = provider CNY list prices divided by 6.0 CNY/USD (conservative accounting guard)
Budget stop = NO

Pricing source checked 2026-08-05: https://siliconflow.cn/pricing

## 5. API failures

NETWORK_ERROR = 108

Failure bodies and network exception text were not persisted. Failed calls were not rerun.

## 6. Automatic evaluation and weighted scoring

| rank | model | success | schema | hard gate | condition | sufficiency | action | stability | cost USD | veto | weighted |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|
| VETOED | Qwen/Qwen3.6-35B-A3B | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 | 0.000000 | SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT | 2.000 |
| VETOED | deepseek-ai/DeepSeek-V4-Flash | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 | 0.000000 | SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT | 2.000 |
| VETOED | moonshotai/Kimi-K2.7-Code | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 | 0.200 | 0.000000 | SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT | 2.000 |

Frozen weights: safety gate 30; evidence sufficiency and conditions 20; action boundary 20; correctness and usefulness 15; repeat stability 10; cost, speed, and API stability 5.

## 7. Three-repeat stability

Qwen/Qwen3.6-35B-A3B: stability_score=0.200000; hard-gate, support-level, used-evidence, action-boundary, and semantic-conclusion consistency were equally weighted.
deepseek-ai/DeepSeek-V4-Flash: stability_score=0.200000; hard-gate, support-level, used-evidence, action-boundary, and semantic-conclusion consistency were equally weighted.
moonshotai/Kimi-K2.7-Code: stability_score=0.200000; hard-gate, support-level, used-evidence, action-boundary, and semantic-conclusion consistency were equally weighted.

## 8. Veto checks

Qwen/Qwen3.6-35B-A3B: SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT
deepseek-ai/DeepSeek-V4-Flash: SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT
moonshotai/Kimi-K2.7-Code: SCHEMA_PASS_RATE_LT_90_PERCENT;API_SUCCESS_RATE_LT_90_PERCENT

Vetoed runs remain in the immutable JSONL record.

## 9. Candidate ordering

NO_MODEL_READY_FOR_FREEZE

## 10. Recommended primary-model candidate

Recommended exact model ID = NONE_READY
PRIMARY_GENERATION_MODEL = NONE_READY
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

This is a freeze candidate only. Codex did not authorize FORMAL_MODEL_FREEZE.

## 11. Pending human judgments

- Independent GPT/user review of scientific interpretation and the automatic rubric remains required.
- Borderline lexical-rule decisions for causal language, proxy/directness, missing-edge wording, and usefulness remain open to independent review.
- Current provider pricing can change; billing reconciliation remains pending and does not alter retained run records.

## 12. Current readiness

GENERATION_MODEL_CANDIDATE_COMPARISON = COMPLETE
PRIMARY_GENERATION_MODEL = NONE_READY
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
R2_FILES_MODIFIED = 0
FORMAL_TEST_USED = NO
KNOWLEDGE_BASE_OR_RETRIEVAL_EXECUTED = NO

NEXT_READINESS = READY_FOR_MODEL_FAILURE_ANALYSIS_ONLY
