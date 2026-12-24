# 函数依赖和三个范式：把一张乱表拆干净
<!-- topic: norm-fd, norm-3nf | min: 60 -->

## 先看乱表惹的祸

| Order_ID | Order_Date | Cust_ID | Cust_Name | Drink_ID | Drink_Name | Price | Qty |
|---|---|---|---|---|---|---|---|
| 1 | 12-01 | C1 | Amy | D1 | Latte | 38 | 3 |
| 1 | 12-01 | C1 | Amy | D3 | Green Tea | 30 | 2 |
| 2 | 12-02 | C2 | Ben | D1 | Latte | 38 | 5 |

主键是 Order_ID + Drink_ID 两栏合起来。

- **插入异常** insertion anomaly：新出了一款饮品，还没人点，没有 Order_ID，就存不进来。
- **删除异常** deletion anomaly：取消了 2 号单，Ben 这位客人的资料也一起没了。
- **修改异常** modification anomaly：Latte 涨价，要改两行，漏一行就前后不一。

## 函数依赖：知道 A 就能确定 B

写成 `A → B`，读作“A 决定 B”。知道 Drink_ID 是 D1，就一定知道名字是 Latte、价格是 38，所以 `Drink_ID → Drink_Name, Price`。

![依赖图](../img/fd-order.svg)

| 名字 | 意思 | 上表的例子 |
|---|---|---|
| full dependency 完全依赖 | 要整个主键才能决定 | Order_ID, Drink_ID → Qty |
| **partial dependency** 部分依赖 | 主键的**一部分**就能决定一个非主键栏 | Drink_ID → Drink_Name |
| **transitive dependency** 传递依赖 | 一个**非主键**栏决定另一个非主键栏 | Cust_ID → Cust_Name |

## 三个范式一句话

| 范式 | 条件 | 怎么做到 |
|---|---|---|
| 1NF | 每格一个值，有主键 | 把多值拆成多行或新表 |
| 2NF | 1NF + 没有部分依赖 | 谁被一半主键决定，就跟着那一半搬去新表 |
| 3NF | 2NF + 没有传递依赖 | 谁被非主键决定，就跟着它搬去新表 |

> [!TIP]
> 口诀：**决定者带着被决定的搬家，旧表留下决定者当外键。**

一步步拆：

```
2NF 之后：
ORDER_LINE (Order_ID, Drink_ID, Qty)
DRINK      (Drink_ID, Drink_Name, Price)
ORDER      (Order_ID, Order_Date, Cust_ID, Cust_Name)    ← 还有传递依赖

3NF 之后：
ORDER_LINE (Order_ID, Drink_ID, Qty)          Order_ID → ORDER，Drink_ID → DRINK
DRINK      (Drink_ID, Drink_Name, Price)
ORDER      (Order_ID, Order_Date, Cust_ID)    Cust_ID → CUSTOMER
CUSTOMER   (Cust_ID, Cust_Name)
```

## 考场上找坏依赖：两查

1. **复合主键的表**：每个非主键栏问一句“只知道主键的一半，能不能确定它？”能 → 部分依赖。
2. **每张表的非主键栏两两看**：有没有一栏能决定另一栏？最像的线索是“编号 + 名字”“名字 + 电话”“房号 + 容量”成对出现。

主键只有一栏的表，不可能有部分依赖，直接查第 2 条。

## 答案怎么写

**写出函数依赖**：一行一条，左边写决定者，栏名照抄。

```
Cust_ID → Cust_Name
Order_ID → Order_Date, Cust_ID
Order_ID, Drink_ID → Qty
```

**写出 3NF**：有坏依赖，写四句：哪张表不是 3NF、为什么（写出依赖链）、拆成什么、其余的表不变并重写一遍。没有坏依赖，写一句 `All relations are already in 3NF.` 然后重写全部的表，标好主键外键。

> [!WARNING]
> 只写一句“都是 3NF”不重写表，会丢掉一半分数。
