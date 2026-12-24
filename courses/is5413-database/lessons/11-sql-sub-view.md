# 子查询、UNION 和视图
<!-- topic: sql-sub, sql-view | min: 60 -->

## 子查询：括号里先算出一个名单

“教 Yoga 的教练叫什么？”（健身中心库，[数据在这里](../databases.md#gym)）

```sql
SELECT Coach_Name
FROM COACH
WHERE Coach_ID IN (SELECT Coach_ID FROM CLASS WHERE Class_Name = 'Yoga');
```

先跑括号里的，得到名单 (C2)，再跑外面的。

## 找“没有……的”：一律用 NOT IN

“哪些会员从来没有报过课？”

```sql
SELECT Member_Name
FROM MEMBER
WHERE Member_ID NOT IN (SELECT Member_ID FROM ENROL);
```

结果：Derek。

> [!IMPORTANT]
> 固定三行：**外层只放主表；NOT IN 前后是同一个编号；括号里是“做过这件事的人”的名单。** 外层 FROM 后面出现逗号就要警觉：多连一张 ENROL，没报过课的人在连接时就已经被丢掉了。

> [!WARNING]
> 名单里如果有 NULL，`NOT IN` 会一行都不返回。例如 CLASS 里 Dance 还没有教练（Coach_ID 是 NULL），找“没有教课的教练”就要写 `… NOT IN (SELECT Coach_ID FROM CLASS WHERE Coach_ID IS NOT NULL)`。

**常见的错法：** 找“教 Yoga 但不教 Boxing 的教练”，写成 `WHERE Class_Name = 'Yoga' AND Class_Name <> 'Boxing'`。同一行的名字既然是 Yoga，当然不是 Boxing，后半句等于没写。要用 IN + NOT IN。

## 和一个数比

“哪些课比平均学费贵？”括号里先算出一个数：

```sql
SELECT Class_Name, Fee
FROM CLASS
WHERE Fee > (SELECT AVG(Fee) FROM CLASS);
```

平均是 150，结果是 Boxing 200、Pilates 180。

## UNION：两份名单接成一份

“所有会员或教练住的地区”：

```sql
SELECT District FROM MEMBER
UNION
SELECT District FROM COACH;
```

两边的栏数和类型要一样，重复的只留一个。题目里“either A or B”“出现在任何一边”就是它。用连接去做，只会得到两边**都有**的地区。

## 视图：存起来的一条 SELECT

```sql
CREATE VIEW STAFF_PUBLIC AS
SELECT Staff_ID, Staff_Name, Store_ID
FROM STAFF;
```

建好以后当成普通的表来查：`SELECT * FROM STAFF_PUBLIC;`

**视图是虚拟的表，自己不存数据**，每次查的时候才去基表里拿，所以永远是最新的。

![视图](../img/view-users.svg)

| 为什么要视图 | 咖啡店的例子 |
|---|---|
| 简化查询 | 把三张表的长连接存成一个名字，前台直接查 |
| 总是最新 | 基表加了新员工，视图里马上有 |
| 每人看自己需要的 | 店长只看自己店 |
| **加强安全** | 藏掉 Salary 栏、藏掉别的店的行；只给用户视图的权限，不给基表的权限 |

> [!TIP]
> 视图不只是“藏起来”。真正让它安全的是最后半句：**权限只给到视图**。如果用户同时能查基表，藏了也没用。
