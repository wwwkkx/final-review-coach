# SQL 入门：SELECT 一步一步加
<!-- topic: sql-select | min: 50 -->

下面都用连锁咖啡店的表，完整数据在[练习用数据库](../databases.md#shop)。

## 第 1 步：要哪几栏，从哪张表

```sql
SELECT Staff_Name, Salary
FROM STAFF;
```

`SELECT` 后面写题目要你**显示**的栏，`FROM` 后面写表名。全都要就写 `*`。

## 第 2 步：WHERE，只要符合条件的行

```sql
SELECT Staff_Name, Salary
FROM STAFF
WHERE Salary > 20000;
```

| Staff_Name | Salary |
|---|---|
| Amy | 28000 |
| Dan | 30000 |
| Fred | 26000 |

- 数字直接写：`Salary > 20000`
- 文字和日期加单引号：`Job_Title = 'Barista'`、`Sale_Date >= '2026-12-02'`
- 不等于写 `<>`

## 第 3 步：两个条件用 AND、OR

```sql
SELECT Staff_Name
FROM STAFF
WHERE Store_ID = 'S1' AND Job_Title = 'Barista';
```

结果是 Ben 和 Eva。`AND` 两个都要成立，`OR` 有一个就行。一条 SQL 里 `WHERE` 只写一次，后面的条件都用 `AND` 接。

## 第 4 步：ORDER BY 排序

```sql
SELECT Drink_Name, Price
FROM DRINK
WHERE Category = 'Tea'
ORDER BY Price DESC;
```

从高到低写 `DESC`；从低到高不用写（默认）。

## 第 5 步：给结果起名、去掉重复

```sql
SELECT DISTINCT Category FROM DRINK;          -- 每种类别只出现一次
SELECT COUNT(*) AS NumOfStaff FROM STAFF;     -- 结果那一栏叫 NumOfStaff
```

## 书写顺序（背下来）

```
SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY
```

> [!TIP]
> 写之前先回答三句话：**显示什么**（SELECT）、**在哪张表**（FROM）、**什么条件**（WHERE）。把题目里要显示的栏圈出来，写完再对一遍。

> [!WARNING]
> 看清动词：list / show 是把行列出来；how many / number of 才是数数，用 `COUNT(*)`。
> 栏名和值照题目一个字母一个字母抄：下划线不要写成减号，`'S1'` 不要写成 `'s1'`。
