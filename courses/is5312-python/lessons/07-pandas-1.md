# Pandas（上）：读进来、看一眼、挑出来、清干净
<!-- topic: pandas-read, pandas-clean | min: 75 -->

数据 `cafe_orders.csv`：咖啡店三个月的 300 张订单。`Rating` 有缺失，`CustomerAge` 里混进了 999 这种乱填的值。

## 读进来，先看四样

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
print(df.shape)              # (行数, 列数)，没有括号
print(df.head(3))            # 前 3 行
print(df.isnull().sum())     # 每一列缺几个
```

```text
(300, 8)
   OrderID        Date    Branch  ... UnitPrice  CustomerAge  Rating
0     1001  2026-09-01   Central  ...        38           44     4.4
1     1002  2026-09-01   Central  ...        38           46     3.5
2     1003  2026-09-02  Mong Kok  ...        38           41     3.4

[3 rows x 8 columns]
OrderID         0
Date            0
Branch          0
Product         0
Quantity        0
UnitPrice       0
CustomerAge     0
Rating         24
dtype: int64
```

```python
print(df["CustomerAge"].describe())
```

```text
count    300.000000
mean      53.140000
std      135.675717
min       16.000000
25%       27.000000
50%       34.000000
75%       41.000000
max      999.000000
Name: CustomerAge, dtype: float64
```

最大值 999 一眼就看得出不对。`describe()` 就是用来找这种问题的。

## 挑列、挑行

```python
print(df["Product"].head(2))                    # 一列 → Series
print(df[["Product", "Quantity"]].head(2))      # 几列 → 两层方括号
big = df[df["Quantity"] >= 5]                   # 挑行：方括号里放条件
print(len(big))
```

```text
0    Latte
1    Latte
Name: Product, dtype: str
  Product  Quantity
0   Latte         1
1   Latte         2
15
```

> [!NOTE]
> 最后一行的 `dtype: str` 表示这一列是文字。旧版 Pandas（2 及以前）会显示 `object`，意思一样。

两个条件：**每个条件各自加括号**，用 `&`（而且）、`|`（或者）：

```python
x = df[(df["Branch"] == "Central") & (df["Quantity"] >= 4)]
print(len(x))
y = df[df["Product"].isin(["Latte", "Mocha"])]     # 是其中之一
print(len(y))
```

```text
12
148
```

> [!WARNING]
> 写 `and` 会报 `The truth value of a Series is ambiguous`。Pandas 里挑行一律用 `&` 和 `|`。

## 乱填的值：删掉那几行

```python
print((df["CustomerAge"] == 999).sum())      # True 当 1，加起来就是个数
df = df[df["CustomerAge"] != 999]
print(df.shape)
```

```text
6
(294, 8)
```

## 缺失值：删，或者填

```python
print(df["Rating"].isnull().sum())
df["Rating"] = df["Rating"].fillna(df["Rating"].median())   # 用中位数填
print(df["Rating"].isnull().sum())
# 想删掉就写：df = df.dropna(subset=["Rating"])
```

```text
22
0
```

> [!IMPORTANT]
> **处理完要存回去**：`df["Rating"] = …`、`df = …`。只写 `df.dropna()` 不存，df 没有变。新版 Pandas 里 `df["Rating"].fillna(0, inplace=True)` 也不会改到 df。

次序也有讲究：先删掉 999，再算平均或中位数去填，不然 999 会把结果拉高。
