# Pandas（下）：加新列、分组、排序
<!-- topic: pandas-group | min: 75 -->

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]
```

## 加一列

```python
df["Amount"] = df["Quantity"] * df["UnitPrice"]       # 整列一起算
print(df[["Quantity", "UnitPrice", "Amount"]].head(3))
```

```text
   Quantity  UnitPrice  Amount
0         1         38      38
1         2         38      76
2         2         38      76
```

按规则分类：写一个函数，`apply` 让每一行的值都过一遍。

```python
def size_of(q):
    if q >= 4:
        return "Large"
    elif q >= 2:
        return "Medium"
    return "Small"

df["Size"] = df["Quantity"].apply(size_of)
print(df["Size"].value_counts())          # 每种几个，从多到少
```

```text
Size
Medium    136
Small     128
Large      30
Name: count, dtype: int64
```

一对一替换用 `map` 加字典：`df["Hot"] = df["Product"].map({"Latte": 1, "Mocha": 1})`，字典里没有的会变成缺失。

## groupby：先分堆，再算

读法：`df.groupby(按什么分)[算哪一列].怎么算()`

```python
g = df.groupby("Branch")["Amount"].sum()
print(g)
print(g.idxmax(), g.max())                 # 最高的是谁；最高是多少
```

```text
Branch
Central     6496
Mong Kok    4754
Sha Tin     2914
Wan Chai    4666
Name: Amount, dtype: int64
Central 6496
```

```python
print(df.groupby("Product")["Amount"].mean().sort_values(ascending=False).head(3).round(2))
print(df.groupby(["Branch", "Size"]).size().head(4))      # 两层分组，数行数
```

```text
Product
Mocha        92.24
Latte        71.55
Green Tea    53.11
Name: Amount, dtype: float64
Branch    Size  
Central   Large     12
          Medium    45
          Small     34
Mong Kok  Large      6
dtype: int64
```

## 排序

```python
top = df.sort_values("Amount", ascending=False)
print(top[["OrderID", "Product", "Amount"]].head(3))
```

```text
     OrderID Product  Amount
216     1217   Mocha     210
171     1172   Mocha     210
170     1171   Mocha     210
```

## 日期

```python
df["Date"] = pd.to_datetime(df["Date"])       # 文字 → 真正的日期
df["Month"] = df["Date"].dt.month
print(df.groupby("Month")["Amount"].sum())
```

```text
Month
9     5408
10    7440
11    5982
Name: Amount, dtype: int64
```

## 几个英文说法对应哪一句

| 题目里的英文 | 写法 |
|---|---|
| the number of … for each … | `value_counts()` 或 `groupby(…).size()` |
| average … by … | `groupby(…)[…].mean()` |
| top 5 | `sort_values(ascending=False).head(5)` 或 `value_counts().head(5)` |
| which … has the highest | `.idxmax()` |
| how many rows satisfy | `(条件).sum()` 或 `len(df[条件])` |
| remove duplicates | `drop_duplicates()` |
