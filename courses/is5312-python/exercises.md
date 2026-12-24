<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# Python 编程与数据分析　练习册

先做，再点开答案。写代码、手写 SQL、画图和简答题建议写在纸上，写完按得分点自己打分。

[一、Python 基础](#sec-0) · [二、面向对象](#sec-1) · [三、NumPy](#sec-2) · [四、Pandas 和画图](#sec-3) · [五、sklearn](#sec-4) · [六、考场](#sec-5)

<a id="sec-0"></a>

## 一、Python 基础

<a id="bas-01"></a>

### bas-01　至少还是超过

`选择` `难度 ★` `basics`

“A customer who spends **at least** 200 gets a gift.” 条件怎么写？

- **A.** `spend > 200`
- **B.** `spend >= 200`
- **C.** `spend = 200`
- **D.** `spend == 200`

<details><summary>答案和解析</summary>

**B**

at least 200 包括正好 200。`=` 是存值，放在 if 里会报错。

</details>

<a id="bas-02"></a>

### bas-02　保留两位小数

`选择` `难度 ★` `basics`

`x = 3.14159`，要打印 `3.14`。哪一个对？

- **A.** `print(f"{x:2f}")`
- **B.** `print("{x:.2f}")`
- **C.** `print(f"{x:.2f}")`
- **D.** `print(f"{x.2f}")`

<details><summary>答案和解析</summary>

**C**

A 少了点，会打印 3.141590；B 前面没有 f，会原样打印大括号；D 少了冒号，会报错。

</details>

<a id="bas-03"></a>

### bas-03　水电费

`写代码` `4 分` `难度 ★` `basics`

A flat uses `units = 135`. The first 100 units cost $1.2 each; the rest cost $1.8 each. Compute the bill and print it with 2 decimals and a thousand separator, exactly as in the expected output.

<details><summary>中文翻译</summary>

一户用了 135 度。前 100 度每度 1.2 元，超过的每度 1.8 元。算出电费，保留 2 位小数并加千位逗号，照期望输出打印。

</details>

<details><summary>提示 1：用什么</summary>

用 `if units > 100:` 分两段算。

</details>

<details><summary>期望输出</summary>

```text
Units: 135
Bill: $183.00
```

</details>

<details><summary>参考答案</summary>

```python
units = 135
if units > 100:
    bill = 100 * 1.2 + (units - 100) * 1.8
else:
    bill = units * 1.2
print(f"Units: {units}")
print(f"Bill: ${bill:,.2f}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜两段各自算对
- 1 分｜用 if / else，100 度以内也算得对
- 1 分｜打印格式一样

</details>

<a id="lst-01"></a>

### lst-01　切片包不包含右边

`选择` `难度 ★` `list-dict`

`a = [10, 20, 30, 40, 50]`，`a[1:4]` 是？

- **A.** `[10, 20, 30, 40]`
- **B.** `[20, 30, 40, 50]`
- **C.** `[20, 30, 40]`
- **D.** `[10, 20, 30]`

<details><summary>答案和解析</summary>

**C**

从位置 1（第二个）开始，到位置 4 之前。个数 = 4 − 1 = 3。

</details>

<a id="lst-02"></a>

### lst-02　数及格人数

`写代码` `4 分` `难度 ★` `list-dict`

`scores = [55, 78, 60, 91, 42, 60]`. Use a loop to count how many scores are 60 or above, then print the count and the pass rate with 1 decimal percent.

<details><summary>中文翻译</summary>

用循环数出 60 分或以上的人数，打印人数和及格率（百分比，1 位小数）。

</details>

<details><summary>提示 1：用什么</summary>

计数器：先 `count = 0`，合条件就 `count += 1`。百分比用 `:.1%`。

</details>

<details><summary>期望输出</summary>

```text
Passed: 4
Pass rate: 66.7%
```

</details>

<details><summary>参考答案</summary>

```python
scores = [55, 78, 60, 91, 42, 60]
count = 0
for s in scores:
    if s >= 60:
        count += 1
print(f"Passed: {count}")
print(f"Pass rate: {count / len(scores):.1%}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜循环和计数器，60 算及格
- 1 分｜除以总人数
- 1 分｜格式

</details>

<a id="lst-03"></a>

### lst-03　哪种饮料卖得最多

`写代码` `5 分` `难度 ★★` `list-dict`

Given `orders = ["Latte", "Tea", "Latte", "Mocha", "Tea", "Latte"]`, build a dictionary that counts each drink, print each drink with its count, and print the best seller.

<details><summary>中文翻译</summary>

用字典数出每种饮料的份数，逐个打印，再打印卖得最多的。

</details>

<details><summary>提示 1：用什么</summary>

`count[o] = count.get(o, 0) + 1`；最大用 `max(count, key=count.get)`。

</details>

<details><summary>期望输出</summary>

```text
Latte: 3
Tea: 2
Mocha: 1
Best seller: Latte
```

</details>

<details><summary>参考答案</summary>

```python
orders = ["Latte", "Tea", "Latte", "Mocha", "Tea", "Latte"]
count = {}
for o in orders:
    count[o] = count.get(o, 0) + 1
for k, v in count.items():
    print(f"{k}: {v}")
print("Best seller:", max(count, key=count.get))
```

</details>

<details><summary>得分点</summary>

- 2 分｜字典计数
- 1 分｜items() 逐个打印
- 2 分｜按值找出最大的名字

</details>

<a id="lst-04"></a>

### lst-04　谁超过平均

`写代码` `5 分` `难度 ★★` `list-dict`

`names = ["Ada", "Bob", "Cid", "Dee"]`, `hours = [6.5, 8.0, 5.0, 7.5]`. Print the average (2 decimals), then a list of the names whose hours are above the average.

<details><summary>中文翻译</summary>

打印平均时数（2 位小数），再打印时数**高于**平均的名字，放在一个列表里。

</details>

<details><summary>提示 1：用什么</summary>

两个列表一起走用 `zip`；平均先在循环外算好。

</details>

<details><summary>期望输出</summary>

```text
Average: 6.75
['Bob', 'Dee']
```

</details>

<details><summary>参考答案</summary>

```python
names = ["Ada", "Bob", "Cid", "Dee"]
hours = [6.5, 8.0, 5.0, 7.5]
avg = sum(hours) / len(hours)
above = [n for n, h in zip(names, hours) if h > avg]
print(f"Average: {avg:.2f}")
print(above)
```

</details>

<details><summary>得分点</summary>

- 2 分｜平均
- 2 分｜zip 或用位置，把名字和时数对上
- 1 分｜高于用 >

</details>

<a id="fun-01"></a>

### fun-01　为什么是 None

`选择` `难度 ★` `functions`

```
def add(a, b):
    print(a + b)
x = add(2, 3)
print(x)
```
第二次打印的是什么？

- **A.** 5
- **B.** None
- **C.** 报错
- **D.** 什么都没有

<details><summary>答案和解析</summary>

**B**

函数里只有 print，没有 return。5 显示在屏幕上了，但没有交给 x。

</details>

<a id="fun-02"></a>

### fun-02　返回三个值

`写代码` `6 分` `难度 ★★` `functions`

Write a function `analyse(nums)` that returns the smallest value, the largest value and the average. Call it with `[12, 5, 9, 20]` and print the three results on separate lines (average with 1 decimal).

<details><summary>中文翻译</summary>

写函数 `analyse(nums)`，返回最小、最大、平均。用 `[12, 5, 9, 20]` 调用，分三行打印（平均 1 位小数）。

</details>

<details><summary>提示 1：用什么</summary>

`return a, b, c`，外面用三个名字接：`low, high, avg = analyse(…)`。

</details>

<details><summary>期望输出</summary>

```text
Lowest: 5
Highest: 20
Average: 11.5
```

</details>

<details><summary>参考答案</summary>

```python
def analyse(nums):
    return min(nums), max(nums), sum(nums) / len(nums)

low, high, avg = analyse([12, 5, 9, 20])
print("Lowest:", low)
print("Highest:", high)
print(f"Average: {avg:.1f}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜函数写法和 return
- 2 分｜三个值都对
- 2 分｜外面拆开并按格式打印

</details>

<a id="fun-03"></a>

### fun-03　map、filter、sorted 各一次

`写代码` `6 分` `难度 ★★` `functions`

`prices = [120, 45, 300, 80]`. Using lambda: (1) print a list with 10% off each price; (2) print the prices of 100 or above; (3) given `shops = [("A", 3.9), ("B", 4.6), ("C", 4.2)]`, print the shops sorted by rating, high to low.

<details><summary>中文翻译</summary>

用 lambda：(1) 每个价格打九折；(2) 留下 100 或以上的；(3) 商店按评分从高到低排。

</details>

<details><summary>提示 1：用什么</summary>

map 每个都变，filter 留下对的，sorted 用 key。前两个外面要包 `list()`。

</details>

<details><summary>期望输出</summary>

```text
[108.0, 40.5, 270.0, 72.0]
[120, 300]
[('B', 4.6), ('C', 4.2), ('A', 3.9)]
```

</details>

<details><summary>参考答案</summary>

```python
prices = [120, 45, 300, 80]
print(list(map(lambda p: p * 0.9, prices)))
print(list(filter(lambda p: p >= 100, prices)))
shops = [("A", 3.9), ("B", 4.6), ("C", 4.2)]
print(sorted(shops, key=lambda s: s[1], reverse=True))
```

</details>

<details><summary>得分点</summary>

- 2 分｜map
- 2 分｜filter
- 2 分｜sorted，按第 2 项，从高到低

</details>

<a id="sec-1"></a>

## 二、面向对象

<a id="oop-01"></a>

### oop-01　self 是什么

`选择` `难度 ★` `oop`

```
class Dog:
    def __init__(self, name):
        self.name = name
d = Dog("Momo")
```
`self` 指的是？

- **A.** 类 Dog
- **B.** 正在被新建或被叫到的那个对象，这里就是 d
- **C.** 参数 name
- **D.** 上一个对象

<details><summary>答案和解析</summary>

**B**

每新建一个对象，self 就是那一个。`self.name = name` 把名字存在 d 身上。

</details>

<a id="oop-02"></a>

### oop-02　打印出一串地址

`选择` `难度 ★` `oop`

`print(r1)` 打印出 `<__main__.Review object at 0x…>`。最可能漏了什么？

- **A.** `__init__`
- **B.** `self`
- **C.** `__str__`，或者把它的名字写成了 `_str_`
- **D.** `import`

<details><summary>答案和解析</summary>

**C**

没有 `__str__`，Python 不知道该怎么显示这个对象。前后各两条下划线，还要用 return。

</details>

<a id="oop-03"></a>

### oop-03　一个类：存钱罐

`写代码` `6 分` `难度 ★` `oop`

Write a class `PiggyBank` with an owner's name and a balance that starts at 0. Methods: `deposit(amount)` adds money; `withdraw(amount)` prints `Not enough money` if the balance is too low, otherwise subtracts it; `__str__` returns a string as in the expected output. Test it: owner Kiki, deposit 200, withdraw 50, withdraw 500, then print the object.

<details><summary>中文翻译</summary>

写类 `PiggyBank`：主人名字、余额从 0 开始。`deposit` 存钱；`withdraw` 钱不够就打印 Not enough money，够就扣；`__str__` 照期望输出。测试：Kiki，存 200、取 50、取 500，再打印对象。

</details>

<details><summary>提示 1：用什么</summary>

余额不用从外面给，在 `__init__` 里写 `self.balance = 0`。

</details>

<details><summary>期望输出</summary>

```text
Not enough money
Kiki has $150
```

</details>

<details><summary>参考答案</summary>

```python
class PiggyBank:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
        else:
            self.balance -= amount

    def __str__(self):
        return f"{self.owner} has ${self.balance}"


p = PiggyBank("Kiki")
p.deposit(200)
p.withdraw(50)
p.withdraw(500)
print(p)
```

</details>

<details><summary>得分点</summary>

- 2 分｜__init__：名字和余额 0
- 1 分｜deposit
- 2 分｜withdraw 有判断
- 1 分｜__str__ 用 return

</details>

<a id="oop-04"></a>

### oop-04　两个类：餐厅和评价

`写代码` `12 分` `难度 ★★` `oop`

Create two classes.

- `DinerReview`: attributes `diner`, `score` (1–10) and `comment`. `__str__` returns text like `[9/10] Ivy says: Lovely view`.
- `Restaurant`: attribute `name` and an empty list of reviews. `add_review(review)` adds a DinerReview object. `evaluate()` returns a tuple: the average score, and whether the restaurant is recommended. It is recommended when the average is **greater than 7.5** and **at least 2** reviews have a score of 9 or above. Return `(0, False)` when there is no review.

Create a restaurant `Sea Breeze` with the reviews: Ivy 9 "Lovely view"; Jon 6 "Slow service"; Kay 10 "Best fish in town"; Leo 7 "Fair price". Print the average (2 decimals), the recommendation, and every review.

<details><summary>中文翻译</summary>

写两个类。`DinerReview` 有食客、分数、留言，`__str__` 照样子返回。`Restaurant` 有名字和空的评价列表；`add_review` 加入一个评价对象；`evaluate()` 返回元组：平均分、是否推荐。推荐的条件：平均**高于 7.5**，而且 9 分或以上的评价**至少 2 条**。没有评价时返回 (0, False)。建一家 Sea Breeze，加四条评价，打印平均分（2 位小数）、是否推荐、每一条评价。

</details>

<details><summary>提示 1：用什么</summary>

总分用循环加 `r.score`；9 分以上另外用一个计数器。最后 `return avg, avg > 7.5 and good >= 2`。

</details>

<details><summary>提示 2：骨架</summary>

`class DinerReview:` → `__init__(self, diner, score, comment)` → `__str__`；`class Restaurant:` → `__init__(self, name)` 里有 `self.reviews = []` → `add_review` → `evaluate`

</details>

<details><summary>期望输出</summary>

```text
Average score: 8.00
Recommended: True
[9/10] Ivy says: Lovely view
[6/10] Jon says: Slow service
[10/10] Kay says: Best fish in town
[7/10] Leo says: Fair price
```

</details>

<details><summary>参考答案</summary>

```python
class DinerReview:
    def __init__(self, diner, score, comment):
        self.diner = diner
        self.score = score
        self.comment = comment

    def __str__(self):
        return f"[{self.score}/10] {self.diner} says: {self.comment}"


class Restaurant:
    def __init__(self, name):
        self.name = name
        self.reviews = []

    def add_review(self, review):
        self.reviews.append(review)

    def evaluate(self):
        if len(self.reviews) == 0:
            return 0, False
        total, good = 0, 0
        for r in self.reviews:
            total += r.score
            if r.score >= 9:
                good += 1
        avg = total / len(self.reviews)
        return avg, avg > 7.5 and good >= 2


shop = Restaurant("Sea Breeze")
shop.add_review(DinerReview("Ivy", 9, "Lovely view"))
shop.add_review(DinerReview("Jon", 6, "Slow service"))
shop.add_review(DinerReview("Kay", 10, "Best fish in town"))
shop.add_review(DinerReview("Leo", 7, "Fair price"))
avg, ok = shop.evaluate()
print(f"Average score: {avg:.2f}")
print(f"Recommended: {ok}")
for r in shop.reviews:
    print(r)
```

</details>

<details><summary>得分点</summary>

- 3 分｜DinerReview：__init__ 三个属性、__str__ 用 return
- 2 分｜Restaurant：__init__ 里有空列表，add_review 装对象
- 3 分｜evaluate：平均、计数、没有评价的情况
- 2 分｜条件：> 7.5 和 >= 2，返回元组
- 2 分｜建对象、拆开元组、按格式打印

</details>

<a id="oop-05"></a>

### oop-05　继承

`写代码` `6 分` `难度 ★★` `oop`

Given the class `Ticket` below, write a subclass `VipTicket` that also stores `lounge` (a lounge name). Its `price_after_discount()` gives 20% off, and `__str__` adds the lounge name.
```
class Ticket:
    def __init__(self, show, price):
        self.show = show
        self.price = price
    def price_after_discount(self):
        return self.price
    def __str__(self):
        return f"{self.show} ${self.price_after_discount():.0f}"
```
Print `Ticket("Cats", 500)` and `VipTicket("Cats", 500, "Gold Room")`.

<details><summary>中文翻译</summary>

写子类 `VipTicket`，多存一个休息室名字；打八折；`__str__` 后面加上休息室。打印两张票。

</details>

<details><summary>提示 1：用什么</summary>

子类的 `__init__` 第一行写 `super().__init__(show, price)`。

</details>

<details><summary>期望输出</summary>

```text
Cats $500
Cats $400, lounge: Gold Room
```

</details>

<details><summary>参考答案</summary>

```python
class Ticket:
    def __init__(self, show, price):
        self.show = show
        self.price = price

    def price_after_discount(self):
        return self.price

    def __str__(self):
        return f"{self.show} ${self.price_after_discount():.0f}"


class VipTicket(Ticket):
    def __init__(self, show, price, lounge):
        super().__init__(show, price)
        self.lounge = lounge

    def price_after_discount(self):
        return self.price * 0.8

    def __str__(self):
        return super().__str__() + f", lounge: {self.lounge}"


print(Ticket("Cats", 500))
print(VipTicket("Cats", 500, "Gold Room"))
```

</details>

<details><summary>得分点</summary>

- 2 分｜class VipTicket(Ticket) 和 super().__init__
- 2 分｜重写折扣
- 2 分｜__str__ 加休息室

</details>

<a id="sec-2"></a>

## 三、NumPy

<a id="np1-01"></a>

### np1-01　axis 选哪个

`选择` `难度 ★` `numpy-basic`

`data` 有 5 行（5 个学生）、3 列（3 次小测）。要**每次小测**的平均，得到 3 个数。写？

- **A.** `data.mean(axis=0)`
- **B.** `data.mean(axis=1)`
- **C.** `data.mean()`
- **D.** `data[0].mean()`

<details><summary>答案和解析</summary>

**A**

往下压，每一列剩一个数 → axis=0，得到 3 个。axis=1 得到 5 个（每个学生）。

</details>

<a id="np1-02"></a>

### np1-02　取第二列

`选择` `难度 ★` `numpy-basic`

`a` 是 4 行 3 列的数组。第二**列**整列怎么写？

- **A.** `a[1]`
- **B.** `a[2]`
- **C.** `a[1, :]`
- **D.** `a[:, 1]`

<details><summary>答案和解析</summary>

**D**

逗号前是行、后是列。冒号 = 所有行；1 = 第二列。A 和 C 是第二行。

</details>

<a id="np1-03"></a>

### np1-03　六个人七天的步数

`写代码` `8 分` `难度 ★★` `numpy-basic`

Rows are 6 people, columns are 7 days (thousand steps).
```
steps = np.array([[6, 7, 5, 8, 9, 12, 10],
                  [4, 6, 6, 7, 5, 9, 11],
                  [8, 8, 7, 9, 8, 14, 12],
                  [3, 5, 4, 6, 4, 8, 7],
                  [7, 9, 8, 6, 10, 11, 13],
                  [5, 4, 6, 6, 6, 12, 13]])
```
(a) Print the average of each day, rounded to 1 decimal. (b) Print **all** days with the highest average (Day 1 to Day 7). (c) Print how many people reached 10 or more on Day 6. (d) For each person, print the day with the most steps.

<details><summary>中文翻译</summary>

6 行是人，7 列是天（千步）。(a) 每天的平均，1 位小数；(b) 平均最高的**所有**天；(c) 第 6 天达到 10 的人数；(d) 每个人步数最多的是第几天。

</details>

<details><summary>提示 1：用什么</summary>

(a) axis=0；(b) `np.where(avg == avg.max())[0]`；(c) 条件加 `.sum()`；(d) `argmax(axis=1) + 1`。

</details>

<details><summary>期望输出</summary>

```text
Average per day: [ 5.5  6.5  6.   7.   7.  11.  11. ]
Highest: Day 6 (11.0)
Highest: Day 7 (11.0)
10 or more on Day 6: 4
Best day of each person: [6 7 6 6 7 7]
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
steps = np.array([[6, 7, 5, 8, 9, 12, 10],
                  [4, 6, 6, 7, 5, 9, 11],
                  [8, 8, 7, 9, 8, 14, 12],
                  [3, 5, 4, 6, 4, 8, 7],
                  [7, 9, 8, 6, 10, 11, 13],
                  [5, 4, 6, 6, 6, 12, 13]])
avg = steps.mean(axis=0)
print("Average per day:", avg.round(1))
for i in np.where(avg == avg.max())[0]:
    print(f"Highest: Day {i + 1} ({avg[i]:.1f})")
print("10 or more on Day 6:", (steps[:, 5] >= 10).sum())
print("Best day of each person:", steps.argmax(axis=1) + 1)
```

</details>

<details><summary>得分点</summary>

- 2 分｜(a) axis=0
- 2 分｜(b) 会处理并列，位置加 1
- 2 分｜(c) 第 6 天是第 5 列
- 2 分｜(d) axis=1，加 1

</details>

<a id="np1-04"></a>

### np1-04　评分出现几次

`写代码` `5 分` `难度 ★★` `numpy-basic`

`stars = np.array([5, 4, 4, 3, 5, 5, 2, 4, 5, 1])`. Print each star with its count using `np.unique`, then an array with "good" for 4 or above and "poor" otherwise.

<details><summary>中文翻译</summary>

用 `np.unique` 打印每种星数出现几次；再把 4 星或以上变成 good，其余 poor。

</details>

<details><summary>提示 1：用什么</summary>

`return_counts=True`；二选一用三个位置的 `np.where`。

</details>

<details><summary>期望输出</summary>

```text
1 stars: 1
2 stars: 1
3 stars: 1
4 stars: 3
5 stars: 4
['good' 'good' 'good' 'poor' 'good' 'good' 'poor' 'good' 'good' 'poor']
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
stars = np.array([5, 4, 4, 3, 5, 5, 2, 4, 5, 1])
values, counts = np.unique(stars, return_counts=True)
for v, c in zip(values, counts):
    print(f"{v} stars: {c}")
print(np.where(stars >= 4, "good", "poor"))
```

</details>

<details><summary>得分点</summary>

- 3 分｜unique 得到两个数组并配对打印
- 2 分｜np.where 三个位置

</details>

<a id="np2-01"></a>

### np2-01　第一列是城市名

`选择` `难度 ★` `numpy-file`

文件每行是“城市名, 12 个数字”，第一行是标题。只读数字，写哪一个？

- **A.** `np.loadtxt(f, delimiter=",")`
- **B.** `np.loadtxt(f, delimiter=",", skiprows=1)`
- **C.** `np.loadtxt(f, delimiter=",", skiprows=1, usecols=range(0, 12))`
- **D.** `np.loadtxt(f, delimiter=",", skiprows=1, usecols=range(1, 13))`

<details><summary>答案和解析</summary>

**D**

第 0 列是文字，要跳过；数字在第 1 到第 12 列，range 右边不含，所以写 13。

</details>

<a id="np2-02"></a>

### np2-02　商场人流

`写代码` `10 分` `难度 ★★` `numpy-file`

File `mall_visitors.txt` holds the visitors (thousand) of 6 malls in 12 months. (a) Load the names and the data; print the shape. (b) Print the malls whose visitors are **at least 250** in both July and August. (c) Print each mall that has more **total** visitors in the second half of the year than in the first half. (d) Print the yearly average of each mall (1 decimal) with a level: Large (300 or above), Medium (150 to below 300), Small (below 150).

<details><summary>中文翻译</summary>

文件里是 6 个商场 12 个月的人流（千人）。(a) 读进来，打印形状；(b) 七、八月都**达到 250** 的商场；(c) 下半年**总数**多于上半年的商场；(d) 每个商场的年平均（1 位小数）和级别：300 或以上 Large，150 到不足 300 Medium，不足 150 Small。

</details>

<details><summary>提示 1：用什么</summary>

七、八月是第 6、7 列：`data[:, 6:8]`；都达到用 `.all(axis=1)`；拿 True/False 去挑 `names[…]`。

</details>

<details><summary>期望输出</summary>

```text
(6, 12)
Busy in Jul and Aug: Harbour Station Lakeside Airport
Harbour has more visitors in the second half
Garden has more visitors in the second half
Station has more visitors in the second half
Lakeside has more visitors in the second half
Airport has more visitors in the second half
Harbour: 229.2 Medium
Garden: 136.7 Small
Station: 320.4 Large
Hilltop: 67.9 Small
Lakeside: 184.4 Medium
Airport: 266.8 Medium
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
path = "../data/mall_visitors.txt"
names = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
data = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 13))
print(data.shape)
print("Busy in Jul and Aug:", *names[(data[:, 6:8] >= 250).all(axis=1)])
for n, row in zip(names, data):
    if row[6:].sum() > row[:6].sum():
        print(n, "has more visitors in the second half")
for n, a in zip(names, data.mean(axis=1)):
    if a >= 300:
        level = "Large"
    elif a >= 150:
        level = "Medium"
    else:
        level = "Small"
    print(f"{n}: {a:.1f} {level}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜两次 loadtxt，参数对
- 3 分｜列位置对，两个月都达到
- 2 分｜两半的总数比较
- 3 分｜年平均和 if / elif / else 边界

</details>

<a id="sec-3"></a>

## 四、Pandas 和画图

<a id="pd1-01"></a>

### pd1-01　两个条件

`选择` `难度 ★` `pandas-read`

要 Central 分店而且数量大于 2 的行。哪个对？

- **A.** `df[df["Branch"] == "Central" and df["Quantity"] > 2]`
- **B.** `df[df["Branch"] == "Central" & df["Quantity"] > 2]`
- **C.** `df[(df["Branch"] == "Central") & (df["Quantity"] > 2)]`
- **D.** `df["Branch"] == "Central", df["Quantity"] > 2`

<details><summary>答案和解析</summary>

**C**

用 `&`，而且两个条件各自加括号。A 报 ambiguous，B 因为 `&` 先算而报错或算错。

</details>

<a id="pd1-02"></a>

### pd1-02　先认识一张表

`写代码` `6 分` `难度 ★` `pandas-read`

Read `cafe_orders.csv`. Print (a) the number of rows and columns; (b) the first 2 rows; (c) the number of missing values in `Rating`; (d) the number of orders whose quantity is 4 or more.

<details><summary>中文翻译</summary>

读 `cafe_orders.csv`，打印：(a) 行数列数；(b) 前两行；(c) Rating 缺几个；(d) 数量 4 或以上的订单数。

</details>

<details><summary>提示 1：用什么</summary>

`shape` 没有括号；条件加起来就是个数：`(df["Quantity"] >= 4).sum()`。

</details>

<details><summary>期望输出</summary>

```text
(300, 8)
   OrderID        Date   Branch  ... UnitPrice  CustomerAge  Rating
0     1001  2026-09-01  Central  ...        38           44     4.4
1     1002  2026-09-01  Central  ...        38           46     3.5

[2 rows x 8 columns]
Missing ratings: 24
Orders with 4 or more: 30
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
print(df.shape)
print(df.head(2))
print("Missing ratings:", df["Rating"].isnull().sum())
print("Orders with 4 or more:", (df["Quantity"] >= 4).sum())
```

</details>

<details><summary>得分点</summary>

- 2 分｜读文件和 shape
- 1 分｜head(2)
- 1.5 分｜缺失个数
- 1.5 分｜条件计数

</details>

<a id="pd2-01"></a>

### pd2-01　改了怎么没变

`选择` `难度 ★` `pandas-clean`

```
df.dropna(subset=["Rating"])
print(df["Rating"].isnull().sum())
```
打印出来还是 24。为什么？

- **A.** dropna 只能删整列
- **B.** 结果没有存回 df
- **C.** 要先 import numpy
- **D.** Rating 不是数字

<details><summary>答案和解析</summary>

**B**

大多数 Pandas 方法交出一张**新表**，原来的不变。写 `df = df.dropna(subset=["Rating"])`。

</details>

<a id="pd2-02"></a>

### pd2-02　先删还是先填

`选择` `难度 ★★` `pandas-clean`

CustomerAge 里有 999 这种乱填的值，还有几个缺失，打算用平均数填。次序应该是？

- **A.** 先用平均数填，再删 999
- **B.** 先删 999，再算平均数去填
- **C.** 两个次序一样
- **D.** 都不用处理

<details><summary>答案和解析</summary>

**B**

999 会把平均数拉高，填进去的值就错了。先清掉乱值，再算。

</details>

<a id="pd2-03"></a>

### pd2-03　清理订单表

`写代码` `8 分` `难度 ★★` `pandas-clean`

From `cafe_orders.csv`: (a) print how many rows have `CustomerAge` equal to 999 and remove them; (b) fill the missing `Rating` with the median rating; (c) print the shape and the total number of missing values; (d) print the youngest and the oldest customer age.

<details><summary>中文翻译</summary>

(a) 打印年龄是 999 的行数，并删掉；(b) 用评分的中位数填缺失；(c) 打印现在的形状和缺失总数；(d) 打印最小和最大年龄。

</details>

<details><summary>提示 1：用什么</summary>

每一步都要存回去。缺失总数用 `df.isnull().sum().sum()`。

</details>

<details><summary>期望输出</summary>

```text
Invalid ages: 6
(294, 8)
Missing: 0
16 57
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
print("Invalid ages:", (df["CustomerAge"] == 999).sum())
df = df[df["CustomerAge"] != 999]
df["Rating"] = df["Rating"].fillna(df["Rating"].median())
print(df.shape)
print("Missing:", df.isnull().sum().sum())
print(df["CustomerAge"].min(), df["CustomerAge"].max())
```

</details>

<details><summary>得分点</summary>

- 3 分｜数出来并删掉，存回 df
- 2 分｜中位数填，存回那一列
- 2 分｜形状和缺失总数
- 1 分｜最小最大

</details>

<a id="pd2-04"></a>

### pd2-04　用 IQR 找离群值

`写代码` `6 分` `难度 ★★★` `pandas-clean`

In `cafe_orders.csv` (after removing age 999), `Amount = Quantity × UnitPrice`. Values below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR are outliers (IQR = Q3 − Q1). Print Q1, Q3, the upper limit and the number of outliers.

<details><summary>中文翻译</summary>

删掉 999 后，金额 = 数量 × 单价。低于 Q1 − 1.5×IQR 或高于 Q3 + 1.5×IQR 的叫离群值（IQR = Q3 − Q1，中间一半数据的宽度）。打印 Q1、Q3、上限、离群值的个数。

</details>

<details><summary>提示 1：用什么</summary>

`df["Amount"].quantile(0.25)`；两头用 `|`，各加括号。

</details>

<details><summary>期望输出</summary>

```text
38.0 78.0 138.0
Outliers: 17
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]
df["Amount"] = df["Quantity"] * df["UnitPrice"]
Q1, Q3 = df["Amount"].quantile(0.25), df["Amount"].quantile(0.75)
IQR = Q3 - Q1
low, high = Q1 - 1.5 * IQR, Q3 + 1.5 * IQR
out = df[(df["Amount"] < low) | (df["Amount"] > high)]
print(Q1, Q3, high)
print("Outliers:", len(out))
```

</details>

<details><summary>得分点</summary>

- 2 分｜quantile 两个
- 2 分｜IQR 和上下限
- 2 分｜用 | 挑出来并计数

</details>

<a id="pd3-01"></a>

### pd3-01　每个分店的总额

`选择` `难度 ★` `pandas-group`

哪一句给出**每个分店的总金额**？

- **A.** `df["Branch"].value_counts()`
- **B.** `df["Amount"].sum()`
- **C.** `df.groupby("Branch")["Amount"].sum()`
- **D.** `df.groupby("Amount")["Branch"].sum()`

<details><summary>答案和解析</summary>

**C**

按 Branch 分堆，每堆把 Amount 加起来。A 数的是订单数，B 是全部加在一起，D 分错了。

</details>

<a id="pd3-02"></a>

### pd3-02　销售小结

`写代码` `8 分` `难度 ★★` `pandas-group`

After removing age 999 from `cafe_orders.csv`, add `Amount`. Print (a) the total sales with a thousand separator; (b) the total sales of each branch, high to low; (c) the product with the highest **average** amount and that average (2 decimals).

<details><summary>中文翻译</summary>

删掉 999 并加上 Amount 后：(a) 总销售额，千位逗号；(b) 每个分店的总额，从高到低；(c) **平均**金额最高的产品和它的平均（2 位小数）。

</details>

<details><summary>提示 1：用什么</summary>

`sort_values(ascending=False)`；`g.idxmax()` 给名字，`g.max()` 给数字。

</details>

<details><summary>期望输出</summary>

```text
Total sales: $18,830
Branch
Central     6496
Mong Kok    4754
Wan Chai    4666
Sha Tin     2914
Name: Amount, dtype: int64
Mocha: 92.24
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]
df["Amount"] = df["Quantity"] * df["UnitPrice"]
print(f"Total sales: ${df['Amount'].sum():,}")
print(df.groupby("Branch")["Amount"].sum().sort_values(ascending=False))
g = df.groupby("Product")["Amount"].mean()
print(f"{g.idxmax()}: {g.max():.2f}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜新列和总额格式
- 3 分｜groupby + sum + 排序
- 3 分｜groupby + mean + idxmax

</details>

<a id="pd3-03"></a>

### pd3-03　按规则加一列

`写代码` `6 分` `难度 ★★` `pandas-group`

Add a column `AgeGroup`: Student (below 23), Working (23 to 49), Senior (50 or above). Print the number of orders in each group, and the average quantity of each group (2 decimals).

<details><summary>中文翻译</summary>

加一列年龄组：23 岁以下 Student，23–49 Working，50 或以上 Senior。打印每组几张订单、每组平均数量（2 位小数）。先删 999。

</details>

<details><summary>提示 1：用什么</summary>

写一个函数，再 `df["CustomerAge"].apply(函数名)`，函数名后面不加括号。

</details>

<details><summary>期望输出</summary>

```text
AgeGroup
Working    238
Student     38
Senior      18
Name: count, dtype: int64
AgeGroup
Senior     2.00
Student    2.03
Working    1.95
Name: Quantity, dtype: float64
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]

def group(a):
    if a < 23:
        return "Student"
    elif a < 50:
        return "Working"
    return "Senior"

df["AgeGroup"] = df["CustomerAge"].apply(group)
print(df["AgeGroup"].value_counts())
print(df.groupby("AgeGroup")["Quantity"].mean().round(2))
```

</details>

<details><summary>得分点</summary>

- 3 分｜函数和 apply，边界对
- 1.5 分｜value_counts
- 1.5 分｜groupby 平均

</details>

<a id="pd3-04"></a>

### pd3-04　分组平均放回每一行

`写代码` `6 分` `难度 ★★★` `pandas-group`

For each order, compute how much its `Amount` is above the average amount of the **same branch** (a new column `Diff`, 2 decimals). Print the 3 orders with the largest `Diff` (columns OrderID, Branch, Amount, Diff).

<details><summary>中文翻译</summary>

每张订单的金额，比**同一个分店**的平均高多少？加一列 Diff（2 位小数），打印 Diff 最大的 3 张（四栏）。先删 999。

</details>

<details><summary>提示 1：用什么</summary>

先算每个分店的平均 `g`，再 `df["Branch"].map(g)`，每一行就拿到自己分店的平均。

</details>

<details><summary>期望输出</summary>

```text
     OrderID    Branch  Amount    Diff
171     1172  Wan Chai     210  143.34
170     1171  Wan Chai     210  143.34
216     1217   Central     210  138.62
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/cafe_orders.csv")
df = df[df["CustomerAge"] != 999]
df["Amount"] = df["Quantity"] * df["UnitPrice"]
g = df.groupby("Branch")["Amount"].mean()
df["Diff"] = (df["Amount"] - df["Branch"].map(g)).round(2)
print(df.sort_values("Diff", ascending=False)[["OrderID", "Branch", "Amount", "Diff"]].head(3))
```

</details>

<details><summary>得分点</summary>

- 2 分｜每个分店的平均
- 2 分｜map 放回每一行再相减
- 2 分｜排序取前 3 和四栏

</details>

<a id="plt-01"></a>

### plt-01　用哪种图

`分类` `难度 ★` `plots`

可选：柱状图 / 折线图 / 直方图 / 散点图

1. 五个分店的总销售额比大小
2. 过去 12 个月人流怎么变化
3. 300 位客人的年龄集中在哪一段
4. 房子大小和租金有没有关系
5. 每种产品的订单数

<details><summary>答案和解析</summary>

1. 柱状图
2. 折线图
3. 直方图
4. 散点图
5. 柱状图

类别比大小用柱状图；时间用折线；一列数字的分布用直方图；两列数字的关系用散点图。

</details>

<a id="plt-02"></a>

### plt-02　画每个分店的平均评分

`写代码` `6 分` `难度 ★★` `plots`

From `cafe_orders.csv`, drop the rows with missing `Rating`, then draw a bar chart of the average rating of each branch, with a title and both axis labels.

<details><summary>中文翻译</summary>

删掉评分缺失的行，画每个分店平均评分的柱状图，要有标题和两个轴的名字。

</details>

<details><summary>提示 1：用什么</summary>

先 groupby 算好，再 `plt.bar(g.index, g.values)`。

</details>

<details><summary>期望输出</summary>

```text
Branch
Central     3.86
Mong Kok    4.11
Sha Tin     3.94
Wan Chai    3.85
Name: Rating, dtype: float64
```

![图](img/out-plt-02.svg)

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("../data/cafe_orders.csv").dropna(subset=["Rating"])
g = df.groupby("Branch")["Rating"].mean()
print(g.round(2))
plt.bar(g.index, g.values)
plt.title("Average rating by branch")
plt.xlabel("Branch")
plt.ylabel("Average rating")
plt.show()
```

</details>

<details><summary>得分点</summary>

- 2 分｜删缺失、分组平均
- 2 分｜bar 的横轴竖轴对
- 2 分｜标题和两个轴名

</details>

<a id="sec-4"></a>

## 五、sklearn

<a id="ml-01"></a>

### ml-01　文字列怎么变数字

`分类` `难度 ★` `ml-classify`

可选：LabelEncoder / get_dummies / 直接删掉

1. Cancelled：Yes / No
2. District：五个地区
3. MemberID：每人一个编号
4. Gender：两种
5. Colour：Black / White / Blue

<details><summary>答案和解析</summary>

1. LabelEncoder
2. get_dummies
3. 直接删掉
4. LabelEncoder
5. get_dummies

两种 → 0/1；三种以上又没有大小 → 每种一列；编号没有规律可学。

</details>

<a id="ml-02"></a>

### ml-02　四个变量的次序

`选择` `难度 ★` `ml-classify`

哪一行对？

- **A.** `X_train, y_train, X_test, y_test = train_test_split(X, y)`
- **B.** `X_train, X_test, y_train, y_test = train_test_split(X, y)`
- **C.** `X_test, X_train, y_test, y_train = train_test_split(X, y)`
- **D.** `X, y = train_test_split(X_train, X_test)`

<details><summary>答案和解析</summary>

**B**

先 X 的两份（训练、测试），再 y 的两份。写错了不一定马上报错，但结果全错。

</details>

<a id="ml-03"></a>

### ml-03　训练 1.00，测试 0.71

`选择` `难度 ★★` `ml-classify`

一棵没有限制深度的决策树，训练集准确率 1.00，测试集 0.71。最合适的说法和做法是？

- **A.** 模型很好，直接用
- **B.** 欠拟合，让树更深
- **C.** 过拟合，设 max_depth 或 min_samples_leaf
- **D.** 把测试集也拿来训练

<details><summary>答案和解析</summary>

**C**

旧资料全背下来了，遇到新的就不准。限制树的深度，让它学大规律。

</details>

<a id="ml-04"></a>

### ml-04　从混淆矩阵算四个分数

`手算` `4 分` `难度 ★★` `ml-classify`

```
          猜 0   猜 1
真 0      50     10
真 1       8     32
```
1 是“会退会”。算 accuracy、precision、recall（保留 2 位小数）。

<details><summary>提示</summary>

precision 看“猜 1”那一列，recall 看“真 1”那一行。

</details>

<details><summary>答案和步骤</summary>

- accuracy：**0.82**
- precision：**0.76**
- recall：**0.8**

accuracy = (50 + 32) / 100 = 0.82；precision = 32 / (10 + 32) = 0.76；recall = 32 / (8 + 32) = 0.80。

</details>

<a id="ml-05"></a>

### ml-05　健身房退会，从头做一遍

`写代码` `14 分` `难度 ★★★` `ml-classify`

Use `gym_members.csv` to predict `Cancelled`. (1) Fill missing `Age` with the median; drop `MemberID`. (2) LabelEncoder for `Cancelled` and `Gender`; one-hot encode `Plan`. (3) 75% training, 25% test, `random_state=5`. (4) Decision tree: `criterion="gini"`, `max_depth=4`, `random_state=0`; print the confusion matrix and accuracy, precision, recall, F1 (4 decimals). (5) Logistic regression with `max_iter=5000`; print its accuracy and say which model is more accurate.

<details><summary>中文翻译</summary>

用会员资料猜会不会退会。(1) 年龄缺失用中位数填，删编号；(2) Cancelled、Gender 用 LabelEncoder，Plan 用独热编码；(3) 75% 训练、25% 测试，random_state=5；(4) 决策树照参数，打印混淆矩阵和四个分数（4 位小数）；(5) 逻辑回归，打印准确率，并说哪个更准。

</details>

<details><summary>提示 1：用什么</summary>

照九步走。test_size=0.25。

</details>

<details><summary>期望输出</summary>

```text
[[30  8]
 [14  8]]
Accuracy: 0.6333
Precision: 0.5000
Recall: 0.3636
F1: 0.4211
Logistic regression accuracy: 0.7333
More accurate: Logistic regression
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

df = pd.read_csv("../data/gym_members.csv")
df["Age"] = df["Age"].fillna(df["Age"].median())
df = df.drop(columns=["MemberID"])
le = LabelEncoder()
for c in ["Cancelled", "Gender"]:
    df[c] = le.fit_transform(df[c])
df = pd.get_dummies(df, columns=["Plan"], dtype=int)

X, y = df.drop(columns=["Cancelled"]), df["Cancelled"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=5)

dt = DecisionTreeClassifier(criterion="gini", max_depth=4, random_state=0)
dt.fit(X_train, y_train)
dt_pred = dt.predict(X_test)
print(confusion_matrix(y_test, dt_pred))
for name, f in [("Accuracy", accuracy_score), ("Precision", precision_score), ("Recall", recall_score), ("F1", f1_score)]:
    print(f"{name}: {f(y_test, dt_pred):.4f}")

lr = LogisticRegression(max_iter=5000)
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
a, b = accuracy_score(y_test, dt_pred), accuracy_score(y_test, lr_pred)
print(f"Logistic regression accuracy: {b:.4f}")
print("More accurate:", "Decision tree" if a > b else "Logistic regression")
```

</details>

<details><summary>得分点</summary>

- 3 分｜补缺失、删编号
- 3 分｜两种编码
- 2 分｜X、y 和拆分参数
- 3 分｜决策树参数、fit 训练集、predict 测试集、四个分数
- 3 分｜逻辑回归和比较

</details>

<details><summary>为什么</summary>

不同电脑、不同版本的 sklearn，最后一两位小数可能不一样，步骤对就有分。

</details>

<a id="reg-01"></a>

### reg-01　分类还是回归

`选择` `难度 ★` `ml-regress`

哪一个要用**回归**？

- **A.** 猜一封邮件是不是垃圾邮件
- **B.** 猜客户会不会还款
- **C.** 猜一部二手手机能卖多少钱
- **D.** 猜照片里是猫还是狗

<details><summary>答案和解析</summary>

**C**

价钱是一个数，用回归。其余都是猜类别。

</details>

<a id="reg-02"></a>

### reg-02　系数怎么解释

`选择` `难度 ★★` `ml-regress`

模型：Rent = … − 90 × BuildingAge …。正确的说法是？

- **A.** 楼龄每多一年，月租变成 90 元
- **B.** 其他条件一样，楼龄每多一年，预测的月租少 90 元
- **C.** 90% 的租金由楼龄决定
- **D.** 楼龄越大，月租越高

<details><summary>答案和解析</summary>

**B**

系数是“其他不变，这一项加 1，结果变多少”。负号表示减少。

</details>

<a id="reg-03"></a>

### reg-03　猜租金

`写代码` `10 分` `难度 ★★★` `ml-regress`

Use `flat_rent.csv` to predict `Rent`. Drop `FlatID`, one-hot encode `District` with `drop_first=True`, use 30% as test data with `random_state=8`, fit a linear regression and print MSE, RMSE (2 decimals) and R² (4 decimals). Then predict the rent of a 500 sq ft flat on floor 10, 5 years old, in Kowloon (rounded to a whole number).

<details><summary>中文翻译</summary>

猜月租。删编号，地区独热编码并去掉第一类；30% 测试，random_state=8；线性回归，打印 MSE、RMSE（2 位）、R²（4 位）。再猜：500 平方英尺、10 楼、5 年楼龄、九龙的月租（取整数）。

</details>

<details><summary>提示 1：用什么</summary>

新房子也要有一样的栏、一样的次序：`pd.DataFrame([{...}])[X.columns]`。

</details>

<details><summary>期望输出</summary>

```text
MSE:  1752319.94
RMSE: 1323.75
R2:   0.9203
Predicted rent: 20940
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("../data/flat_rent.csv").drop(columns=["FlatID"])
df = pd.get_dummies(df, columns=["District"], drop_first=True, dtype=int)
X, y = df.drop(columns=["Rent"]), df["Rent"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=8)
reg = LinearRegression()
reg.fit(X_train, y_train)
reg_pred = reg.predict(X_test)
mse = mean_squared_error(y_test, reg_pred)
print(f"MSE:  {mse:.2f}")
print(f"RMSE: {mse ** 0.5:.2f}")
print(f"R2:   {r2_score(y_test, reg_pred):.4f}")
new = pd.DataFrame([{"SizeSqft": 500, "Floor": 10, "BuildingAge": 5, "District_Kowloon": 1, "District_New Territories": 0}])[X.columns]
print(f"Predicted rent: {reg.predict(new)[0]:.0f}")
```

</details>

<details><summary>得分点</summary>

- 2 分｜删编号、独热编码
- 2 分｜X、y 和拆分
- 2 分｜fit 和 predict
- 2 分｜MSE、RMSE、R²
- 2 分｜新房子的栏一样，预测出来

</details>

<a id="sec-5"></a>

## 六、考场

<a id="exm-01"></a>

### exm-01　报错先猜原因

`分类` `难度 ★` `exam-skill`

可选：前面的格子没跑 / 列名打错 / 挑行用了 and / 还有缺失值 / 忘了括号

1. NameError: name 'X_train' is not defined
2. KeyError: 'Amout'
3. The truth value of a Series is ambiguous
4. ValueError: Input X contains NaN
5. 打印出 <bound method Shop.average of …>

<details><summary>答案和解析</summary>

1. 前面的格子没跑
2. 列名打错
3. 挑行用了 and
4. 还有缺失值
5. 忘了括号

先看报错的最后一行，再对照。别一行一行从头改。

</details>

<a id="exm-02"></a>

### exm-02　交卷前最该做的一件事

`选择` `难度 ★` `exam-skill`

剩 8 分钟，所有题都写完了，每一格都单独跑过。先做什么？

- **A.** 把代码改得更短
- **B.** Restart Kernel and Run All Cells，看从头到尾能不能跑通
- **C.** 换更漂亮的图表颜色
- **D.** 把注释翻译成英文

<details><summary>答案和解析</summary>

**B**

平时格子会来回跑，删掉的变量还留在内存里。重新从头跑一遍，才知道别人打开时能不能用。

</details>

