---
name: "agent-spec-tool-first"
description: "Agent Spec Tool-First Workflow — 契约驱动 AI 编码。触发词：契约驱动、spec workflow、agent-spec、lifecycle、guard、契约验收、使用 agent-spec
---

# Agent Spec Tool-First Workflow

## 版本

v3.2.0 | 最后更新: 2026-03-19

## 核心概述

这是一个关于使用 `agent-spec` CLI 工具进行**契约驱动AI编码**的工作流规范。其核心思维模型是**审查点位移**——将人类注意力从"阅读代码差异"转移到"编写契约"。

### 传统模式 vs agent-spec 模式

```
传统: 编写 Issue (10%) → Agent 编码 (0%) → 阅读差异 (80%) → 批准 (10%)
agent-spec: 编写契约 (60%) → Agent 编码 (0%) → 阅读解释 (30%) → 批准 (10%)
```

## 七步工作流

### Step 1: 人类编写任务契约（60%注意力）

使用 `agent-spec init` 初始化规格文件：
```bash
agent-spec init --level task --lang zh --name "用户注册API"
```

契约包含：**意图、决策、边界、完成标准**

**关键原则**: 异常场景 ≥ 正常路径场景

### Step 2: 契约质量门禁

```bash
agent-spec parse specs/user-registration.spec
agent-spec lint specs/user-registration.spec --min-score 0.7
```

检查项：结构完整性、场景数量、动词清晰度、约束可量化性、决策覆盖率等

### Step 3: Agent 读取契约并生成计划

```bash
agent-spec contract specs/user-registration.spec
agent-spec plan specs/user-registration.spec --code . --format prompt
```

Agent 受三重约束：
- **决策** — 如何实现
- **边界** — 能修改什么文件
- **完成标准** — 何时算完成

### Step 4: Agent 自检生命周期（自动重试循环）

```bash
agent-spec lifecycle specs/user-registration.spec \
  --code . --change-scope worktree --format json --run-log-dir .agent-spec/runs
```

**四层验证序列**:
1. **lint** — 重查契约质量（防止篡改）
2. **StructuralVerifier** — 匹配 Must NOT 约束
3. **BoundariesVerifier** — 检查变更文件是否在允许范围内
4. **TestVerifier** — 执行绑定的测试

#### ⚠️ 铁律
> **没有通过生命周期的代码不算"完成"**

### Step 5: Guard 门禁（预提交/CI）

```bash
# Pre-commit hook
agent-spec guard --spec-dir specs --code . --change-scope staged
# CI
agent-spec guard --spec-dir specs --code . --change-scope worktree
```

### Step 6: 契约验收替代代码审查（30%注意力）

```bash
agent-spec explain specs/user-registration.spec --code . --format markdown
```

### Step 7: 标记和归档

```bash
agent-spec stamp specs/user-registration.spec --dry-run
```

## 快速命令参考表

| 命令 | 用途 | 使用时机 |
|------|------|----------|
| `agent-spec init` | 初始化新规格 | 开始新任务时 |
| `agent-spec contract <spec>` | 渲染任务契约 | 编码前 - 阅读执行计划 |
| `agent-spec plan --code .` | 生成计划上下文 | 编码前 - 代码库扫描 + 任务草图 |
| `agent-spec lint <spec>` | 规格质量检查 | 写完规格后，交给Agent之前 |
| `agent-spec lifecycle --code .` | 完整 lint + verify 流水线 | 编辑后 - 主要质量门禁 |
| `agent-spec guard --spec-dir specs --code .` | 仓库级全量检查 | 预提交/CI |
| `agent-spec explain --format markdown` | PR就绪的审查摘要 | 契约验收 |
| `agent-spec verify --code .` | 仅原始验证 | 只需verify不需要lint门禁时 |

## 判决结果解读

| 判决 | 含义 | 操作 |
|------|------|------|
| `pass` | 场景已验证 | 无需操作 |
| `fail` | 场景验证失败 | 阅读证据，修复代码 |
| `skip` | 测试未找到或未运行 | 添加缺失测试或修复选择器 |
| `uncertain` | AI存根/需手动审查 | 手动审查或启用AI后端 |

**重要规则: `skip` ≠ `pass`，四种判决是截然不同的。**

## 适用与不适用场景

| 场景 | 是否适用 | 原因 |
|------|----------|------|
| 有明确输入输出的功能 | ✅ 是 | 可表达确定性验收标准 |
| 可复现步骤的Bug修复 | ✅ 是 | "给定Bug X, 修复后则Y" |
| 探索性原型开发 | ❌ 否 | 尚不知道"什么是完成的" |
| 大型架构重构 | ❌ 否 | 边界难定义 |
| 安全/合规规则 | ✅ 是 (org.spec) | 编码一次，机械执行到处强制 |

## 重要提醒

在使用任何 `agent-spec` 命令前，**必须先检查CLI是否已安装**：

```bash
command -v agent-spec || cargo install agent-spec
```
