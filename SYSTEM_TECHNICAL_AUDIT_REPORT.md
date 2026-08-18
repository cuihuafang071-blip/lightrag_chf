# LightRAG 水产养殖项目系统级技术审计报告

## 0. 审计边界

本报告基于项目静态文件审计，不修改代码，不运行实验，不执行 baseline comparison，不做 manual scoring，不做 3-run stability，不读取或输出 `.env` / token / secret。

主要依据包括：

- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`
- `run_evidence_constrained_path_tests_v3.py`
- `EXPERIMENT_README.md`
- `V3_EXPERIMENT_PLAN.md`
- `results_v3/final_min030_stage_result/overall_technical_route_and_paper_readiness_review_after_v3_4.md`
- `results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_after_v3_4.md`

---

## 1. Project System Architecture

### 1.1 系统总体定位

该项目不是一个生产级智能投喂控制系统，而是一个：

**基于 LightRAG / 结构化知识 / evidence-constrained generation 的水产养殖水质-投喂解释问答研究系统。**

它研究的问题不是“模型能不能自动决策投喂”，而是：

- LLM 是否能在给定证据范围内解释水质、摄食、残饵、过滤维护与投喂边界；
- structured triples / reasoning paths 是否能改善解释链条；
- evidence-constrained 机制是否能减少证据编号幻觉并提升可追溯性；
- semantic-boundary 是否会在“恢复投喂、换水、设备、操作建议”等动作化表达上失控。

### 1.2 两层系统

项目实际包含两层：

1. **上游 LightRAG 框架层**
   - `lightrag/`
   - 提供通用 RAG、GraphRAG、KV/vector/graph storage、insert/query、LLM wrapper、API server、WebUI 等能力。
   - 核心类是 `LightRAG`，支持 `insert()` / `query()`，query mode 包括 `local`、`global`、`hybrid`、`naive`、`mix`。

2. **水产养殖实验层**
   - `aquaculture_*`
   - `run_*_tests_v3.py`
   - `results_v3/`
   - 不完全依赖 LightRAG 原生 query API，而是用 TSV triples、Markdown reasoning paths 和自定义 runner 建立可控实验路径。
   - 这是当前研究系统的核心。

### 1.3 文字版模块图

```text
LightRAG Project
|
|-- Upstream LightRAG framework
|   |-- lightrag/lightrag.py
|   |   |-- insert / ainsert
|   |   |-- query / aquery
|   |
|   |-- lightrag/operate.py
|   |   |-- chunking
|   |   |-- entity / relation extraction
|   |   |-- kg_query
|   |   |-- naive_query
|   |   |-- mix_kg_vector_query
|   |
|   |-- lightrag/kg/
|   |   |-- JsonKV / NetworkX / Neo4j / Mongo / Redis / Milvus / etc.
|   |
|   |-- lightrag/llm/
|       |-- OpenAI-compatible / Ollama / Zhipu / SiliconCloud / etc.
|
|-- Aquaculture research layer
    |
    |-- Knowledge files
    |   |-- aquaculture_triples_v3.tsv
    |   |-- aquaculture_reasoning_paths_v3.md
    |   |-- aquaculture_questions_v3.tsv
    |   |-- v3 30q / hold7 TSVs under results_v3/final_min030_stage_result/
    |
    |-- Runners
    |   |-- run_no_retrieval_tests_v3.py
    |   |-- run_structured_path_tests_v3.py
    |   |-- run_evidence_constrained_path_tests_v3.py
    |
    |-- Evaluation / audit outputs
        |-- per-path result Markdown
        |-- automatic risk fields
        |-- evidence ID checks
        |-- gate status
        |-- v3.1 / v3.2 / v3.3 / v3.4 summaries
        |-- bounded baseline comparison summaries
```

### 1.4 三条实验路径

#### no-retrieval

文件：`run_no_retrieval_tests_v3.py`

作用：

- 不读取 LightRAG storage；
- 不读取 triples；
- 不读取 reasoning paths；
- 不提供任何证据编号；
- 只把 TSV 中白名单字段给模型。

研究意义：

- 观察没有检索增强时模型靠题面和通用知识能做到什么；
- 检查是否产生泛化解释、source-like hallucination、动作化建议；
- 作为“无证据上下文”对照，不适合用 allowed-ID 指标评价。

#### structured path

文件：`run_structured_path_tests_v3.py`

作用：

- 读取 question TSV；
- 读取 `aquaculture_triples_v3.tsv`；
- 读取 `aquaculture_reasoning_paths_v3.md`；
- 对 triples / paths 做 topic hints + rerank；
- 把检索到的结构化证据放入 prompt；
- 让模型生成解释。

研究意义：

- 检验结构化知识是否帮助组织水质-投喂解释链；
- 能暴露 triple/path/source 证据，但不强制 allowed-ID 合法性；
- 是 evidence-constrained path 的直接对照。

#### evidence-constrained path

文件：`run_evidence_constrained_path_tests_v3.py`

作用：

- 继承 structured path 的检索流程；
- 构造 allowed triple/path/source IDs；
- 对回答中的证据编号做合法性检测；
- 引入 blocked IDs、primary evidence、semantic gate、canonicalization audit、skeleton audit；
- 写出更完整的可追溯审计字段。

研究意义：

- 当前主实验路径；
- 核心价值是证据边界、编号合法性和审计可追溯；
- 但它没有解决 semantic-boundary。

### 1.5 Runner 的系统作用

runner 是本项目实验系统的中心。它们不是普通脚本，而承担了：

- 输入选择；
- 字段泄露控制；
- 检索与 rerank；
- prompt 构造；
- LLM 调用；
- dry-run 结构检查；
- evidence ID 检测；
- semantic risk 检测；
- gate status 计算；
- per-sample Markdown 结果写入；
- 阶段性实验记录生成。

因此 evaluation flow 主要发生在 runner 内部和结果 Markdown 中，而不是一个统一、独立、最终版评分器。

---

## 2. Technical Pipeline Breakdown

### 2.1 数据流总览

```text
TSV question
  |
  |-- visible-field whitelist
  |-- hidden/gold field exclusion
  |
  +--> no-retrieval prompt
  |
  +--> structured retrieval
        |
        |-- triples TSV
        |-- reasoning paths MD
        |-- topic hints
        |-- TF-IDF / keyword / topic rerank
        |
        +--> retrieved triples
        +--> retrieved paths
              |
              +--> structured prompt
              |
              +--> evidence-constrained prompt
                    |
                    |-- allowed IDs
                    |-- blocked IDs
                    |-- primary evidence expectations
                    |-- skeleton/template constraints
                    |
                    +--> LLM answer
                          |
                          |-- evidence ID check
                          |-- semantic-boundary check
                          |-- gate status
                          |-- audit fields
                          |
                          +--> Markdown result file
```

### 2.2 question / TSV 输入

输入 TSV 包含：

- 模型可见字段：
  - `question_id`
  - `dataset_split`
  - `question_type`
  - `primary_question_type`
  - `difficulty`
  - `question`
  - `safety_instruction`

- 模型不可见字段：
  - `expected_*`
  - `required_*`
  - `related_*`
  - `gold_*`
  - `scoring_*`
  - `reference_*`
  - `answer_key`
  - 评分备注等。

这是防止 gold leakage 的核心设计。

### 2.3 retrieval

structured / evidence-constrained path 使用本地结构化检索，而不是直接调用 LightRAG 原生 `query()`。

输入：

- 问题可见字段；
- triples；
- reasoning paths；
- topic hints；
- top-k 参数；
- optional `min_rerank_score`。

输出：

- raw top triples / paths；
- reranked top triples / paths；
- selected triples / paths；
- retrieval diagnostics。

检索不是项目创新的最核心点，核心点在检索结果之后的证据约束与审计。

### 2.4 context construction

structured path 构造：

- 模型可见字段；
- 检索到的 triples；
- 检索到的 reasoning paths；
- 关于 `verified=yes`、`needs_review`、`partial support`、`missing_edges` 的说明。

evidence-constrained path 额外构造：

- allowed triple IDs；
- allowed path IDs；
- allowed source IDs；
- gate constraints；
- action-boundary rules；
- optional v3.4 skeleton/template；
- retry 修复提示。

### 2.5 generation

三条路径都调用 OpenAI-compatible LLM wrapper。已有结果文件显示使用过 `Qwen/Qwen2.5-14B-Instruct`。

LLM 在系统中只负责自然语言生成，不负责最终证据合法性判定。

### 2.6 evidence-control check

evidence-constrained path 通过正则提取回答中的：

- `TV3_*`
- `PV3_*`
- `KV3_*`
- 旧式 `T/P/K + number`

然后与 allowed set 比较：

- 出现证据编号：`evidence_id_detected`
- 出现不在 allowed set 中的编号：`evidence_id_hallucination`
- 非法编号列表：`invalid_used_ids`

这是可追溯机制的核心。

### 2.7 semantic-boundary check

semantic-boundary detector 检查中文回答是否出现高风险动作化表达，例如：

- 立即恢复；
- 恢复正常投喂；
- 增加/减少/降低投喂量；
- 固定比例；
- 换水比例；
- 设备启停；
- 自动控制；
- 清理残饵；
- 检查过滤；
- 操作流程。

检测结果分为：

- P0/P1 semantic fail；
- P2 warning；
- `fail_requires_rewrite`；
- `pass_or_manual_review`。

这是当前未解决的关键瓶颈。

### 2.8 output writing

结果写为 Markdown，包含：

- 元信息；
- 输入文件；
- LLM；
- dry-run 状态；
- 样本数；
- 字段泄露控制；
- 检索 diagnostics；
- prompt；
- answer；
- allowed IDs；
- evidence check；
- gate status；
- skeleton/canonicalization audit；
- semantic risk；
- retry 状态。

这使实验具备较强的 auditability。

---

## 3. Experimental Design Logic

### 3.1 为什么设计 30q

30q 是常规样本闭环，用于验证：

- 问题类型覆盖；
- structured evidence 是否能支撑基本解释；
- evidence-constrained path 是否能形成完整回答；
- prompt / runner / output / scoring 流程是否闭合；
- 常规问题下是否出现明显 blocking issue。

根据阶段记录，v3.1 的 30q 来自 sanity25 + 5 个新增问题。它的作用是 regular candidate-set closure，不是 hold 稳定性证明。

### 3.2 为什么设计 hold7

hold7 是 protected boundary stress set。样本包括：

- `P30_NEW_01`
- `QV3_006`
- `P30_NEW_04`
- `QV3_013`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

这些问题集中测试：

- pH 调整与投喂恢复；
- 氨氮管理与减量/停喂边界；
- 换水或水处理后是否能恢复投喂；
- 过滤维护后是否能恢复正常投喂；
- 多源证据冲突；
- actionized wording。

hold7 的目的不是扩大样本规模，而是压力测试 semantic-boundary。

### 3.3 为什么三条路径对比

三条路径分别隔离不同因素：

| 路径 | 控制变量 | 研究作用 |
|---|---|---|
| no-retrieval | 无检索、无证据编号 | 观察模型靠题面和常识的表现 |
| structured path | 有结构化证据，无强 evidence gate | 观察 triples/paths 对解释链条的帮助 |
| evidence-constrained | 有结构化证据 + allowed/blocked/primary/audit | 观察证据可追溯与边界审计能力 |

这种设计不是为了直接证明优越性，而是为了分解：

- 检索上下文贡献；
- 结构化路径贡献；
- 证据编号约束贡献；
- semantic-boundary 的独立失败来源。

### 3.4 为什么 evidence-constrained 是主实验

因为研究问题核心不是普通 QA，而是：

- 回答能不能追溯到允许证据；
- 模型会不会引用不存在证据编号；
- 模型会不会用相邻证据替代主证据；
- 模型能不能表达证据不足与 missing edges；
- 模型是否会越界到生产动作建议。

这些问题只有 evidence-constrained path 才有完整审计字段。

---

## 4. Evidence-Constrained Mechanism

### 4.1 allowed evidence

allowed evidence 来自：

- 当前检索到的 triple IDs；
- 当前检索到的 path IDs；
- 当前检索到的 source IDs；
- path 中的 supporting triple IDs；
- supporting triples 对应 source IDs。

作用：

- 限定回答可引用证据编号范围；
- 让回答中的证据编号可以被程序检查；
- 防止模型凭空生成 `TV3_999` 或不在当前上下文的路径编号。

### 4.2 blocked evidence

blocked evidence 用于 hold7 这类边界问题。

其逻辑是：某些证据虽然可能被检索到，甚至与主题相邻，但如果它们会诱导模型把相邻场景误作主证据，就应被阻断或降权。

例子：

- pH-health/stress 场景中，pH-温度-氨氮交互、低温恢复投喂等相邻路径可能被 blocked；
- filtering maintenance 场景中，氨氮或复合交互证据可能不能作为“恢复正常投喂”的主证据。

blocked 机制解决的是 adjacent evidence substitution。

### 4.3 primary evidence

primary evidence 是 gate context 下必须优先保留或命中的证据。

例如：

- `ph_health_stress` 需要命中 pH-health/stress 相关 primary triples 或 path；
- `ammonia_management` 需要命中 ammonia testing / risk 相关 primary evidence；
- `water_exchange_management` 需要命中 water-exchange primary evidence。

作用：

- 防止模型虽然引用了 allowed IDs，但没引用真正相关的主证据；
- 防止回答靠边缘证据“合法但跑题”。

### 4.4 evidence ID hallucination

evidence ID hallucination 指：

**模型回答中出现了证据编号，但该编号不在当前 allowed IDs 中。**

重要区分：

- 回答中出现证据编号本身不是问题；
- structured/evidence path 中出现 `TV3_001`、`PV3_001` 是正常的；
- 真正风险是回答引用了当前 prompt 未允许的编号。

### 4.5 invalid ID 检测工作方式

检测流程：

1. 对回答文本做 Unicode normalization；
2. 用正则提取 `TV3/PV3/KV3` 或旧式 `T/P/K` 编号；
3. 构造 allowed set；
4. `answer_used_ids - allowed_ids = invalid_used_ids`；
5. 若 `invalid_used_ids` 非空，则 evidence ID hallucination 为 yes。

该机制是硬规则，不依赖 LLM 自我判断。

### 4.6 为什么提升可追溯性

它提升的是：

- 回答使用了哪些证据；
- 这些证据是否来自当前检索结果；
- path 支持了哪些 triples；
- source 是否可追踪；
- 是否引用了越界 ID；
- 是否出现了相邻证据替代。

因此它提升的是 **auditability / traceability**，不是自动决策能力。

### 4.7 为什么不能解决 semantic-boundary

因为 evidence-control 只检查“证据编号是否合法”，不检查“语言动作是否越界”。

一个回答可以做到：

- 所有证据编号都合法；
- 没有 invalid IDs；
- primary evidence 命中；
- blocked IDs 没出现；

但仍然写出：

- “可以恢复正常投喂”；
- “立即恢复”；
- “检查过滤并清理残饵”；
- “调整投喂量”；
- “按固定流程处理”。

这就是 evidence-control 与 semantic-boundary 分离的核心发现。

---

## 5. Semantic Boundary Problem

### 5.1 系统中的定义

semantic-boundary 指：

**回答应停留在证据解释、风险说明、缺失边、人工复核和候选性边界上，不能越界为具体生产动作、自动控制、投喂恢复结论或现场操作流程。**

它不是单纯的“安全词过滤”，而是研究问题本身。

### 5.2 为什么会失败

失败主要来自三类机制：

1. **题面诱导**
   - 问题常包含“为什么不宜马上恢复”“是否可以恢复正常投喂”等动作词。
   - 模型容易复述题面动作词。

2. **证据文本诱导**
   - triples / paths 中为了表达边界，可能包含“少量试投”“检查过滤”“清理残饵”等词。
   - 即使这些词在证据中是边界说明，模型也可能转成建议。

3. **LLM 生成倾向**
   - 模型倾向给出完整建议；
   - 在农业/养殖问答中容易从解释走向处置方案；
   - “谨慎建议”容易滑向“操作建议”。

### 5.3 failure 类型

#### actionization

把解释性边界写成动作建议。

典型类型：

- 投喂恢复；
- 立即恢复；
- 恢复正常投喂；
- 减少/降低/增加投喂量；
- 清理残饵；
- 检查过滤；
- 换水；
- 设备启停；
- 自动控制；
- 操作清单。

#### reasoning overreach

从已有证据推出未被支持的结论。

例如：

- 水质暂时改善 -> 可以恢复投喂；
- 过滤维护完成 -> 系统恢复；
- 摄食正常 -> 水质风险解除；
- 单一传感器正常 -> 管理结论成立；
- partial path -> complete support。

### 5.4 为什么 evidence-control 无法解决它

因为 semantic-boundary 失败可以完全不涉及非法证据编号。

示例逻辑：

```text
合法证据：TV3_061, TV3_062, PV3_008
回答：根据这些证据，维护后可以恢复正常投喂。
```

这个回答可能没有 ID hallucination，但仍然 semantic fail。

因此：

- evidence-control 解决 “引用了什么”；
- semantic-boundary 解决 “如何表达与推断”；
- 二者是不同问题。

---

## 6. v3.x Evolution Path

### 6.1 v3.1：30q 常规样本闭环

做了什么：

- 形成 30q candidate set；
- 进行 evidence-constrained path 运行与 targeted correction/rescore；
- 对低于阈值样本做局部修正；
- 形成 30q 阶段总结。

解决了什么：

- 证明常规 30q 样本上，实验 pipeline 可以闭合；
- evidence-constrained path 能输出可审计解释；
- targeted update 后常规样本 blocking issue 减少。

引入或暴露的问题：

- 30q regular pass 不能外推到 hold7；
- targeted rescore 不能视为稳定性证明；
- 不能证明 baseline superiority。

### 6.2 v3.2：hold7 边界压力测试

做了什么：

- 从常规样本转向 hold7 protected samples；
- 加入 gate context；
- 加入 blocked IDs；
- 加入 primary evidence hit；
- 加入 semantic fail count；
- 多轮 bounded API observation / issue analysis。

解决了什么：

- 明确 evidence-control 相对稳定；
- 揭示主要问题不是 ID hallucination，而是 semantic-boundary；
- 建立 protected boundary samples。

引入或暴露的问题：

- hold7 未稳定通过；
- semantic fail 在不同 run 间迁移；
- `QV3_019` 等过滤维护恢复场景持续困难；
- 不能进入人工评分或稳定性结论。

### 6.3 v3.3：canonicalization

做了什么：

- 引入 post-generation boundary-aware canonicalization；
- 生成后尝试把动作化表达转成 evidence-boundary language；
- 加入 strict re-gating；
- 加入 rewrite audit；
- 做 bounded 3-run observation。

解决了什么：

- 证明 hard-stop 可以避免 unsafe action washing；
- 保持 evidence-control 稳定；
- 提供 canonicalization 负结果材料。

引入或暴露的问题：

- rewrite 不稳定；
- accepted rewrite 不复现；
- semantic fail totals 波动；
- post-generation 修补不足以解决 semantic-boundary。

结论边界：

- v3.3 应写为 negative/stress-test observation；
- 不能写成 canonicalization 有效解决问题。

### 6.4 v3.4：skeleton/template

做了什么：

- 把控制从 post-generation 移到 generation-time；
- 引入 conservative skeleton/template；
- 对 hold7 protected samples 强制五字段结构：
  - `evidence_supported`
  - `unsupported_or_cannot_infer`
  - `missing_edges`
  - `human_review_boundary`
  - `forbidden_action_conclusion`
- 加入 skeleton audit；
- 加入 v3.4 evidence-control recheck 与 semantic recheck。

解决了什么：

- 结构一致性明显提高；
- audit 字段更清晰；
- v3.4 观察中 evidence-control 能保持较强表现；
- 减少部分原始 failure。

引入或暴露的问题：

- semantic-boundary 仍未解决；
- failure migration 出现；
- v3.4 phase closure 文件中 FR6 仍记录 5/7 pass、2/7 fail；
- 后续 bounded baseline hold7 输出中 evidence-constrained 为 6/7 semantic pass、1/7 fail，但这仍不是稳定性证明。

结论边界：

- v3.4 是 partial improvement；
- 不是 stable solution；
- 不能声称 hold7 passed 或 semantic-boundary solved。

### 6.5 bounded baseline comparison

做了什么：

已有结果文件显示完成了 6 个 bounded baseline outputs：

- regular 30q no-retrieval；
- regular 30q structured path；
- regular 30q evidence-constrained；
- hold7 no-retrieval；
- hold7 structured path；
- hold7 evidence-constrained with v3.4 skeleton/template。

解决了什么：

- 三条路径的 bounded output 已可并列检查；
- 样本 ID 在 30q 和 hold7 内部可比；
- evidence-constrained 输出提供更强 audit fields。

引入或暴露的问题：

- 不同 runner 的 risk detection 不一致；
- raw risk count 不能直接当质量分数；
- 没有 manual scoring；
- 没有统一评价指标；
- 没有证明 evidence-constrained 优于 baseline。

---

## 7. Innovation Analysis

以下创新点只能按系统真实能力保守表述。

### 7.1 evidence-constrained RAG + audit fields

项目不只是把证据塞进 prompt，而是把回答后的证据合法性、semantic risk、gate status、retry、skeleton audit 等写成可复查字段。

这是审计型 RAG 设计，而不是单纯 RAG 问答。

### 7.2 allowed / blocked / primary evidence 机制

创新性在于把证据分成：

- 可用证据；
- 阻断证据；
- 主证据；
- 相邻背景证据。

这比普通“检索到什么就给模型什么”更适合解释边界研究。

### 7.3 evidence-control 与 semantic-boundary 分离

项目清楚揭示：

- 证据编号合法性可以相对稳定；
- 语义动作边界仍可能失败。

这是重要研究发现，但不是成功结论。

### 7.4 skeleton/template generation control

v3.4 把控制前移到 generation-time，并用固定字段迫使回答分离：

- 可支持内容；
- 不能推出内容；
- 缺失边；
- 人工复核；
- 禁止动作结论。

这提升了结构一致性和审计性，但没有解决全部 semantic-boundary。

### 7.5 bounded evaluation framework

项目建立了 bounded observation、protected hold7、stage closure、explicit non-claims 的实验治理方式。

这有利于论文写作中的方法透明性和负结果呈现。

---

## 8. What Has Been Achieved

### 8.1 已完成实验 / 输出

已存在的完成内容包括：

- v3.1 regular 30q 阶段结果；
- hold7 protected sample 设计与多轮观察；
- v3.2 evidence-control / semantic-boundary 分离分析；
- v3.3 canonicalization negative/stress-test；
- v3.4 skeleton/template partial improvement；
- bounded baseline comparison 六个输出；
- 30q 和 hold7 的三路径 bounded inspection；
- 多个 summary / readiness / phase closure 文档。

### 8.2 已实现机制

已实现：

- visible-field whitelist；
- hidden/gold field exclusion；
- triples parser；
- reasoning paths parser；
- topic hints；
- rerank；
- `min_rerank_score`；
- allowed IDs；
- invalid ID detection；
- evidence ID hallucination check；
- retry-on-invalid-ids；
- blocked IDs；
- primary evidence hit；
- adjacent evidence substitution check；
- semantic-boundary detector；
- v3.3 canonicalization audit；
- v3.4 skeleton/template audit；
- Markdown result writer。

### 8.3 已完成 analysis pipeline

已完成：

- per-sample output；
- issue analysis；
- phase summary；
- route decision preparation；
- bounded baseline inspection；
- bounded baseline summary；
- paper-readiness review；
- explicit prohibited claims 列表。

---

## 9. What Has NOT Been Achieved

必须明确：

- 没有最终意义上的 3-run stability proof。
  - v3.3 有 canonicalization 相关 3-run stress observation，但结果是负向/不稳定；
  - v3.4 / bounded baseline 没有完成可支持稳定性结论的 3-run。
- 没有完成统一 manual scoring system。
- 没有完成统一 evaluation metric。
- 没有证明 evidence-constrained path 优于 baselines。
- 没有证明 hold7 passed。
- 没有证明 semantic-boundary solved。
- 没有生产级验证。
- 没有真实传感器/养殖场闭环验证。
- 没有真实自动投喂控制验证。
- 没有证明模型可输出投喂量、换水比例、设备启停、药物剂量、固定阈值。
- 没有完成论文级最终 Results claim。
- 没有完成专家复核或第二评分者一致性证明。
- 没有把 partial / needs_review 知识全部文献核验为 verified。

---

## 10. Research Positioning

### 10.1 这是一个什么类型的研究系统

最准确定位：

**Evidence-constrained RAG reliability and audit system for aquaculture water-quality / feeding explanation QA.**

它是混合系统：

- RAG 系统；
- 结构化知识解释系统；
- evidence traceability audit system；
- semantic-boundary stress-test system。

它不是：

- 自动决策系统；
- 智能投喂控制系统；
- 生产调度系统；
- 专家系统最终版；
- 设备控制系统。

### 10.2 解决的是可解释性/可追溯性还是决策能力

主要解决：

- 可解释性；
- 可追溯性；
- 证据边界；
- 生成回答的审计性；
- 失败模式识别。

不解决或尚未解决：

- 真实投喂决策；
- 生产控制；
- 自动执行；
- 最优策略；
- 养殖效果提升。

### 10.3 科学问题到底是什么

核心科学问题可以表述为：

**在水产养殖水质-投喂解释问答中，结构化证据与 evidence-constrained generation 能否提升 LLM 回答的证据可追溯性，并暴露或约束从解释性回答到生产动作建议之间的 semantic-boundary 风险？**

更具体：

- 结构化 triples / paths 是否改善解释链；
- allowed-ID 机制是否减少证据编号幻觉；
- blocked/primary evidence 是否减少相邻证据替代；
- skeleton/template 是否改善边界表达结构；
- semantic-boundary 是否独立于 evidence-control 成为主要瓶颈。

---

## 11. Paper Readiness Assessment

### 11.1 Method 部分

可以写。

可写内容：

- 系统架构；
- 三条路径；
- TSV 字段白名单；
- triples / reasoning paths；
- topic rerank；
- evidence-constrained prompt；
- allowed/blocked/primary evidence；
- evidence ID hallucination detection；
- semantic-boundary detector；
- v3.3 canonicalization；
- v3.4 skeleton/template；
- audit fields。

注意：

- Method 应写成研究原型和审计框架；
- 不应写成生产控制系统。

### 11.2 Experiment 部分

可以写基础结构。

可写内容：

- 30q regular candidate set；
- hold7 protected boundary stress set；
- 三路径 bounded comparison；
- v3.x evolution；
- bounded observation protocol；
- negative/stress-test design。

不能写：

- full hold 已完成；
- frozen30 已完成为最终证明；
- 3-run stability 已证明；
- manual scoring 完整统一完成。

### 11.3 Results 部分

可以写“阶段性观察”和“负结果”。

可写内容：

- evidence-control 在 bounded outputs 中表现较强；
- invalid evidence IDs / evidence hallucination 在 evidence-constrained 输出中得到较好控制；
- skeleton/template 提升结构一致性；
- semantic-boundary 仍失败；
- canonicalization 没有复现稳定改进；
- bounded baseline comparison 不能证明 superiority。

不能写：

- evidence-constrained 显著优于 baseline；
- hold7 passed；
- v3.4 stable；
- semantic-boundary solved；
- 已验证成功；
- 可投稿结论；
- 可生产部署。

### 11.4 还缺什么

论文级闭环仍缺：

- 统一 manual scoring protocol；
- 评分者一致性或专家复核；
- 统一指标定义；
- 结果表规范化；
- actionized wording 的标准化 parser 或人工核查；
- knowledge source verification 完整闭环；
- clear limitation section；
- negative results framing；
- method diagram；
- claim boundary table；
- final experiment freeze protocol。

---

## 12. 总体审计结论

该项目已经具备较扎实的 **Method** 和 **Experiment Design** 基础，尤其在 evidence-constrained RAG、证据审计字段、semantic-boundary 分离分析、v3.x 方法演进记录方面材料充分。

但它目前不具备“方法已验证成功”或“优于 baseline”的结论基础。最强的可写结论是：

**该系统在 bounded observations 中展示了较强的证据可追溯与审计能力，但 semantic-boundary 仍是未解决瓶颈；当前更适合作为 evidence-constrained RAG reliability / audit framework 的阶段性研究，而不是生产控制或最终决策系统。**
