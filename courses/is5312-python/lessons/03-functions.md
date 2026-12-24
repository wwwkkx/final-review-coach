# 函数：把一段步骤装进盒子
<!-- topic: functions | min: 45 -->

## 定义和调用

```python
def bill(price, qty, member=False):
    """算总价；会员打九折。"""
    total = price * qty
    if member:
        total = total * 0.9
    return total

print(bill(38, 2))                # member 没给，用 False
print(bill(38, 2, member=True))
```

```text
76
68.4
```

| 部分 | 这里是 | 意思 |
|---|---|---|
| 函数名 | `bill` | 以后用这个名字叫它 |
| 参数 | `price, qty` | 必须给的材料 |
| 有默认值的参数 | `member=False` | 不给就用默认值，放在最后面 |
| `return` | `total` | 把结果交出来，函数到此结束 |

> [!WARNING]
> `print` 只是显示在屏幕上，`return` 才把值交给外面。函数里只写 print，外面 `x = bill(38, 2)` 得到的是 `None`。

## 一次交出几个值

```python
def summary(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

low, high, avg = summary([3, 9, 6])
print(low, high, avg)
print(summary([3, 9, 6]))        # 合在一起是一个元组 tuple
```

```text
3 9 6.0
(3, 9, 6.0)
```

## lambda：只用一次的小函数

`lambda x: x * 2` 就是“收到 x，交出 x × 2”。常和下面三个一起用：

```python
nums = [5, 2, 8, 1]
print(list(map(lambda x: x * 10, nums)))         # 每个都变
print(list(filter(lambda x: x >= 3, nums)))      # 留下符合的
shops = [("Central", 320), ("Sha Tin", 410), ("Wan Chai", 275)]
print(sorted(shops, key=lambda t: t[1], reverse=True))   # 按第 2 项排，从大到小
```

```text
[50, 20, 80, 10]
[5, 8]
[('Sha Tin', 410), ('Central', 320), ('Wan Chai', 275)]
```

`key=lambda t: t[1]` 读作“每一个 t，拿它的第 2 项出来比”。

> [!TIP]
> 记不住 lambda 就写普通函数，再把函数名交给 `key=`、`map()`，结果一样。
