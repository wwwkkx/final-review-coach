# NumPy 读文件：loadtxt、挑月份、分类
<!-- topic: numpy-file | min: 60 -->

数据文件 `mall_visitors.txt`：六个商场，每个月的人流（千人）。第一行是标题，第一列是文字。

## 先看文件长什么样，再决定参数

```python
with open("../data/mall_visitors.txt") as f:
    print(f.readline().strip())
    print(f.readline().strip())
```

```text
Name,Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec
Harbour,210,230,200,190,185,220,260,270,210,225,240,310
```

```python
import numpy as np
path = "../data/mall_visitors.txt"
names = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
data = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 13))
print(names)
print(data.shape)
```

```text
['Harbour' 'Garden' 'Station' 'Hilltop' 'Lakeside' 'Airport']
(6, 12)
```

| 参数 | 填什么 | 为什么 |
|---|---|---|
| 第 1 个 | 文件路径 | 数据在 `data` 文件夹 |
| `delimiter=","` | 分隔符 | 用逗号隔开 |
| `skiprows=1` | 跳过几行 | 第一行是标题 |
| `usecols=range(1, 13)` | 要哪几列 | 第 0 列是文字；1 到 12 是月份，13 不含 |
| `dtype=str` | 读成什么 | 名字是文字，不写会报错 |

## 挑几个月

一月是第 0 列。七、八月是第 6、7 列：

```python
summer = data[:, 6:8]            # 6 和 7
print((summer >= 260).all(axis=1))        # 每一行：两个月都达到吗
print(names[(summer >= 260).all(axis=1)]) # 用 True/False 挑名字
winter = data[:, [11, 0, 1]]     # 12、1、2 月，不连续就用列表
print(winter.mean(axis=1).round(1))
```

```text
[ True False  True False False  True]
['Harbour' 'Station' 'Airport']
[250.  146.7 316.7  90.3 156.  280. ]
```

`.all(axis=1)` 是“这一行全部都对”；`.any(axis=1)` 是“有一个对就行”。

## 每个商场分一类

```python
avg = data.mean(axis=1)
for n, a in zip(names, avg):
    if a >= 300:
        level = "Large"
    elif a >= 150:
        level = "Medium"
    else:
        level = "Small"
    print(f"{n:<9}{a:7.1f}  {level}")
```

```text
Harbour    229.2  Medium
Garden     136.7  Small
Station    320.4  Large
Hilltop     67.9  Small
Lakeside   184.4  Medium
Airport    266.8  Medium
```

`{n:<9}` 是靠左、占 9 格；`{a:7.1f}` 是占 7 格、1 位小数。这样每一行会对齐。

## 上半年和下半年比

```python
first, second = data[:, :6].sum(axis=1), data[:, 6:].sum(axis=1)
print(names[second > first])
```

```text
['Harbour' 'Garden' 'Station' 'Lakeside' 'Airport']
```

> [!WARNING]
> 题目说 total 用 `sum`，说 average 用 `mean`。比较两段**一样长**的时间，两种结论相同；不一样长就会不同。
