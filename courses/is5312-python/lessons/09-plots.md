# 画图：先想好横轴竖轴，再照着公式写
<!-- topic: plots | min: 50 -->

画图不用背，认得每一行管什么，考试时照抄再改名字。

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]
df["Amount"] = df["Quantity"] * df["UnitPrice"]
```

## 柱状图：比多少

```python
g = df["Product"].value_counts()          # 先数好
plt.bar(g.index, g.values)                # 横轴放名字，竖轴放个数
plt.title("Orders by product")
plt.xlabel("Product")
plt.ylabel("Number of orders")
plt.show()
```

![柱状图](../img/py-bar.svg)

名字太长会叠在一起，加一行 `plt.xticks(rotation=45)`。

## 折线图：看变化

```python
m = pd.to_datetime(df["Date"]).dt.month
g = df.groupby([m, "Branch"])["Amount"].sum().unstack()    # 每个分店一列
for b in g.columns:
    plt.plot(g.index, g[b], marker="o", label=b)
plt.xticks([9, 10, 11])
plt.title("Monthly sales by branch")
plt.xlabel("Month")
plt.ylabel("Sales ($)")
plt.legend()                                               # 有 label 才有图例
plt.show()
```

![折线图](../img/py-line.svg)

## 直方图、散点图、饼图

```python
fig, ax = plt.subplots(1, 3, figsize=(12, 3.6))            # 1 行 3 格
ax[0].hist(df["CustomerAge"], bins=10, edgecolor="white")
ax[0].set_title("Age distribution")
ax[1].scatter(df["Quantity"], df["Amount"], alpha=0.4)
ax[1].set_title("Quantity vs amount")
g = df["Branch"].value_counts()
ax[2].pie(g.values, labels=g.index, autopct="%1.1f%%")
ax[2].set_title("Orders by branch")
plt.tight_layout()
plt.show()
```

![三种图](../img/py-three.svg)

| 想看什么 | 用哪种 |
|---|---|
| 几类比大小 | 柱状图 bar |
| 随时间变化 | 折线图 plot |
| 一列数字怎么分布 | 直方图 hist |
| 两列数字有没有关系 | 散点图 scatter |
| 各占百分之几（类别不超过五六个） | 饼图 pie |

> [!WARNING]
> 直方图放**原始的一列数字**，电脑自己分段数个数；柱状图放**已经数好的结果**。放反了图会很奇怪。

> [!IMPORTANT]
> 标题、横轴名、竖轴名各有分。多条线一定要图例。
