# ER 图变成关系表：主键、外键和八条规则
<!-- topic: rel-keys, rel-map | min: 55 -->

## 什么样的表才叫“关系”

数据库里的**关系**（relation）就是一张守规矩的表：表名不重复；每格只放一个值；没有两行完全一样；栏名不重复；行和栏的先后没有意义。

| Cust_ID | Name | Phone |
|---|---|---|
| C1 | Amy | 9123, 6555 |

这张**不算**关系：一格里放了两个电话。

## 主键和外键

- **主键** primary key（PK）：用来认出一行，不能空、不能重复。手写时画**实线下划线**。
- **外键** foreign key（FK）：放着别的表的主键，用来连过去。手写时画**虚线下划线**，再画箭头指向那张表的主键。

```
STORE (Store_ID, Store_Name, District)
STAFF (Staff_ID, Staff_Name, Salary, Store_ID)      Store_ID → STORE
```

**三条完整性规则**

| 规则 | 意思 | 违反的例子 |
|---|---|---|
| domain 域完整性 | 每格的值要在允许的范围里 | Salary 填了 “很多” |
| entity 实体完整性 | 主键不能空 | 一个员工没有 Staff_ID |
| referential 参照完整性 | 外键要么空，要么能在那边找到 | Store_ID 写 S9，可是没有 S9 这家店 |

要删一家还有员工的店时，三种处理：不许删（restrict）、连员工一起删（cascade）、把员工的 Store_ID 清空（set null）。

## 八条转换规则

| ER 图里有什么 | 变成什么 |
|---|---|
| 1. 普通实体 | 一张表；复合属性拆成几栏；派生属性不放 |
| 2. 多值属性 `{Phone}` | **新表**，主键 = 原主键 + 这个属性 |
| 3. 弱实体 | 新表，主键 = 主人的主键 + 部分标识符 |
| 4. 一对多 | 在“多”的那边加外键 |
| 5. 多对多 | **新表**，主键 = 两边的主键合起来，关系属性放进来 |
| 6. 一对一 | 外键放在“可有可无”的那一边，这样不会有很多空格 |
| 7. 一元 1:M | 自己表里加一个外键指回自己，例如 Manager_ID |
| 8. 超类子类 | 超类一张，每个子类一张；子类主键 = 超类主键，同时是外键 |

## 走一遍

![健身中心](../img/q-gym.svg)

```
MEMBER       (Member_ID, Name, Member_Type)
MEMBER_PHONE (Member_ID, Phone)                 规则 2，两栏合起来当主键；Member_ID → MEMBER
GOLD         (Member_ID, Locker_No)             规则 8；Member_ID → MEMBER
STUDENT      (Member_ID, School)                规则 8；Member_ID → MEMBER
COACH        (Coach_ID, Coach_Name)
CLASS        (Class_ID, Class_Name, Start_Time, Coach_ID)    规则 4；Coach_ID → COACH
ENROL        (Member_ID, Class_ID, Enrol_Date)  规则 5；Member_ID → MEMBER，Class_ID → CLASS
```

> [!WARNING]
> 多值属性新表的主键最容易写错。如果 MEMBER_PHONE 只用 Member_ID 当主键，Ada 就只能存一个电话，等于没拆。

> [!TIP]
> 做题顺序：先把每个方框抄成一张表 → 再处理花括号 → 再一条线一条线处理 → 最后标主键外键。这样不会漏。
