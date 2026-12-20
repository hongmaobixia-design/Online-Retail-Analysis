#!/usr/bin/env python
# coding: utf-8

# In[2]:


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel('../data/Online Retail.xlsx',
                   engine='openpyxl'
                   )
print("数据行列数:",df.shape)
display(df.head())


# In[3]:


#查看数据基本信息
df.info()
#查看缺失值
print(df.isnull().sum())
#查看重复值
print("重复记录：",df.duplicated().sum())
#查看数值统计
display(df.describe())


# In[4]:


#创建原始数据副本
df_clean = df.copy()
#查看原始数据和副本的行数
print("原始数据行数：",len(df))
print("清洗数据行数：",len(df_clean))


# In[5]:


#删除完全重复记录
df_clean = df_clean.drop_duplicates()
#查看删除后的数据量
print("清洗后的数据量：",len(df_clean))
#再次检查重复记录
print("剩余重复记录：",df_clean.duplicated().sum())


# In[6]:


#找出取消订单
cancel_orders = df_clean[
    df_clean["InvoiceNo"].astype(str).str.startswith("C")
]
#统计取消订单数量
print("取消订单数量：",len(cancel_orders))
#查看前五条取消订单
display(cancel_orders.head())


# In[7]:


#筛选正常订单
normal_orders = df_clean[
    ~df_clean["InvoiceNo"].astype(str).str.startswith("C")
]
print("正常订单数量：",len(normal_orders))


# In[8]:


#统计商品数量为负数的记录
print(
    "Quantity为负数的记录：",
    (df_clean["Quantity"] < 0).sum()
)
#统计商品单价为负数的记录
print(
    "UnitPrice为负数的记录：",
    (df_clean["UnitPrice"] < 0).sum()
)
#查看单价为负数的记录
display(
    df_clean[df_clean["UnitPrice"] < 0].head()
)


# In[9]:


#1.Quantity为负数的记录中，有多少属于取消订单？
negative_quantity = df_clean[df_clean["Quantity"] < 0]
cancel_negative = negative_quantity[
    negative_quantity["InvoiceNo"].astype(str).str.startswith("C")
]
normal_negative = negative_quantity[
    ~negative_quantity["InvoiceNo"].astype(str).str.startswith("C")
]
print("负数量记录总数：",len(negative_quantity))
print("其中取消订单：",len(cancel_negative))
print("其中非取消订单：",len(normal_negative))

#2.查看非取消订单中的负数量记录
display(normal_negative.head())


# In[10]:


#查看非取消负数量记录的价格分布
print("价格分布：")
print(
    normal_negative["UnitPrice"].value_counts().head(10)
)
#查看商品编号分布
print("\n商品编号分布：")
print(
    normal_negative["StockCode"].value_counts().head(10)
)
#查看客户编号缺失情况
print(
    "\n客户编号缺失数量：",
    normal_negative["CustomerID"].isnull().sum()
)


# In[11]:


#查看这1336条记录的商品描述分析
print(normal_negative["Description"].value_counts().head(20))
#查看这1336条记录的商品单价分析
print(normal_negative["UnitPrice"].value_counts().head(20))
#查看这1336条记录的前10行
display(normal_negative.head(10))


# In[12]:


#统计商品描述缺失数量
print(
    "商品描述缺失数量：",
    normal_negative["Description"].isnull().sum()
)
#统计国家分布
print("\n国家分布：")
print(normal_negative["Country"].value_counts())
#查看这些记录的数量和单价范围
print("\n数量和单价统计：")
display(normal_negative[["Quantity", "UnitPrice"]].describe())


# In[13]:


#筛选正常销售记录
normal_sales = df_clean[
    (df_clean["Quantity"] >0) & (df_clean["UnitPrice"] > 0) &
    (~df_clean["InvoiceNo"].astype(str).str.startswith("C"))
].copy()
#查看筛选结果
print("正常销售记录：",len(normal_sales))
#查看正常销售记录的数量和价格分布
display(normal_sales[["Quantity","UnitPrice"]].describe())


# In[14]:


#按商品数量从大到小排序
top_quantity = normal_sales.sort_values(
    by="Quantity",
    ascending=False
)
#查看数量最大的十条记录
display(
    top_quantity[
        ["InvoiceNo", "StockCode","Description","Quantity","UnitPrice","CustomerID","Country"]
    ].head(10)
)


# In[15]:


#按商品单价从大到小排序
top_price = normal_sales.sort_values(
    by="UnitPrice",
    ascending=False
)
display(
    top_price[
        ["InvoiceNo", "StockCode","Description","UnitPrice","CustomerID","Country"]
    ].head(10)
)


# In[16]:


#查看可能属于费用或调整类的记录
special_keywords = [
    "FEE",
    "POSTAGE",
    "ADJUST",
    "MANUAL"
]
special_records = normal_sales[
    normal_sales["Description"].str.contains("|".join(special_keywords), case=False, na=False)
]
print("疑似费用或调整类记录数：",len(special_records))
display(
    special_records[
        ["InvoiceNo","StockCode","Description","Quantity","UnitPrice","CustomerID","Country"]
    ].head(20)
)


# In[17]:


#处理商品描述
description = normal_sales["Description"].fillna("").str.strip()
#定义分类条件
condition = [
    description.str.contains(r"\bPOSTAGE\b",case=False, na=False),
    description.str.contains(r"\bFEE\b",case=False, na=False),
    description.str.contains(r"\bMANUAL\b|ADJUST BAD DEBT",case=False, na=False),
]


# In[18]:


#定义分类名称
categories = ["邮费记录","平台费用","人工调整记录"]
#生成分类结果
normal_sales["RecordType"] = np.select(
    condition,
    categories,
    default="正常商品"
)
print(normal_sales["RecordType"].value_counts())


# In[19]:


#检查分类是否合理
display(
    normal_sales[normal_sales["RecordType"] != "正常商品"]
    [["Description","Quantity","UnitPrice","RecordType"]].head(20)
)


# In[20]:


#计算商品销售额
normal_sales["Sales"] = (
    normal_sales["Quantity"] * normal_sales["UnitPrice"]
)
#查看销售额的基本情况
display(normal_sales["Sales"].describe())


# In[21]:


#筛选正常商品
product_sales = normal_sales[
    normal_sales["RecordType"] == "正常商品"
].copy()
print("正常商品记录数：",len(product_sales))
print("商品总销售额：", product_sales["Sales"].sum())


# In[22]:


#查看销售额的统计情况
print(product_sales["Sales"].describe())


# In[23]:


#检查销售额最高的10条记录
display(
    product_sales.sort_values(
        by="Sales",
        ascending=False
    )[
        ["InvoiceNo","Description","Quantity","UnitPrice","Sales","Country"]
    ].head(10)
)


# In[24]:


#检查前两条极端订单的详细信息
display(
    product_sales.sort_values(
        by="Sales",
        ascending=False
    ).head(2)[
        ["InvoiceNo","InvoiceDate","CustomerID","Description","Quantity","UnitPrice","Sales","Country"]
    ]
)


# In[25]:


#检查这两个客户的完整购买记录
display(
    product_sales[
        product_sales["CustomerID"].isin([16446,12346])
    ][
        ["InvoiceNo","InvoiceDate","CustomerID","Description","Quantity","UnitPrice","Sales","Country"]
    ].sort_values(
        by="CustomerID"
    )
)


# In[26]:


#提取订单月份
product_sales["Month"] = (
    product_sales["InvoiceDate"].dt.to_period(freq="M")#.dt.to_period("M")是把具体日期转换为月份，方便后续按月汇总
)
print(product_sales[["InvoiceDate","Month"]].head())


# In[27]:


#按月份汇总销售额
monthly_sales = (
    product_sales.groupby("Month")["Sales"].sum().reset_index()
)
print(monthly_sales)


# In[29]:


#绘制月度销售趋势图
plt.figure(figsize = (12,5))
plt.plot(
    monthly_sales["Month"].astype(str),
    monthly_sales["Sales"],
    marker="o"
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


# In[31]:


#计算月度销售额环比增长率
monthly_sales["环比增长率"] = (
    monthly_sales["Sales"].pct_change() * 100
)

#查看月度销售额和环比增长率
display(monthly_sales)


# In[33]:


#绘制月度销售额环比增长率柱状图
plt.figure(figsize = (12,5))
plt.bar(
    range(len(monthly_sales)),
    monthly_sales["环比增长率"]
)
#添加0%参考线
plt.axhline(y=0,color="red",linewidth=1)

#设置标题和坐标轴
plt.title("Monthly Sales Growth Rate")
plt.xlabel("Month")
plt.ylabel("Growth Rate(%)")

#横坐标标签旋转
plt.xticks(
    range(len(monthly_sales)),
    monthly_sales["Month"],
    rotation=45
)
plt.tight_layout()
plt.show()


# In[37]:


#商品销售额排名，按商品汇总销售额
product_sale = (
    normal_sales.groupby("Description")["Sales"].sum().sort_values(ascending=False)
)

#查看销售额排名前十
display(product_sale.head(10))


# In[38]:


print(product_sale.head(10).to_string())


# 

# In[41]:


#查看不同记录类型及其销售额
display(
    normal_sales.groupby("RecordType")["Sales"]
    .agg(["count", "sum"])
    .sort_values("sum", ascending=False)
)


# In[43]:


#只筛选正常商品，重新统计商品销售额
product_sale = (
    normal_sales[normal_sales["RecordType"] == "正常商品"]
    .groupby("Description")["Sales"].sum().sort_values(ascending=False)
)
display(product_sale.head(10))
print(product_sale.head(10).to_string())


# In[46]:


#商品销售额TOP10可视化
top_products = product_sale.head(10).sort_values()

plt.figure(figsize = (12,6))

plt.barh(top_products.index, top_products.values)

plt.title("Top 10 Products")
plt.xlabel("Sales(GBP)")
plt.ylabel("Product")

plt.tight_layout()
plt.show()


# In[47]:


#国家销售额排名。按国家汇总正常商品销售额
country_sales = (
    normal_sales[normal_sales["RecordType"] == "正常商品"]
    .groupby("Country")["Sales"].sum().sort_values(ascending=False)
)
display(country_sales.head(10))
print(country_sales.head(10).to_string())


# In[48]:


#绘制国家销售额TOP10可视化
country_top10 = country_sales.head(10).sort_values()

plt.figure(figsize = (10,6))

plt.barh(country_top10.index, country_top10.values)

plt.title("Top 10 Country by Sales")
plt.xlabel("Sales(GBP)")
plt.ylabel("Country")

plt.tight_layout()
plt.show()


# In[49]:


#客户消费分析,按客户汇总正常商品销售额
customer_sales = (
    normal_sales[normal_sales["RecordType"] == "正常商品"]
    .groupby("CustomerID")["Sales"].sum().sort_values(ascending=False)
)
display(customer_sales.head(10))
print(customer_sales.head(10).to_string())


# In[50]:


#客户消费概况，计算客户消费金额的整体情况
print("客户总数:",customer_sales.count())
print("平均消费金额:",customer_sales.mean())
print("消费金额中位数:",customer_sales.median())
print("最高消费金额:",customer_sales.max())
print("最低消费金额:",customer_sales.min())


# In[51]:


#绘制客户消费金额分布直方图
plt.figure(figsize = (10,6))

plt.hist(customer_sales,bins=50)

plt.title("Customer Spending Distribution")
plt.xlabel("Total Sales(GBP)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()


# In[52]:


#整理图表，使用对数间隔设置分箱，让不同消费区间更容易观察
bins = np.logspace(
    np.log10(customer_sales.min()),
    np.log10(customer_sales.max()),
    40
)

plt.figure(figsize = (10,5))
plt.hist(customer_sales,bins=bins,edgecolor="black")

plt.xscale("log")
plt.title("Customer Spending Distribution")
plt.xlabel("Total Sales(GBP,log scale)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()


# In[55]:


#RFM客户分析：计算每位客户的最近消费时间、购买频次和消费金额

#排除没有客户编号的记录
rfm_data = normal_sales[
    (normal_sales["RecordType"] == "正常商品") &
    (normal_sales["CustomerID"].notna())     #排除没有客户编号的记录，避免无法识别客户
].copy()

#设置分析截止日期：数据中最后一天的下一天
snapshot_date = rfm_data["InvoiceDate"].max() + pd.Timedelta(days=1)  #将分析截止日期设为最后一笔交易日期的次日，避免最后一天消费的客户R值为0

#按客户汇总RFM指标
rfm = rfm_data.groupby("CustomerID").agg(
    LastPurchase=("InvoiceDate", "max"),
    Frequency=("InvoiceNo","nunique"),  #统计不同订单数量，而不是商品记录行数
    Moneytary=("Sales","sum")
)

#计算最近一次消费距分析截止日期的天数
rfm["Recency"] = (snapshot_date - rfm["LastPurchase"]).dt.days

#查看结果
display(rfm.head(10))


# In[63]:


#RFM评分： 将三个指标分别划分为5个等级
rfm["R_Score"] = pd.qcut(
    rfm["Recency"].rank(method="first"), #rank....是为了处理购买次数相同的客户，避免qcut因为大量重复数值而无法正常分组
    5,
    labels=[5,4,3,2,1]
)

rfm["F_Score"] = pd.qcut(
    rfm["Frequency"].rank(method="first"),
    5,
    labels=[5,4,3,2,1]
)

rfm["M_Score"] = pd.qcut(
    rfm["Moneytary"].rank(method="first"),
    5,
    labels=[5,4,3,2,1]
)

display(rfm.head(10))


# In[66]:


#生成RFM综合评分
#将R、F、M三个评分组合起来
rfm["RFM_Score"] = (
    rfm["R_Score"].astype(str) +
    rfm["F_Score"].astype(str) +
    rfm["M_Score"].astype(str)
)

#三个指标平均数
rfm["RFM_Mean"] = (
    rfm["RFM_Score"].astype(int) +
    rfm["M_Score"].astype(int) +
    rfm["Moneytary"].astype(int)
)/3

#查看评分结果
display(rfm[[
    "Recency","Frequency","Moneytary",
    "R_Score","F_Score","M_Score",
    "RFM_Score","RFM_Mean"
]].head(10))


# In[67]:


print(rfm[["R_score","F_score","M_score"]].describe())


# In[68]:


rfm[["R_score","F_score","M_score"]] = (
    rfm[["R_score","F_score","M_score"]].astype(int)
)
print(rfm[["R_score","F_score","M_score"]].describe())


# In[70]:


#rfm客户分群
#根据RFM评分划分客户类型
conditions = [
    (rfm["R_score"] >= 4) & (rfm["F_score"] >= 4) & (rfm["M_score"] >= 4),
    (rfm["R_score"] >= 4) & (rfm["F_score"] <= 2),
    (rfm["R_score"] <= 2) & (rfm["F_score"] >= 4) & (rfm["M_score"] >= 4),
    (rfm["RFM_Mean"] >= 3)
]

labels = [
    "重要价值客户",
    "重要发展客户",
    "重要保持客户",
    "一般客户"
]

rfm["Customer_Segment"] = np.select(
    conditions,
    labels,
    default="流失风险客户"
)

print(rfm["Customer_Segment"].value_counts())


# In[73]:


#绘制客户分层柱状图
#统计不同客户类型的人数
segment_counts = rfm["Customer_Segment"].value_counts()
#绘制柱状图
plt.figure(figsize = (10,6))

bars = plt.bar(
    segment_counts.index,
    segment_counts.values
)
#在柱子上显示人数
for bar in bars:
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(),
        int(bar.get_height()),
        ha="center",
        va="bottom",
    )

plt.title("Customer Segmentation Analysis")
plt.xlabel("Customer Segment")
plt.ylabel("Number of Customers")
plt.xticks(
    range(len(segment_counts)),
    ["General","Potential","Loyal","High Value"],
    rotation=15
)
plt.tight_layout()
plt.show()


# In[75]:


#那么，哪一类客户为电商平台贡献了最多的销售额
##按客户类型统计消费情况
segment_sales = rfm.groupby("Customer_Segment").agg(
    Customer_Count=("Frequency","size"),#frequency每位客户购买次数是rfm中已经存在的列，size统计每个客户群体包含多少行。因为rfm每行代表一个客户
    Total_Sales=("Moneytary","sum"),
    Avg_Spending=("Moneytary","mean"),
    Median_Spending=("Moneytary","median"),
)

#计算各类客户的销售额贡献占比
segment_sales["Sales_Share"] = (
    segment_sales["Total_Sales"] /
    segment_sales["Total_Sales"].sum() * 100
)

#按总销售额从高到低排序
segment_sales = segment_sales.sort_values(
    "Total_Sales",
    ascending=False
)
display(segment_sales.round(2))


# In[79]:


#客户贡献柱状图
plt.figure(figsize = (10,6))

plt.bar(
    segment_sales.index,
    segment_sales["Total_Sales"]
)

plt.title("Sales by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Total Sales")
plt.xticks(
    range(len(segment_counts)),
    ["Potential","General","Loyal","High Value"],
    rotation=15)

for i, value in enumerate(segment_sales["Total_Sales"]):
    plt.text(i, value, f"{value:,.0f}", ha="center", va="bottom")

plt.tight_layout()
plt.show()


# In[87]:


#查看各类客户的平均消费
plt.figure(figsize = (10,6))

plt.bar(
    segment_sales.index,
    segment_sales["Avg_Spending"]
)

plt.title("Average Spending by Customer Segment")
plt.xlabel("Customer Segment")
plt.ylabel("Average Spending")

plt.tight_layout()
plt.show()


# In[83]:


print(segment_sales.index.tolist())


# In[86]:


segment_sales = segment_sales.rename(index={
    "重要发展客户": "Potential",
    "一般客户": "General",
    "重要保持客户": "Loyal",
    "重要价值客户": "High Value",
})

print(segment_sales.index.tolist())


# In[88]:


display(segment_sales)


# In[89]:


normal_sales.to_csv(
    "online_retail_clean.csv",
    index=False,
    encoding="utf-8-sig"
)


# In[90]:


customer_sales = customer_sales.reset_index()
customer_sales.to_csv(
    "customer_sales.csv",
    index=False,
    encoding="utf-8-sig"
)


# In[93]:


rfm.reset_index().to_csv("customer_rfm.csv", index=False, encoding="utf-8-sig")


# In[94]:


import os
print("当前保存位置：", os.getcwd())
print("文件是否存在：", os.path.exists("../data/customer_rfm.csv"))


# In[ ]:




