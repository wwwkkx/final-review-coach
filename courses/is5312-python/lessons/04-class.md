# class：把资料和做法放在一起
<!-- topic: oop | min: 80 -->

## 为什么要 class

一家餐厅收到很多条评价，每条都有姓名、分数、留言。用三个列表分开放，很容易错位。**类**（class）是一张模板，按模板做出来的每一个叫**对象**（object），一条评价就是一个对象。

## 第一个类：一条评价

```python
class Review:
    def __init__(self, name, score, comment):
        self.name = name
        self.score = score
        self.comment = comment

    def __str__(self):
        return f"[{self.score}/10] {self.name}: {self.comment}"

r1 = Review("Amy", 8, "Great noodles")
print(r1.score)
print(r1)
```

```text
8
[8/10] Amy: Great noodles
```

一行一行看：

- `__init__`：**新建对象时自动运行**。前后各两条下划线。
- `self`：“我自己这个对象”。每个方法的第一个参数都是它，调用时不用给。
- `self.score = score`：把收到的分数存到自己身上。
- `__str__`：`print(对象)` 时自动运行，必须 **return** 一个字符串，不是 print。

## 第二个类：餐厅，里面装着很多条评价

```python
class Restaurant:
    def __init__(self, name):
        self.name = name
        self.reviews = []                 # 空列表，等着装 Review 对象

    def add_review(self, review):
        self.reviews.append(review)

    def average(self):
        if len(self.reviews) == 0:        # 没有评价时不能除以 0
            return 0
        total = 0
        for r in self.reviews:
            total += r.score              # r 是一个 Review，点出它的分数
        return total / len(self.reviews)

    def result(self):
        avg = self.average()              # 叫自己的另一个方法，要写 self.
        good = 0
        for r in self.reviews:
            if r.score >= 8:
                good += 1
        return avg, avg >= 7 and good >= 2     # 交出一个元组

shop = Restaurant("Lucky Noodle")
shop.add_review(r1)
shop.add_review(Review("Ben", 6, "Too salty"))
shop.add_review(Review("Cara", 9, "Will come again"))
avg, ok = shop.result()
print(f"Average: {avg:.2f}")
print(f"Recommended: {ok}")
for r in shop.reviews:
    print(r)
```

```text
Average: 7.67
Recommended: True
[8/10] Amy: Great noodles
[6/10] Ben: Too salty
[9/10] Cara: Will come again
```

> [!IMPORTANT]
> 这类题的五个得分点：两个类的 `__init__`、`__str__` 用 return、列表装**对象**、循环里用 `r.score`、方法返回元组并在外面拆开。

## 继承：在旧模板上加一点

```python
class VerifiedReview(Review):             # 括号里写父类
    def __init__(self, name, score, comment, order_no):
        super().__init__(name, score, comment)   # 先让父类把旧的三样存好
        self.order_no = order_no

    def __str__(self):                    # 重写，盖过父类的版本
        return super().__str__() + f" (order {self.order_no})"

print(VerifiedReview("Dan", 7, "Fast service", "A102"))
```

```text
[7/10] Dan: Fast service (order A102)
```

> [!WARNING]
> 最常见的四个错：方法漏了 `self`；`__init__` 只写一条下划线；`self.reviews = []` 写在 `__init__` 外面；`r1.average` 忘了括号，打印出一串 `<bound method …>`。
