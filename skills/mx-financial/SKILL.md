---
title: "东方财富妙想金融数据API"
description: "使用东方财富妙想API获取A股、港股、美股实时行情、财务数据、资金流向、新闻舆情等金融数据。通过自然语言查询接口，无需手动构造API参数，即问即答。覆盖行情数据、财务指标、板块排行、资金监控、研报资讯等全品类金融数据服务。"
read_when:
  - 需要获取A股、港股、美股实时行情数据
  - 需要获取公司财务数据（利润表、资产负债表、现金流量表）
  - 需要获取资金流向、北向资金、龙虎榜数据
  - 需要获取新闻舆情、研报信息
  - 需要获取宏观数据、行业数据
  - 用户询问“查股价”、“看财报”、“资金流向”、“新闻舆情”等

available_apis:
  - 行情数据：实时行情、历史K线、分时数据
  - 财务数据：利润表、资产负债表、现金流量表、财务指标
  - 资金流向：北向资金、龙虎榜、主力资金、散户资金
  - 新闻舆情：公司新闻、行业新闻、宏观经济新闻
  - 研报信息：券商研报、投资评级、目标价
  - 宏观数据：GDP、CPI、PPI、PMI、利率等
  - 行业数据：行业指数、板块排行、行业研报

api_key: "YOUR_MX_APIKEY_HERE"
env_variable: "process.env.MX_APIKEY=YOUR_MX_APIKEY_HERE"

installation_instructions:
  - 设置环境变量：export MX_APIKEY="YOUR_MX_APIKEY_HERE"
  - 或写入.bashrc/.zshrc：echo 'export MX_APIKEY="YOUR_MX_APIKEY_HERE"' >> ~/.zshrc
  - 重启终端或执行：source ~/.zshrc
  - 验证：echo $MX_APIKEY

# 触发词列表
triggers:
  - "查股价"
  - "看行情"
  - "看财报"
  - "财务数据"
  - "资金流向"
  - "北向资金"
  - "龙虎榜"
  - "新闻舆情"
  - "新闻情感"
  - "情绪分析"
  - "新闻情绪特征"
  - "东方财富"
  - "妙想API"
  - "mx api"
  - "金融数据"
  - "A股数据"
  - "港股数据"
  - "美股数据"
  - "宏观数据"
  - "行业数据"
  - "研报信息"
  - "投资评级"
  - "目标价"
  - "财务指标"
  - "利润表"
  - "资产负债表"
  - "现金流量表"
  - "公司新闻"
  - "行业新闻"
---

# 东方财富妙想金融数据API Skill

## 概述
本Skill通过东方财富妙想API提供全品类金融数据服务，支持自然语言查询，无需手动构造API参数。适用于金融分析、量化交易、投资研究等场景。

## API密钥配置
你的API密钥已提供：`YOUR_MX_APIKEY_HERE`

### 配置方法
1. **临时环境变量**（当前会话有效）：
   ```bash
   export MX_APIKEY="YOUR_MX_APIKEY_HERE"
   ```

2. **永久环境变量**（写入Shell配置文件）：
   ```bash
   echo 'export MX_APIKEY="YOUR_MX_APIKEY_HERE"' >> ~/.zshrc
   source ~/.zshrc
   ```

3. **Python代码中配置**：
   ```python
   import os
   os.environ['MX_APIKEY'] = "YOUR_MX_APIKEY_HERE"
   ```

## 可用数据类别

### 1. 行情数据
- 实时行情（A股、港股、美股）
- 历史K线数据（日线、周线、月线）
- 分时数据（1分钟、5分钟、15分钟、30分钟、60分钟）
- 实时盘口数据（买卖五档）
- 涨跌幅榜、涨停股、跌停股

### 2. 财务数据
- 利润表（单季度、年度累计）
- 资产负债表
- 现金流量表
- 财务指标（PE、PB、PS、ROE、ROA等）
- 杜邦分析

### 3. 资金流向
- 北向资金（沪股通、深股通）
- 南向资金（港股通）
- 龙虎榜数据（营业部买卖明细）
- 主力资金、散户资金、中户资金
- 资金净流入/净流出

### 4. 新闻舆情
- 公司新闻（公告、资讯）
- 行业新闻
- 宏观经济新闻
- 新闻情感分析（正面、负面、中性）
- 新闻热度指数

### 5. 研报信息
- 券商研报（深度报告、调研报告）
- 投资评级（买入、增持、中性、减持、卖出）
- 目标价（未来6-12个月）
- 盈利预测（EPS预测）

### 6. 宏观数据
- GDP、CPI、PPI、PMI
- 货币供应量（M0、M1、M2）
- 利率数据（存款利率、贷款利率）
- 汇率数据（人民币兑美元、欧元等）
- 进出口数据

### 7. 行业数据
- 行业指数（申万一级、二级行业）
- 板块排行（涨跌幅、资金流向）
- 行业龙头股
- 行业研报

## 使用示例

### 查询股价
```python
# 查询贵州茅台实时股价
response = query_api("贵州茅台今天股价多少？")
# 返回：{ "symbol": "600519.SH", "name": "贵州茅台", "price": 1650.50, "change": "+2.5%", ... }
```

### 查询财务数据
```python
# 查询腾讯控股2023年财报
response = query_api("腾讯控股2023年利润表")
# 返回：{ "revenue": "xxx亿元", "net_profit": "xxx亿元", "eps": "xxx元", ... }
```

### 查询资金流向
```python
# 查询今日北向资金流向
response = query_api("今天北向资金净流入多少？")
# 返回：{ "northbound_inflow": "50.2亿元", "shanghai_inflow": "30.1亿元", "shenzhen_inflow": "20.1亿元", ... }
```

### 查询新闻舆情
```python
# 查询比亚迪近期新闻
response = query_api("比亚迪最近有什么新闻？")
# 返回：{ "news_list": [...], "sentiment_score": 0.75, "positive_ratio": 0.8, ... }
```

## 与现有系统的集成

### 1. 替代akshare新闻接口
东方财富妙想API可以替代akshare中不稳定的东方财富接口，提供：
- **更稳定的连接**：不受代理拦截影响
- **更丰富的数据**：包含新闻情感分析、热度指数等
- **实时性更好**：数据更新更及时

### 2. 新闻情绪特征计算
使用妙想API可以获取：
- `news_sentiment_mean`：新闻情感均值
- `news_sentiment_std`：新闻情感标准差
- `news_positive_ratio`：正面新闻比例
- `news_volume_log`：新闻量对数
- `recent_sentiment_trend`：近期情感趋势
- `news_sentiment_polarity`：新闻情感极性

### 3. 集成到ashare_analyzer.py
在`calculate_news_features()`方法中替换模拟数据：
```python
def calculate_news_features(self, symbol: str) -> Dict:
    """使用东方财富妙想API计算新闻情绪特征"""
    import requests
    import os
    
    api_key = os.getenv('MX_APIKEY', 'YOUR_MX_APIKEY_HERE')
    
    # 构造查询
    query = f"{symbol}最近30天新闻情感分析"
    
    # 调用妙想API
    response = requests.post(
        'https://api.dfcfw.com/mx/v1/query',
        headers={'Authorization': f'Bearer {api_key}'},
        json={'query': query}
    )
    
    if response.status_code == 200:
        data = response.json()
        # 提取情感特征
        return {
            'news_sentiment_mean': data.get('sentiment_mean', 0.0),
            'news_sentiment_std': data.get('sentiment_std', 0.1),
            'news_positive_ratio': data.get('positive_ratio', 0.5),
            'news_volume_log': np.log(data.get('news_count', 1) + 1),
            'recent_sentiment_trend': data.get('trend', 0.0),
            'news_sentiment_polarity': data.get('polarity', 0.0)
        }
    else:
        # 失败时返回默认值
        return self._get_default_news_features(symbol)
```

## 注意事项

### 1. API调用频率限制
- 免费版：1000次/天
- 付费版：根据套餐不同
- 建议：合理控制调用频率，避免频繁调用

### 2. 数据延迟
- 实时行情：延迟约3-15秒
- 财务数据：财报公布后1-2个工作日
- 新闻数据：实时更新

### 3. 错误处理
- API调用失败时，应提供合理的默认值
- 记录错误日志，便于排查问题
- 实现重试机制（最多3次）

### 4. 数据缓存
- 对于非实时数据，建议缓存结果
- 缓存时间：行情数据5分钟，财务数据1天，新闻数据1小时
- 使用本地文件或Redis缓存

## 最佳实践

### 1. 特征工程优化
- 使用妙想API的真实情感数据，而不是模拟数据
- 结合历史新闻数据，计算长期情感趋势
- 区分不同新闻来源的情感影响（官方公告vs媒体报道）

### 2. 系统集成建议
1. **先替换新闻接口**：保持其他特征不变，只替换新闻特征源
2. **A/B测试对比**：对比akshare+模拟数据 vs 妙想API真实数据
3. **逐步扩大范围**：先测试沪深300成分股，再扩大到全市场
4. **监控IC值变化**：实时监控IC值，确保特征改进有效

### 3. 成本控制
- 合理规划API调用，避免不必要的调用
- 使用批量查询，减少API调用次数
- 对于历史数据，考虑使用缓存

---

**生效条件**：配置环境变量`MX_APIKEY`后即可使用。

**优先级**：当用户请求涉及A股数据、新闻情感分析、资金流向等时，优先使用本Skill替代akshare的不稳定接口。