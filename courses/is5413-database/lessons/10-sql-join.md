# 多表连接：把两张表的行配成对
<!-- topic: sql-join | min: 45 -->

## 只把两张表写进 FROM 会怎样

```sql
SELECT Staff_Name, Store_Name FROM STAFF, STORE;
```

6 个员工 × 4 家店 = 24 行，每个员工都跟每家店配了一次，叫**笛卡尔积**（Cartesian product）。大部分是假的：Amy 不在 Peak Cafe 上班。

## 加上连接条件，只留配得上的

```sql
SELECT E.Staff_Name, S.Store_Name
FROM STAFF E, STORE S
WHERE E.Store_ID = S.Store_ID;
```

`E` 和 `S` 是别名，省得每次写全名。两张表里都有 Store_ID，一定要写清楚是谁的。

另一种写法意思一样：

```sql
SELECT E.Staff_Name, S.Store_Name
FROM STAFF E INNER JOIN STORE S ON E.Store_ID = S.Store_ID;
```

## 再加普通条件，用 AND 接

“列出在 Central 上班的员工”：

```sql
SELECT E.Staff_Name
FROM STAFF E, STORE S
WHERE E.Store_ID = S.Store_ID
  AND S.District = 'Central';
```

结果：Cara、Dan。

## 三张表：连接条件 = 表数 − 1

“每笔销售：店名、饮品名、杯数”：

```sql
SELECT S.Store_Name, D.Drink_Name, A.Qty
FROM SALE A, STORE S, DRINK D
WHERE A.Store_ID = S.Store_ID
  AND A.Drink_ID = D.Drink_ID;
```

三张表两个条件。少一个，行数就会突然变多很多。

> [!IMPORTANT]
> 怎么知道连哪几张表：把要**显示**的栏和**条件**里的栏都找出来，看各在哪张表；如果两张表没有共同的栏，中间那张也要写进来。

## LEFT JOIN：左边的一个都不丢

普通连接只留配得上的行。S4（Station Cafe）没有员工，普通连接里它就消失了。

```sql
SELECT S.Store_Name, E.Staff_Name
FROM STORE S LEFT OUTER JOIN STAFF E ON S.Store_ID = E.Store_ID;
```

结果里 Station Cafe 还在，员工那格是 NULL。行数 = 配上的对数（6）+ 左表里没配上的行（1）= 7。
