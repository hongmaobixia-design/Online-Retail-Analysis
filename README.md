**# Online Retail E-commerce Data Analysis

基于 Python 与 Power BI 的电商销售及客户行为分析项目

## 1. 项目简介（Project Overview）

本项目基于 Online Retail 电商交易数据集，利用 Python 进行数据清洗、探索性数据分析及客户价值分析，并通过 Power BI 构建交互式商业数据分析仪表盘。

项目从电商经营视角出发，围绕销售表现、商品表现、客户消费行为三个核心方向展开分析，探索销售趋势、畅销商品、核心市场以及不同价值客户的消费特征，为电商企业优化经营策略和客户关系管理提供数据支持。

## 2. 项目目标（Project Objectives）

- 分析电商平台整体销售表现及订单情况。
- 探索不同月份的销售变化趋势。
- 识别销售额较高的国家及热门商品。
- 分析客户消费行为与客户价值。
- 基于 RFM 模型对客户进行分群。
- 使用 Power BI 构建交互式数据可视化仪表盘。

## 3. 数据集介绍（Dataset）

数据集：Online Retail

数据来源：UCI Machine Learning Repository

数据时间范围：2010年12月1日—2011年12月9日。

原始数据包含约 54 万条交易记录，主要字段包括：

| 字段 | 含义 |
|---|---|
| InvoiceNo | 订单编号 |
| StockCode | 商品编号 |
| Description | 商品描述 |
| Quantity | 商品购买数量 |
| InvoiceDate | 交易时间 |
| UnitPrice | 商品单价 |
| CustomerID | 客户编号 |
| Country | 客户所在国家 |

## 4. 技术栈（Technology Stack）

| 工具 | 应用场景 |
|---|---|
| Python 3 | 数据分析与处理 |
| Pandas | 数据清洗、数据处理 |
| NumPy | 数值计算 |
| Matplotlib | 数据可视化 |
| Jupyter Notebook | 数据分析与代码开发 |
| Power BI | 商业数据可视化与交互式仪表盘 |
| Excel | 数据查看与辅助处理 |

## 5. 项目分析流程（Analysis Workflow）

### 5.1 数据清洗与预处理

使用 Pandas 对原始交易数据进行处理，主要包括：

- 检查数据结构及字段类型。
- 识别并处理重复记录。
- 检查缺失值并进行相应处理。
- 识别取消订单及异常交易记录。
- 处理无效商品数量和价格记录。
- 构建销售额字段 Sales。

销售额计算公式：

Sales = Quantity × UnitPrice

根据交易记录类型进行分类，区分正常商品交易、邮费记录、人工调整记录及平台费用，为后续销售分析提供统一的数据基础。

### 5.2 探索性数据分析（EDA）

从多个维度分析电商经营情况：

**整体销售表现**
- 统计销售额及订单数量。
- 计算平均订单金额（AOV）。
- 分析整体经营表现。

**月度销售分析**
- 统计不同月份的销售额。
- 分析月度销售变化趋势。
- 计算销售额环比增长情况。

**国家销售分析**
- 统计不同国家的销售额。
- 对国家销售表现进行排名。
- 识别主要销售市场。

**商品销售分析**
- 统计不同商品的销售额及销量。
- 识别销售额排名靠前的商品。
- 探索商品销售表现。

### 5.3 客户价值分析（RFM Analysis）

采用 RFM 模型分析客户消费行为。

RFM 模型由三个指标构成：

| 指标 | 含义 |
|---|---|
| R（Recency） | 客户最近一次消费距离分析基准日的时间 |
| F（Frequency） | 客户消费频率 |
| M（Monetary） | 客户累计消费金额 |

根据 R、F、M 指标进行评分，并结合业务规则划分客户群体。

主要客户类型包括：

- 重要价值客户
- 重要发展客户
- 重要保持客户
- 一般客户
- 流失风险客户

通过客户分群结果，分析不同客户群体的数量及销售贡献，识别具有较高价值的客户群体。

## 6. Power BI 可视化仪表盘（Dashboard）

基于清洗后的数据及客户分析结果，使用 Power BI 构建三个分析页面。

### Page 1 — Online Retail

整体电商销售表现分析。

主要内容：
- 总销售额
- 总订单量
- 平均订单金额
- 月度销售趋势
- 国家销售额 Top 10

### Page 2 — Product Performance

商品销售表现分析。

主要用于观察商品销售额、销量及商品排名，识别主要畅销商品。

### Page 3 — Customer Insights

客户行为及客户价值分析。

主要内容：
- 客户数量
- 平均客户消费金额
- 客户消费分布
- RFM 客户分群
- 不同客户群体的销售额贡献

仪表盘支持图表交互筛选，用户可以通过选择月份、国家或客户群体，观察相关指标的变化。

## 7. 项目文件结构（Project Structure）

```text
Ecommerce_Analysis/
│
├── dashboard/
│   ├── screenshots/
│   └── onlineretail.pbix
│
├── data/
│   ├── Online Retail.xlsx
│   ├── Online Retail.csv
│   ├── online_retail_clean.csv
│   ├── customer_sales.csv
│   └── customer_rfm.csv
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   └── 01_data_exploration.py
│
├── reports/
│
└── scripts/
```

## 8. 项目成果（Project Outcomes）

通过本项目，完成了从原始电商交易数据获取、数据清洗、探索性分析、客户价值分析到商业可视化展示的完整数据分析流程。

主要成果：

1. 完成原始交易数据清洗与预处理。
2. 完成月度销售、国家销售及商品销售分析。
3. 构建 RFM 客户分群分析体系。
4. 使用 Power BI 完成三个主题的交互式分析仪表盘。
5. 形成可复用的 Python 分析代码及数据处理文件。

## 9. 后续优化方向（Future Improvements）

- 进一步优化客户分群规则及客户价值评估方法。
- 丰富商品销售与客户行为之间的关联分析。
- 优化仪表盘视觉设计及交互体验。
- 探索销售趋势预测及客户流失风险分析。

---

**Project Type:** E-commerce Data Analysis  
**Tools:** Python, Pandas, NumPy, Matplotlib, Power BI  
**Analysis Methods:** EDA, RFM Customer Segmentation  **