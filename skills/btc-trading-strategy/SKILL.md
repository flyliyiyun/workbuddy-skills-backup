---
name: btc-trading-strategy
description: >-
  BTC 专属交易策略系统，融合 Paul Wei 区间金字塔策略与 EMA 技术指标策略。
  提供回测引擎、仓位管理计算、策略切换建议、OKX 实时数据集成。
  覆盖：BTC 行情分析、策略回测、仓位计算、风险管理、金字塔加仓/止盈计划生成。
  触发词：BTC策略、比特币交易、金字塔策略、BTC回测、BTC仓位管理、区间交易、
  加仓计划、止盈计划、BTC分析、比特币分析、OKX BTC、BTC-USDT、
  crypto trading strategy、BTC pyramid、position sizing。
allowed-tools: Read,Bash
version: 1.0.0
---

# BTC 交易策略系统

融合 Paul Wei 金字塔策略与 EMA 技术指标的 BTC 专属交易系统。

---

## 核心理念

**震荡市思维 > 趋势市思维**

不做单边押注，在限定波动区间内通过递进式分批布局多空仓位，捕捉震荡价差。

---

## 策略矩阵

### 策略 A：Paul Wei 金字塔策略（新增）

适用场景：区间震荡行情

核心逻辑：
1. 确定价格区间（上方止盈区、下方加仓区）
2. 提前挂单等待价格触碰（不追涨杀跌）
3. 到达止盈区：分批平仓 70%，锁定利润
4. 到达加仓区：预留资金分批加仓，拉低均价
5. 底仓低杠杆（3x），清算价设得极远

详细策略说明见 `references/paul_wei_strategy.md`

### 策略 B：EMA 趋势策略（现有）

适用场景：单边趋势行情

核心逻辑：
1. EMA50 上穿 EMA200 → 牛市信号，做多
2. EMA50 下穿 EMA200 → 熊市信号，做空或观望
3. RSI 辅助判断超买超卖
4. ATR 设定止损距离

### 策略 C：组合策略（推荐）

根据市场状态动态切换：
- **趋势市**（EMA50/200 明确分离）→ 策略 B 主导
- **震荡市**（EMA50/200 缠绕）→ 策略 A 主导
- **转换期**（EMA 即将交叉）→ 减仓观望

---

## 回测引擎

### 运行金字塔策略回测

```bash
# 使用真实数据
python3 scripts/btc_pyramid_backtest.py --data BTC-USDT-1d.csv --initial-capital 10000

# 使用模拟数据（演示）
python3 scripts/btc_pyramid_backtest.py

# 自定义参数
python3 scripts/btc_pyramid_backtest.py --pyramid-levels 5 --tp-ratio 0.7 --initial-capital 50000
```

回测脚本位置：`scripts/btc_pyramid_backtest.py`

### 数据获取

**优先级**：
1. OKX 实时 API（`btc_backtest_local.py` 已有集成）
2. Paul Wei 仓库数据：`https://github.com/bwjoke/BTC-Trading-Since-2020`
3. Binance 公开 API

---

## 仓位计算器

### 金字塔仓位计算模板

给定当前价格 P、可用资金 C、金字塔层数 N：

```
底仓 = C × 30% × 杠杆(3x) / P
预留资金 = C × 70%

止盈区（上方）：
  第 i 层止盈价 = P × (1 + 5% × i/N)
  第 i 层止盈量 = 底仓 × 70% / N

加仓区（下方）：
  第 i 层加仓价 = P × (1 - 15% × i/N)
  第 i 层加仓量 = 预留资金 × 杠杆 / (N × 加仓价)

清算价 = 持仓均价 × (1 - 66%)
```

### 快速生成加仓/止盈计划

当用户说"帮我生成加仓计划"或"计算止盈价位"时：
1. 获取当前 BTC 价格（通过 OKX API 或 neodata）
2. 确认用户资金量和风险偏好
3. 按上述模板计算各层挂单价格和数量
4. 以表格形式输出完整计划

---

## 与现有系统的集成

### 数据源集成

| 数据类型 | 来源 | 优先级 |
|----------|------|--------|
| BTC 实时行情 | OKX API | 1 |
| BTC 历史数据 | OKX / Binance / Paul Wei 仓库 | 1 |
| A 股/宏观参考 | NeoData / mx-financial | 2 |
| 链上数据 | wsnb.online / Glassnode | 3 |

### 自动化任务集成

已有自动化：
- `btc`：每日 BTC 策略执行（EMA 指标）
- `btc-2`：每日 22:00 回测

**建议增强**：在 `btc` 自动化中增加金字塔策略判断，当市场处于震荡状态时自动推荐策略 A。

### 与 trading-agent / ai-hedge-fund 的关系

- **trading-agent**（11 Agent 辩论制）：适用于 A 股全流程分析，BTC 分析可复用但数据源需调整
- **ai-hedge-fund**（19 大师投票制）：同上
- **btc-trading-strategy**（本 Skill）：BTC 专属，更轻量，可直接与 OKX 交互执行

**使用判断**：
- "分析 BTC 该不该买" → 如果用户需要深度多空分析，调用 trading-agent 或 ai-hedge-fund
- "BTC 策略回测/仓位计算/加仓计划" → 使用本 Skill

---

## 参考资料

- `references/paul_wei_strategy.md` — Paul Wei 金字塔策略详解、数据集说明、与 OKX 策略对比
- `references/okx_current_setup.md` — 当前 OKX BTC 自动化部署参考
- `scripts/btc_pyramid_backtest.py` — 金字塔策略回测脚本

---

## 踩坑经验

（以下由 AI 在实际使用中自动积累，请勿手动删除）
