我已经对你上传的 **3 个文件治理产物**做了独立复核，包括两个 TSV 的行数、分类统计、目标路径和哈希关系。

## 一、独立审查结论

```text
DIRECTORY_ORGANIZATION_PLAN_REVIEW =
PASS_WITH_ONE_MANDATORY_PRE_STAGE2F_C_INPUT_CHECK
```

文件整理方案本身可以通过。

我独立复算得到：

```text
Inventory rows                         = 1287
Authoritative/control files            = 20
Duplicate groups                       = 36
Misplaced Stage2F files                = 14
Future copy candidates                 = 13
Existing byte-identical target         = 1
Files proposed for move                = 0
Files proposed for delete              = 0
Unresolved files                       = 20
```

这些数字与 Codex 汇报一致。

### 关键核对结果

1. **14 个误放文件识别正确**
   - 13 个需要以后复制到正确的 Stage2F 目录；
   - 1 个目标目录中已经存在字节完全相同的副本，不应再次复制。
2. **13 个复制目标当前不存在**
   - 因此只要使用 `no-overwrite` 规则，整理风险很低。
3. **现有重复文件不应删除**
   - 36 组重复大多来自历史实验、备份包和版本链；
   - 目前保留是正确的。
4. **20 个 unresolved 文件没有实质问题**
   - 全部是 `.DS_Store`；
   - 它们不是研究数据，也不是权威冲突；
   - 保持 `UNRESOLVED_NO_MOVE` 即可。
5. **没有发现权威文件冲突**
   - Stage2E final 46-object、87-row ledger、reverse map 和 closure review 保持原位；
   - Stage2F-A 权威版本是 v2.1；
   - Stage2F-B 权威版本是 v2；
   - Stage2F-C 当前只有 decision、instruction 和 README，没有执行结果。

所以，这次只读盘点是有效的，没有偷偷搬家，也没有把历史文件“优化”进虚空。难得自动化工具克制住了自己。

------

# 二、现在应该怎么整理

现在可以进入一个非常窄的文件整理任务：

```text
STAGE2F_FILE_GOVERNANCE_BOUNDED_COPY_ONLY
```

只做：

```text
13 个文件：
从 stage2e_coverage_audit_inputs/01_materialized_inputs/
复制到相应 Stage2F 目录

原文件全部保留
```

不做：

```text
NO move
NO delete
NO rename
NO overwrite
NO deduplication
NO Git commit
```

## 实际复制分布

### 复制到 Stage2F-A

目标目录：

```text
results_v3/stage2f_formal_admission_design/
```

需要复制 5 个尚不存在的文件：

```text
stage2f_architecture_v2_1_support_semantics_normalization_codex_instruction_v1.md

stage2f_formal_admission_architecture_codex_instruction_v1.md

stage2f_formal_admission_architecture_stage_decision_v1.md

stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md

stage2f_gpt_independent_architecture_v2_review_v1.md
```

下面这个已经存在完全相同的目标副本，不再复制：

```text
stage2f_architecture_bounded_correction_codex_instruction_v1.md
```

------

### 复制到 Stage2F-B

目标目录：

```text
results_v3/stage2f_pre_admission_audit/
```

复制 6 个：

```text
stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md

stage2f_gpt_independent_pre_admission_audit_review_v1.md

stage2f_pre_admission_audit_bounded_correction_codex_instruction_v1.md

stage2f_pre_admission_audit_bounded_correction_execution_decision_v1.md

stage2f_pre_admission_readiness_audit_codex_instruction_v1.md

stage2f_pre_admission_readiness_audit_execution_method_decision_v1.md
```

------

### 复制到 Stage2F-C

目标目录：

```text
results_v3/stage2f_atomicity_decomposition_assessment/
```

复制 2 个：

```text
stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md

stage2f_atomicity_decomposition_assessment_execution_decision_v1.md
```

合计：

```text
Stage2F-A = 5
Stage2F-B = 6
Stage2F-C = 2

TOTAL = 13
```

------

# 三、发现了一个进入 Stage2F-C 前必须处理的问题

盘点报告明确显示：

```text
PDF files found under results_v3 = 0
```

也就是说，当前 `results_v3` 下没有 PDF。

这不代表整个项目没有 PDF，因为本次只扫描了：

```text
/Users/cuihuafang/projects/LightRAG/results_v3
```

PDF 可能在：

```text
项目其他目录
Downloads
单独文献目录
已有全文文本目录
```

但 Stage2F-C 指令要求核对：

```text
Results
Methods
Tables
Figures
统计检验
locator
```

所以在正式运行 Stage2F-C 前，必须先确认：

```text
13 个 blocker 对应的本地 PDF 或全文文本究竟在哪里
```

否则 Codex 到时候只能面对一堆 locator 名称，像拿着藏宝图却发现地图边缘被咖啡泡没了。

------

# 四、最安全的下一任务

建议下一次 Codex 任务做一个**最大安全合并版**，只包含两个模块：

## 模块 A：执行13文件安全复制

规则：

```text
copy only
keep originals
no overwrite
source-target SHA-256 identical
```

## 模块 B：Stage2F-C 输入位置预检

只定位，不做学术判断：

```text
在整个 LightRAG 项目目录中
查找13个blocker对应的本地PDF、全文文本或已有提取材料
```

输出：

```text
parent_object_id
source/work/reference
available_local_evidence_path
evidence_file_type
readability_status
result_locator_available
method_locator_available
```

这一轮仍然：

```text
NO Stage2F-C assessment
NO child proposal
NO readiness change
NO experiment
```

------

# 五、之后的正确顺序

```text
当前盘点审查完成
        ↓
13文件安全复制
+
Stage2F-C输入位置预检
        ↓
GPT复核复制和输入可用性
        ↓
Stage2F-C atomicity assessment
        ↓
GPT独立学术审查
        ↓
授权实际atomic decomposition
        ↓
formal admission
        ↓
canonical evidence layer / KB
        ↓
模型与方法冻结
        ↓
正式实验
```

所以现在依旧**不能直接继续实验**。

当前所谓“继续项目进程”，准确说是继续：

```text
证据层正式化进程
```

不是调用模型跑结果。

------

## 当前正式决定

```text
FILE_INVENTORY_REVIEW = PASS

ORGANIZATION_PLAN = APPROVED

AUTHORIZED_NEXT_SCOPE_PROPOSAL =
13-FILE BOUNDED COPY
+
STAGE2F-C LOCAL EVIDENCE INPUT LOCATION PREFLIGHT

STAGE2F_C_ASSESSMENT = NOT_YET_AUTHORIZED

FORMAL_ADMISSION = NO

EXPERIMENT = NO
```

> **建议留档：**
> `results_v3/stage2f_file_governance/stage2f_gpt_independent_directory_organization_plan_review_v1.md`

下一条 Codex 指令会严格限定为“13 文件复制 + 本地证据位置预检”，不进入 Stage2F-C 学术判断。请回复：

```text
确认执行整理和输入预检
```