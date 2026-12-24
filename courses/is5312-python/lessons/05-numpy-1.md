# NumPy：一整张数字表一次算完
<!-- topic: numpy-basic | min: 70 -->

## 从列表到数组

```python
import numpy as np
steps = np.array([[6, 8, 7, 10],     # 每一行是一个人
                  [5, 9, 7, 12],     # 每一列是一天（千步）
                  [8, 4, 7, 11]])
print(steps.shape)       # (行数, 列数)
print(steps * 1000)      # 每一格都乘，不用循环
```

```text
(3, 4)
[[ 6000  8000  7000 10000]
 [ 5000  9000  7000 12000]
 [ 8000  4000  7000 11000]]
```

## 取哪一格：`[行, 列]`

```python
print(steps[0, 3])       # 第 1 行第 4 列
print(steps[1])          # 第 2 行整行
print(steps[:, 0])       # 第 1 列整列，冒号 = 全部
print(steps[:2, 1:3])    # 前 2 行，第 2 到第 3 列
```

```text
10
[ 5  9  7 12]
[6 5 8]
[[8 7]
 [9 7]]
```

## axis：沿着哪个方向压扁

```python
print(steps.mean(axis=0))    # 往下压：每一列一个平均（每天）
print(steps.mean(axis=1))    # 往右压：每一行一个平均（每人）
print(steps.mean())          # 不写 axis：全部一个平均
```

```text
[ 6.33333333  7.          7.         11.        ]
[7.75 8.25 7.5 ]
7.833333333333333
```

> [!TIP]
> 用结果的个数检查：3 个人 4 天。要“每天的平均”就应该得到 4 个数 → `axis=0`。

## 最高的是哪一天？并列怎么办

`argmax` 只给第一个位置。题目没保证只有一个最高时，用 `np.where` 把**所有**等于最大值的位置找出来：

```python
visits = np.array([12, 18, 9, 18, 15])
print(visits.argmax())                       # 只有第一个
pos = np.where(visits == visits.max())[0]    # [0] 取出位置那一组
print(pos)
for i in pos:
    print(f"Day {i + 1}: {visits[i]}")       # 位置从 0 起，天数要 +1
```

```text
1
[1 3]
Day 2: 18
Day 4: 18
```

## 每个值出现几次：np.unique

```python
votes = np.array([3, 5, 3, 4, 5, 3])
values, counts = np.unique(votes, return_counts=True)
print(values, counts)
```

```text
[3 4 5] [3 1 2]
```

## np.where 的另一种用法：二选一

`np.where(条件, 对的时候填, 错的时候填)`

```python
print(np.where(visits >= 15, "busy", "quiet"))
```

```text
['quiet' 'busy' 'quiet' 'busy' 'busy']
```

> [!WARNING]
> `np.where` 有两种写法：只有**条件** → 给位置；**三个位置**都填 → 给一个新数组。看清楚题目要哪一种。
