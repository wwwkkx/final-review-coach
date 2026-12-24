# 聚合和分组：“每个……有多少”
<!-- topic: sql-agg | min: 45 -->

## 五个聚合函数：把很多行算成一个数

```sql
SELECT COUNT(*), MAX(Salary), MIN(Salary), AVG(Salary), SUM(Salary)
FROM STAFF;
```

| COUNT(*) | MAX | MIN | AVG | SUM |
|---|---|---|---|---|
| 6 | 30000 | 17000 | 23000 | 138000 |

没有分组，整张表只出一行。

## GROUP BY：先分堆，每堆算一个数

“每家店有几个员工？”

| 先按 Store_ID 分堆 | 再数每堆 |
|---|---|
| S1：Amy、Ben、Eva | 3 |
| S2：Cara、Dan | 2 |
| S3：Fred | 1 |

```sql
SELECT Store_ID, COUNT(*) AS NumOfStaff
FROM STAFF
GROUP BY Store_ID;
```

> [!IMPORTANT]
> **铁律：** SELECT 里凡是没有套聚合函数的栏，都要原样出现在 GROUP BY 里。`SELECT Store_ID, COUNT(*)` 后面一定跟 `GROUP BY Store_ID`。

题目里的 **each / per / for every** 就是分组的信号。

## HAVING：筛的是“堆”，不是“行”

“哪些店的员工超过 1 人？”

```sql
SELECT Store_ID, COUNT(*)
FROM STAFF
GROUP BY Store_ID
HAVING COUNT(*) > 1;
```

| 用谁 | 筛什么 | 什么时候筛 |
|---|---|---|
| WHERE | 一行一行筛 | 分组**之前** |
| HAVING | 一堆一堆筛 | 分组**之后**，条件里通常有 COUNT、AVG、SUM |

两个可以一起用：“只看咖啡师，哪些店的咖啡师超过 1 人？”

```sql
SELECT Store_ID, COUNT(*)
FROM STAFF
WHERE Job_Title = 'Barista'
GROUP BY Store_ID
HAVING COUNT(*) > 1;
```

> [!WARNING]
> - `GROUP BY` 前面没有 `AND`，它自己是一段。
> - “把学生按班**列出来**”是排序（ORDER BY），因为要看到每一行；“每个班**有几个**学生”才是分组（GROUP BY）。
