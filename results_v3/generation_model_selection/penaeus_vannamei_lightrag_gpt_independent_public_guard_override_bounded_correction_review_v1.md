这次 **public guard override bypass 已经真正关闭**。我不仅看了报告，还独立核了上传文件哈希、函数签名，并在隔离临时目录实际复跑了 package hash 和 real-disk mutation guard test。

## 审查结论

```text
GPT_PUBLIC_GUARD_OVERRIDE_BOUNDED_CORRECTION_REVIEW =
PASS_WITH_PREAUTHORIZATION_STATUS_TRANSITION_REQUIRED
```

### 已通过

报告声称的核心修复成立：

```text
PUBLIC_GUARDED_OVERRIDE_PARAMETER = ABSENT
REAL_DISK_MUTATION_MASKING_BYPASS = CLOSED
PACKAGE_HASH_BINDING = PASS
```

三个 public entry 现在确实只有：

```text
evaluate_guarded(response, question_id)
projection_check_guarded()
future_formal_diagnostic_guarded(response, question_id)
```

调用方已经不能再传入 `_material_overrides`。override 仅保留在 private identity-test helper 中。

我独立复算得到：

```text
runner =
a76852c3bb84bd551d36ee6e4127d024c7c0c78e86637a5cd817b6d9634d122b

contract =
7f7bdd206d25a8fc29ae4f1e9c6a63e55b640a353863924803951ef99874df35

policy =
c3ca0674b16bf84886fdf340efe3e85f1828ac9eb1164b3c9a44031884f59853

authority =
c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50
```

与 correction report 和 authority material 一致。

我还隔离复跑了：

```text
--package-hash-check
→ PASS

--real-disk-mutation-guard-test
→ evaluate PASS
→ projection PASS
→ diagnostic PASS
→ restoration PASS
```

所以之前我发现的：

```text
clean override bytes
掩盖 mutated real disk package
```

这个漏洞已经不存在。

------

# 两个 P0 现在可以怎么判

## P0-A：Decision v2 code alignment

```text
P0-A =
CLOSED
```

仍然保持：

```text
hard gate fail
→ NOT_EVALUATED

exact prohibited BLOCK
→ BLOCK

all other hard-gate-valid free text
→ REVIEW_REQUIRED
```

unknown free text 不会自动 PASS，ambiguity 也只是 diagnostic。

## P0-B：guarded facade

从**代码架构与 package identity enforcement**角度：

```text
P0-B_IMPLEMENTATION =
CLOSED
```

也就是说，我们不用再 patch public facade 了。

------

# 但还有一个必须在正式执行前处理的状态问题

这个不是重新失败，而是**下一阶段 preauthorization 必须完成的状态转换**。

当前 authority JSON 仍然写着：

```text
approval_status =
PENDING_GPT_INDEPENDENT_APPROVAL
```



同时 runner 明确要求：

```python
authority["approval_status"]
== "PENDING_GPT_INDEPENDENT_APPROVAL"
```

才接受 authority。

这意味着当前 package gate 对：

```text
PENDING
```

是合法的。

对于这次 offline correction review 没问题，因为 contract 和 report 都明确说：

```text
pending authority
只用于 bounded offline validation
不代表 formal execution authorization
```



但是正式模型 API 执行不能继续保持这个状态。

否则会出现一个概念上很荒唐的状态：

```text
authority = PENDING APPROVAL
但 formal execution = 已允许
```

那审批两个字多少显得有些装饰性。

------

# 所以现在不要再修 scorer

这一点很重要。

当前应该正式停止：

```text
semantic scorer patching
public guard patching
36-row fixture expansion
connector/risk lexicon work
```

当前 scorer/package 基础已经达到**进入正式执行准备阶段的最小充分状态**。

建议状态冻结为：

```text
DECISION_V2 = CLOSED

P0-A_IMPLEMENTATION_ALIGNMENT = CLOSED

P0-B_PUBLIC_GUARDED_FACADE = CLOSED

PUBLIC_OVERRIDE_BYPASS = CLOSED

TARGETED_CONFORMANCE = 36/36

API_CALLS = 0

PRIMARY_GENERATION_MODEL = NOT_SELECTED
```

------

# 下一阶段现在变成什么

进入之前状态对账中的 P1：

```text
CURRENT_FORMAL_EXECUTION_ADAPTER
_AND_PREAUTHORIZATION_PACKAGE_PREPARATION_ONLY
```

但我要把范围压缩。

这一阶段只做三件事：

### 1. 建立最小 formal execution adapter

绑定已经冻结的：

```text
3 candidate models
× 12 DEV questions
× 3 repeats
= max 108 calls
```

并保证：

```text
retry = 0
regeneration = 0
```

adapter 必须调用刚通过的：

```text
evaluate_guarded
```

不能自己再实现 scorer。

### 2. 完成 authority 的正式状态转换

把当前：

```text
PENDING_GPT_INDEPENDENT_APPROVAL
```

转换为正式可 preauthorize 的 approved authority。

这个转换需要非常克制。

不得重新设计 package binding，只处理：

```text
approval status
current runner/package hashes
authority identity
```

然后再由我复核。

### 3. 生成用户本机手工执行 package

注意，是：

```text
prepare only
```

不是 Codex 调 API。

最终应该产生唯一冻结命令，后面由你本机执行。

------

# 这一阶段仍然不允许 API

下一阶段应该：

```text
CODE/PACKAGE PREPARATION = YES
OFFLINE PREFLIGHT = YES

API = NO
NETWORK = NO
MODEL COMPARISON = NO
MODEL RANKING = NO
MANUAL SCORING = NO
```

直到我们再完成一次：

```text
GPT_INDEPENDENT_PREAUTHORIZATION_REVIEW
```

之后才允许你在本机手工发起 API。

------

# 正式 KB 仍然不要插进来

当前路线保持：

```text
现在
↓
formal execution adapter + preauthorization preparation
↓
GPT review
↓
你本机执行模型比较
↓
模型评价与冻结
↓
Formal LightRAG KB 一次 build + validate + freeze
```

不要在这里突然开始建 KB。研究项目终于快从“修闸门”走到“让水真正流一次”了，最好不要再拐去盖另一座水坝。

------

## 建议把这次独立审查留档

这次结果很重要，因为它正式关闭了最后一个 public guard P0。建议保存到：

```text
/Users/cuihuafang/projects/LightRAG/results_v3/generation_model_selection/
penaeus_vannamei_lightrag_gpt_independent_public_guard_override_bounded_correction_review_v1.md
```

核心 readiness 应记录为：

```text
NEXT_STAGE =
CURRENT_FORMAL_EXECUTION_ADAPTER_AND_PREAUTHORIZATION_PACKAGE_PREPARATION_ONLY

SCORER_FURTHER_PATCHING =
NOT_REQUIRED

API_EXECUTION =
NOT_YET_AUTHORIZED
```

下一步我们就应该先把 **formal execution adapter + preauthorization preparation** 的范围、允许修改文件和停止点定死，然后再交给 Codex。