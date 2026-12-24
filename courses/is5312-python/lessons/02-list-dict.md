# 列表、字典和循环：一个一个处理
<!-- topic: list-dict | min: 60 -->

## 列表 list：排成一队

```python
scores = [72, 85, 90, 64]
print(scores[0], scores[-1])     # 第一个；最后一个
print(scores[1:3])               # 位置 1 和 2，不含 3
scores.append(78)                # 加到队尾
print(len(scores), sum(scores), max(scores))
```

```text
72 64
[85, 90]
5 389 90
```

位置从 **0** 数起。切片 `[1:3]` 包含左边、不包含右边。

## for：每一个都做一遍

```python
total = 0
for s in scores:
    if s >= 75:
        total += 1       # 等于 total = total + 1
print(total, "scores are 75 or above")
```

```text
3 scores are 75 or above
```

这个套路叫**计数器**：先放 0，合条件就加 1，循环结束再打印。打印那一行不要缩进，否则每一圈都打印。

既要位置又要值，用 `enumerate`；两个列表一起走，用 `zip`：

```python
names = ["Amy", "Ben", "Cara"]
points = [30, 45, 28]
for i, n in enumerate(names, start=1):
    print(i, n)
for n, p in zip(names, points):
    print(f"{n}: {p}")
```

```text
1 Amy
2 Ben
3 Cara
Amy: 30
Ben: 45
Cara: 28
```

## 一行造一个新列表

```python
double = [p * 2 for p in points]
big = [n for n, p in zip(names, points) if p >= 30]
print(double, big)
```

```text
[60, 90, 56] ['Amy', 'Ben']
```

读法：“对 points 里的每一个 p，放一个 p × 2 进去”。

## 字典 dict：用名字找值

```python
stock = {"Latte": 12, "Mocha": 5}
print(stock["Latte"])
stock["Espresso"] = 9            # 新的名字 → 加一项
stock["Mocha"] -= 1              # 已有的名字 → 改值
for k, v in stock.items():
    print(k, v)
print(stock.get("Tea", 0))       # 没有就给 0，不报错
```

```text
12
Latte 12
Mocha 4
Espresso 9
0
```

## 数一数每种有几个

```python
orders = ["Latte", "Mocha", "Latte", "Tea", "Latte"]
count = {}
for o in orders:
    count[o] = count.get(o, 0) + 1
print(count)
best = max(count, key=count.get)     # 按“值”找最大的“名字”
print(best)
```

```text
{'Latte': 3, 'Mocha': 1, 'Tea': 1}
Latte
```

> [!TIP]
> 列表靠**位置**找，字典靠**名字**找。题目说 “for each student, store …” 时，多半用字典。
