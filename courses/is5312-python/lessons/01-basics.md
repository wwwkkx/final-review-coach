# 变量、f-string 和 if：先让电脑记住东西
<!-- topic: basics | min: 45 -->

## 在 Jupyter 里写代码

一格一格写，写完按 **Shift + Enter** 运行。前一格记住的东西，后一格还能用。重新打开文件以后，要从上往下再跑一遍（菜单 Run → Run All Cells）。

## 变量：给一个值贴上名字

```python
drink = "Latte"      # 文字 str，要加引号
price = 38           # 整数 int
rating = 4.5         # 小数 float
is_hot = True        # 对或错 bool，首字母大写
print(drink, price, rating, is_hot)
print(type(price), type(rating))
```

```text
Latte 38 4.5 True
<class 'int'> <class 'float'>
```

`=` 是“把右边的值交给左边的名字”，不是“等于”。比较两个值是否相等用 `==`。

## 算数

```python
print(7 / 2)     # 除法，结果是小数
print(7 // 2)    # 整除，只要整数部分
print(7 % 2)     # 余数
print(2 ** 3)    # 2 的 3 次方
```

```text
3.5
3
1
8
```

`x % 2 == 0` 就是“x 是偶数”。

## f-string：把变量填进句子里

引号前写 `f`，变量放在 `{ }` 里；冒号后面写格式。

```python
qty = 3
total = price * qty
print(f"{qty} cups of {drink} cost ${total}")
print(f"Average rating: {rating:.2f}")       # 保留 2 位小数
print(f"Discount: {0.156:.1%}")              # 百分比，保留 1 位
print(f"Sales: {1234567:,}")                 # 千位逗号
```

```text
3 cups of Latte cost $114
Average rating: 4.50
Discount: 15.6%
Sales: 1,234,567
```

> [!WARNING]
> `:.2f` 的点不能漏。写成 `:2f` 是“至少 2 格宽”，会打印出 6 位小数。

## if / elif / else：从上往下，只走第一条对的

```python
score = 80
if score >= 90:
    level = "A"
elif score >= 80:
    level = "B"
else:
    level = "C"
print(level)
```

```text
B
```

`elif score >= 80` 不用再写 `and score < 90`：能走到这一行，说明上一行已经不成立。

> [!WARNING]
> “80 分或以上”是 `>=`，“高于 80”是 `>`。题目写 at least、no less than 用 `>=`；above、more than 用 `>`。

两个条件都要成立用 `and`，成立一个就行用 `or`，反过来用 `not`。

```python
age, visits = 25, 12
if age < 30 and visits >= 10:
    print("Active young member")
```

```text
Active young member
```
