---
name: "agent-spec-authoring"
description: "编写和编辑 agent-spec 契约文件。触发词：write spec, create spec, edit spec, new spec, spec authoring, task contract, .spec file, BDD scenario, acceptance criteria, completion criteria, test selector, boundary, constraint, 写 spec, 创建规格, 编辑合约, 任务合约, 验收标准, 完成条件, BDD 场景, 测试选择器
---

# Agent Spec Authoring

## 版本

v3.2.0 | 最后更新: 2026-03-19

## 触发关键词

`write spec`, `create spec`, `edit spec`, `new spec`, `spec authoring`, `task contract`, `.spec file`, `.spec.md file`, `BDD scenario`, `acceptance criteria`, `completion criteria`, `test selector`, `boundary`, `constraint`, `intent`, `decision`, `out of scope`, `写 spec`, `创建规格`, `编辑合约`, `任务合约`, `验收标准`, `完成条件`, `BDD 场景`, `测试选择器`, `约束`, `意图`, `决策`, `边界`, `排除范围`

## 核心哲学

**合约不是模糊的 Issue，而是一份精确的规范**：

```
传统方式: 人工审查 500 行代码 diff（慢、易出错）
agent-spec: 人工编写 50-80 行合约（快、高价值）
           机器根据合约验证代码（确定性）
```

编写合约是 agent-spec 工作流中**最高价值的人类活动**。

## 快速参考

| 章节 | 中文标题 | 英文标题 | 用途 |
|------|----------|----------|------|
| Intent | `## 意图` | `## Intent` | 做什么以及为什么 |
| Decisions | `## 已定决策` / `## 决策` | `## Decisions` | 固定的技术选择 |
| Boundaries | `## 边界` | `## Boundaries` | 允许/禁止/范围外 |
| Completion Criteria | `## 验收标准` / `## 完成条件` | `## Completion Criteria` | BDD 场景 |
| Out of Scope | `## 排除范围` | `## Out of Scope` | 明确排除的项目 |

## 硬性语法规则

1. **每行只使用一个支持的部分标题**
2. **场景写作**: 使用裸 DSL 行如 `Scenario:` / `场景:`，避免使用 `### Scenario:` 形式
3. **不要发明额外的顶级部分**
4. **编写后必须运行**:
   ```bash
   agent-spec parse <file>
   agent-spec lint <file> --min-score 0.7
   ```

## 四要素

### 1. Intent（意图）

```spec
## Intent
为现有的认证模块添加用户注册 endpoint。新用户通过邮箱+密码注册，
注册成功后发送验证邮件。这是用户体系的第一步，后续会在此基础上
添加登录和密码重置。
```

规则：
- 聚焦"做什么以及为什么"
- 提及上下文（已存在什么、适配位置）
- 保持 2-4 句话

### 2. Decisions（已定决策）

```spec
## Decisions
- 路由: POST /api/v1/auth/register
- 密码哈希: bcrypt, cost factor = 12
- 验证 Token: crypto.randomUUID(), 存数据库, 24h 过期
- 邮件: 使用现有 EmailService，不新建
```

规则：
- 只包含**已固定**的选择
- 包含具体技术、版本、参数
- Agent 无需质疑这些选择
- **每个决策必须有至少一个场景覆盖**

### 3. Boundaries（边界）

```spec
## Boundaries
### Allowed Changes
- crates/api/src/auth/**
- crates/api/tests/auth/**
- migrations/

### Forbidden
- 不要添加新的 npm/cargo 依赖
- 不要修改现有的登录 endpoint
- 不要在注册流程中创建 session

## Out of Scope
- 登录功能
- 密码重置
- OAuth 第三方登录
```

### 4. Completion Criteria（完成条件）

```spec
## Completion Criteria
场景: 注册成功 ← 1 happy path
测试: test_register_returns_201
假设 不存在邮箱为 "alice@example.com" 的用户
当 客户端提交注册请求:
  | 字段   | 值              |
  | email  | alice@example.com |
  | password | Str0ng!Pass#2026 |
那么 响应状态码为 201
并且 响应体包含 "user_id"

场景: 重复邮箱被拒绝 ← exception path 1
测试: test_register_rejects_duplicate_email
假设 已存在邮箱为 "alice@example.com" 的用户
当 客户端提交相同邮箱的注册请求
那么 响应状态码为 409

场景: 弱密码被拒绝 ← exception path 2
测试: test_register_rejects_weak_password
假设 不存在邮箱为 "bob@example.com" 的用户
当 客户端提交密码为 "123" 的注册请求
那么 响应状态码为 400

场景: 缺少必填字段 ← exception path 3
测试: test_register_rejects_missing_fields
当 客户端提交缺少 email 字段的注册请求
那么 响应状态码为 400
```

**关键原则：异常场景数量 >= 快乐路径场景数量**

## BDD 步骤关键词

| 英文 | 中文 | 用途 |
|------|------|------|
| `Given` | `假设` | 前置条件 |
| `When` | `当` | 动作 |
| `Then` | `那么` | 预期结果 |
| `And` | `并且` | 额外步骤（同类型） |
| `But` | `但是` | 负面额外步骤 |

## 测试选择器模式

### 简单选择器

```spec
Scenario: Happy path
Test: test_happy_path
Given precondition
When action
Then result
```

### 结构化选择器（跨包）

```spec
Scenario: Cross-crate verification
Test:
  Package: spec-gateway
  Filter: test_contract_prompt_format
Given a task spec
When verified
Then passes
```

## 常见错误

| 警告 | 原因 | 修复 |
|------|------|------|
| `vague-verb` | "handle", "manage", "process" | 具体化 |
| `unquantified` | "fast", "efficient" | 添加指标 |
| `testability` | 无法机械验证 | 使用可观察断言 |
| `coverage` | 无覆盖场景 | 添加场景 |
| `determinism` | 非确定性措辞 | 移除 "should", "might" |
| `implicit-dep` | 缺少测试选择器 | 添加 `Test:` |

## 编写检查清单

| # | 检查项 | 原因 |
|---|--------|------|
| 1 | Intent 是 2-4 句聚焦的话 | Agent 需要明确方向 |
| 2 | Decisions 具体（技术、版本、参数） | Agent 不应选择技术 |
| 3 | Boundaries 有 Allowed Changes 的路径 glob | 支持机械执行 |
| 4 | 异常场景 >= 快乐路径场景 | 强制提前考虑边界情况 |
| 5 | 每个场景有 `Test:` 选择器 | TestVerifier 需要运行 |
| 6 | 步骤使用确定性措辞 | "returns 201" 不是 "should return 201" |
| 7 | `agent-spec lint` 分数 >= 0.7 | Agent 开始前的质量门 |

## 升级路径

- **Authoring → Planning**: 合约通过 lint 后，用 `agent-spec plan --code . --format prompt` 生成计划上下文
- **Authoring → Implementation**: 合约通过 lint 后，切换到 `agent-spec-tool-first`
- **Implementation → Authoring**: 如果 Agent 在实现过程中发现需要更新合约，先更新合约，重新 lint，然后恢复实现
