<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 2：手作展 · 培训中心 · 外卖平台

结构和模考 1 一样。模考 1 错过的地方，这次重点看有没有改掉。

- 时间：120 分钟
- 满分：100 分
- 规则：闭卷，写在纸上；四大题全部要答，每题约 30 分钟。题目里的机构和数据都是编的。

<a id="m2-1a"></a>

### m2-1a　Q1(a) 三件麻烦事

`简答` `5 分` `难度 ★★` `db-basics`

Each department of a sports club keeps its own member file. (i) A member moved house; the magazine still goes to the old address. (ii) The finance program stopped working when the phone field was made longer. (iii) The manager cannot find members who both swim and play tennis. For each problem, name the weakness of separate files and explain how a database solves it. (5 marks)

<details><summary>中文翻译</summary>

体育会每个部门自己存一份会员文件。(i) 有会员搬了家，杂志还寄到旧地址；(ii) 电话栏加长以后，财务程序就不能用了；(iii) 经理找不出既游泳又打网球的会员。每个问题说出分散文件的哪个弱点，数据库怎样解决。

</details>

<details><summary>参考答案</summary>

(i) Uncontrolled redundancy leads to inconsistent data. A database stores the address once, so every department sees the new one.
(ii) Program-data dependence: the program contains the file format. In a database the DBMS describes the data, so programs do not depend on the length of a field.
(iii) Limited data sharing: the files are separate. In one database, a query can combine the swimming and tennis records of the same member.

</details>

<details><summary>得分点</summary>

- 1.5 分｜(i) 重复造成不一致；只存一份
- 2 分｜(ii) 程序依赖文件格式；由 DBMS 描述数据
- 1.5 分｜(iii) 不能共享；一条查询就能合起来

</details>

<a id="m2-1b"></a>

### m2-1b　Q1(b) 中午变慢的订票系统

`简答` `5 分` `难度 ★★` `multi-db`

An airline sells tickets through a booking database. At noon, an analyst runs a query over five years of sales, and customers complain that booking becomes slow. (a) What second database would you suggest? Give two ways in which it differs from the booking database. (3 marks) (b) The Tokyo office also wants its own copy of the timetable. Give one benefit and one cost. (2 marks)

<details><summary>中文翻译</summary>

航空公司用订票数据库卖票。中午分析师查了五年的销售，客人抱怨订票变慢。(a) 你建议加一个什么数据库？写出它和订票数据库的两个不同。(b) 东京办事处也想要一份自己的时刻表，写一个好处、一个代价。

</details>

<details><summary>参考答案</summary>

(a) A data warehouse. The booking database holds current data and handles many small updates; the warehouse holds years of history and answers a few large queries. Moving the analysis there keeps booking fast.
(b) Benefit: the Tokyo office reads the timetable faster, even if the connection to head office is down. Cost: when a flight time changes, the copy must be updated too, or the two will disagree.

</details>

<details><summary>得分点</summary>

- 1 分｜(a) 数据仓库
- 2 分｜(a) 两个不同：现在 / 历史，小更新 / 大查询，各 1 分
- 1 分｜(b) 好处：近、快、断线也能用
- 1 分｜(b) 代价：要同步，可能不一致

</details>

<a id="m2-1c"></a>

### m2-1c　Q1(c) 给实习生看什么

`简答` `5 分` `难度 ★★` `sql-view`

A trainee needs the names and stores of the staff in table STAFF(Staff_ID, Staff_Name, Job_Title, Salary, Store_ID), but must not see salaries. Explain how a view solves this, and write the statement that creates it. (5 marks)

<details><summary>中文翻译</summary>

实习生要看 STAFF 表里员工的姓名和门店，但不能看工资。说明视图怎样解决，并写出建视图的语句。

</details>

<details><summary>参考答案</summary>

A view is a virtual table defined by a SELECT statement. It hides the Salary column. The trainee is granted access to the view, not to the base table.
```
CREATE VIEW STAFF_PUBLIC AS
SELECT Staff_ID, Staff_Name, Store_ID FROM STAFF;
```

</details>

<details><summary>得分点</summary>

- 1 分｜视图是虚拟表
- 1 分｜藏掉 Salary 栏
- 1 分｜只给视图权限，不给基表
- 2 分｜语句正确，没有 Salary

</details>

<a id="m2-1d"></a>

### m2-1d　Q1(d) 索引

`简答` `5 分` `难度 ★★` `index`

Consider CUSTOMER(Cust_No, Cust_Name, District) and ORDERS(Order_No, Cust_No, Rest_No, Amount, Order_Date), and the query:
SELECT C.Cust_Name, O.Amount FROM CUSTOMER C, ORDERS O WHERE C.Cust_No = O.Cust_No AND O.Order_Date = '2026-12-12' ORDER BY O.Amount;
On which columns should indexes be created? Give reasons. (5 marks)

<details><summary>中文翻译</summary>

应该在哪些栏建索引？说明理由。

</details>

<details><summary>参考答案</summary>

Index: a separate table showing where rows are. CUSTOMER.Cust_No: primary key / join. ORDERS.Cust_No: foreign key used in the join. ORDERS.Order_Date: compared with a value in WHERE. ORDERS.Amount: ORDER BY.

</details>

<details><summary>得分点</summary>

- 1 分｜索引是什么
- 1 分｜CUSTOMER.Cust_No
- 1 分｜ORDERS.Cust_No
- 1 分｜Order_Date
- 1 分｜Amount

</details>

<a id="m2-1e"></a>

### m2-1e　Q1(e) 依赖和范式

`简答` `5 分` `难度 ★★` `norm-3nf`

Define partial dependency and transitive dependency, and state the conditions for 1NF, 2NF and 3NF. (5 marks)

<details><summary>中文翻译</summary>

给出部分依赖和传递依赖的定义，并说明 1NF、2NF、3NF 的条件。

</details>

<details><summary>参考答案</summary>

见背诵卡“两种坏依赖 + 三个范式”，五行照写。

</details>

<details><summary>得分点</summary>

- 1 分｜部分依赖：由复合主键的一部分决定
- 1 分｜传递依赖：由另一个非主键栏决定
- 1 分｜1NF：每格一个值
- 1 分｜2NF：没有部分依赖
- 1 分｜3NF：没有传递依赖

</details>

<a id="m2-2a"></a>

### m2-2a　Q2(a) 列出实体和关系

`简答` `10 分` `难度 ★★★` `er-draw`

**MakerFest** runs craft fairs. A fair has a name, a year and a venue, and is divided into one or more zones. Each zone is looked after by one maker; a maker may look after several zones. Every maker belongs to one guild and has a name, an e-mail address and several skills. Makers enter exhibits in a zone. An exhibit has a title, an entry date and a status, and is either an installation (floor area) or a live demo (duration). An exhibit is made by one or more makers, and the order of the names on the label matters; one of them is the contact person. Each exhibit is rated by several makers; each rating has a score, comments and a date. An accepted exhibit is shown in one session, which has a time slot and a hall; a session contains several exhibits.
(a) List all the entities and relationships. (10 marks)

<details><summary>中文翻译</summary>

MakerFest 举办手作展。展会有名称、年份、地点，分成一个或多个展区。每个展区由一位手作人负责，一位手作人可以负责几个展区。每位手作人属于一个工会，有姓名、电邮、若干技能。手作人把展品报进某个展区。展品有标题、报名日期、状态，要么是装置（占地面积），要么是现场示范（时长）。一件展品由一位或多位手作人做，标签上名字的次序有意义，其中一位是联络人。每件展品由几位手作人评分，每份评分有分数、意见、日期。被接受的展品在一个场次展出，场次有时段和展厅，一个场次有几件展品。

</details>

<details><summary>提示 1：用什么</summary>

手作人身兼四职：展区负责人、制作人、联络人、评分人。每一种都是一条线。

</details>

<details><summary>参考答案</summary>

```
Entities: FAIR, ZONE, MAKER, GUILD, RATING, SESSION,
          EXHIBIT (supertype) with INSTALLATION and LIVE DEMO as subtypes
Relationships:
FAIR - Has - ZONE (1:M)
MAKER - Looks After - ZONE (1:M)
MAKER - Belongs To - GUILD (M:1)
EXHIBIT - Entered In - ZONE (M:1)
MAKER - Makes - EXHIBIT (M:N, Name Order)
MAKER - Is Contact For - EXHIBIT (1:M)
MAKER - Gives - RATING (1:M)
EXHIBIT - Has - RATING (1:M)
EXHIBIT - Shown In - SESSION (M:1, optional for exhibit)
```

</details>

<details><summary>得分点</summary>

- 3 分｜实体齐全
- 2 分｜制作人两条线：Makes M:N（带次序）、联络人 1:M
- 2 分｜评分是实体，连两边
- 1.5 分｜Has、Looks After、Belongs To、Entered In
- 1.5 分｜Shown In，展品那边可选；或写明假设

</details>

<a id="m2-2b"></a>

### m2-2b　Q2(b) 画 EER 图

`画图` `15 分` `难度 ★★★` `er-draw`

(b) Draw an EER diagram for MakerFest. Include meaningful attributes. (15 marks)

<details><summary>中文翻译</summary>

(b) 为 MakerFest 画 EER 图，写出有意义的属性。

</details>

<details><summary>参考答案</summary>

![参考答案](img/mock2-er.svg)

</details>

<details><summary>得分点</summary>

- 3 分｜超类 EXHIBIT：d + 双线 + 判别属性
- 3 分｜每条线两头符号齐全
- 3 分｜{Skill} 多值；Name Order 在关系上；评分三个属性
- 2 分｜RATING 连手作人和展品
- 2 分｜Makes、Is Contact For、Looks After 三条线分开
- 2 分｜每条线都有动词

</details>

<a id="m2-3a"></a>

### m2-3a　Q3(a) 转成关系模式

`简答` `10 分` `难度 ★★★` `rel-map`

The EER diagram below is for a training centre. (a) Convert it into a relational schema with primary and foreign keys. (10 marks)

![题目给的图](img/mock2-q3.svg)

<details><summary>中文翻译</summary>

下图是一家培训中心。(a) 转成关系模式，标出主键和外键。

</details>

<details><summary>参考答案</summary>

```
TRAINER       (Trainer_ID, Trainer_Name, Email)                      PK: Trainer_ID
COURSE        (Course_Code, Title, Fee, Room_No, Room_Capacity, Trainer_ID)   PK: Course_Code；FK: Trainer_ID → TRAINER
LEARNER       (Learner_ID, Learner_Name, Learner_Type)               PK: Learner_ID
LEARNER_PHONE (Learner_ID, Phone)                                    PK: Learner_ID + Phone；FK: Learner_ID → LEARNER
STUDENT       (Learner_ID, School)                                   PK: Learner_ID；FK: Learner_ID → LEARNER
CORPORATE     (Learner_ID, Company)                                  PK: Learner_ID；FK: Learner_ID → LEARNER
ENROLMENT     (Learner_ID, Course_Code, Grade)                       PK: Learner_ID + Course_Code；FK 各指一边
```

</details>

<details><summary>得分点</summary>

- 2 分｜三张基本表和主键
- 1.5 分｜COURSE 里的 Trainer_ID
- 1.5 分｜LEARNER_PHONE 主键两栏
- 2 分｜两张子类表
- 2 分｜ENROLMENT 主键两栏，Grade 在里面
- 1 分｜记号清楚

</details>

<a id="m2-3b"></a>

### m2-3b　Q3(b) 函数依赖

`简答` `7 分` `难度 ★★★` `norm-fd`

(b) Write down all the functional dependencies. (7 marks)

<details><summary>中文翻译</summary>

(b) 写出所有函数依赖。

</details>

<details><summary>参考答案</summary>

```
Trainer_ID → Trainer_Name, Email
Course_Code → Title, Fee, Room_No, Room_Capacity, Trainer_ID
Room_No → Room_Capacity                 （传递依赖）
Learner_ID → Learner_Name, Learner_Type
Learner_ID → School
Learner_ID → Company
Learner_ID, Course_Code → Grade
```

</details>

<details><summary>得分点</summary>

- 2 分｜Trainer_ID、Learner_ID 两条
- 1 分｜Course_Code → 其他栏
- 2 分｜Room_No → Room_Capacity
- 1 分｜两张子类表
- 1 分｜Learner_ID, Course_Code → Grade

</details>

<a id="m2-3c"></a>

### m2-3c　Q3(c) 3NF

`简答` `8 分` `难度 ★★★` `norm-3nf`

(c) Design relations that are all in 3NF. (8 marks)

<details><summary>中文翻译</summary>

(c) 设计全部满足 3NF 的关系。

</details>

<details><summary>参考答案</summary>

COURSE is not in 3NF, because Course_Code → Room_No → Room_Capacity is a transitive dependency. Split it:
```
ROOM   (Room_No, Room_Capacity)                     PK: Room_No
COURSE (Course_Code, Title, Fee, Room_No, Trainer_ID)   PK: Course_Code；FK: Room_No → ROOM, Trainer_ID → TRAINER
```
Rewrite the other relations unchanged: TRAINER, LEARNER, LEARNER_PHONE, STUDENT, CORPORATE, ENROLMENT.

</details>

<details><summary>得分点</summary>

- 3 分｜指出 COURSE 不是 3NF，写出依赖链
- 3 分｜拆出 ROOM，COURSE 留外键
- 2 分｜其余的表重写一遍

</details>

<a id="m2-4a"></a>

### m2-4a　Q4(a) 金额最高的订单

`手写 SQL` `4 分` `难度 ★★` `sql-sub`

Show the order number and amount of the order with the highest amount. (4 marks)

数据表见 [databases.md](databases.md#food)。

<details><summary>中文翻译</summary>

显示金额最高的订单编号和金额。

</details>

<details><summary>提示 1：用什么</summary>

括号里先算出 MAX(Amount)。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Order_No, Amount
FROM ORDERS
WHERE Amount = (SELECT MAX(Amount) FROM ORDERS);
```

运行结果：

| Order_No | Amount |
|---|---|
| O5 | 310 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT 两栏
- 1 分｜WHERE Amount =
- 2 分｜子查询 MAX(Amount)

</details>

<a id="m2-4b"></a>

### m2-4b　Q4(b) 大额订单

`手写 SQL` `5 分` `难度 ★★★` `sql-join`

List the order number, customer name, restaurant name and amount of all orders over 150, from the highest to the lowest. (5 marks)

数据表见 [databases.md](databases.md#food)。

<details><summary>中文翻译</summary>

列出金额超过 150 的订单：订单编号、客户名、餐厅名、金额，从高到低。

</details>

<details><summary>参考答案</summary>

```sql
SELECT O.Order_No, C.Cust_Name, R.Rest_Name, O.Amount
FROM ORDERS O, CUSTOMER C, RESTAURANT R
WHERE O.Cust_No = C.Cust_No
  AND O.Rest_No = R.Rest_No
  AND O.Amount > 150
ORDER BY O.Amount DESC;
```

运行结果：

| Order_No | Cust_Name | Rest_Name | Amount |
|---|---|---|---|
| O5 | Ben Lee | Sushi Go | 310 |
| O3 | Amy Chan | Pasta Bar | 260 |
| O4 | Carol Ng | Sushi Go | 180 |

</details>

<details><summary>得分点</summary>

- 1 分｜四栏、三张表
- 2 分｜两个连接条件
- 1 分｜Amount > 150
- 1 分｜ORDER BY … DESC

</details>

<a id="m2-4c"></a>

### m2-4c　Q4(c) 那天没下单的客户

`手写 SQL` `5 分` `难度 ★★★` `sql-sub`

List the names of the customers who placed no order on 2026-12-12. (5 marks)

数据表见 [databases.md](databases.md#food)。

<details><summary>中文翻译</summary>

列出 2026-12-12 没有下单的客户姓名。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Cust_Name
FROM CUSTOMER
WHERE Cust_No NOT IN
  (SELECT Cust_No FROM ORDERS WHERE Order_Date = '2026-12-12');
```

运行结果：

| Cust_Name |
|---|
| David Ho |
| Eva Lam |

</details>

<details><summary>得分点</summary>

- 1.5 分｜外层只查 CUSTOMER
- 1.5 分｜NOT IN
- 2 分｜日期条件在括号里

</details>

<a id="m2-4d"></a>

### m2-4d　Q4(d) 下单超过一次的客户

`手写 SQL` `5 分` `难度 ★★★` `sql-agg`

For each customer who placed more than one order, show the customer name and the number of orders. (5 marks)

数据表见 [databases.md](databases.md#food)。

<details><summary>中文翻译</summary>

下单超过一次的客户：姓名和订单数。

</details>

<details><summary>参考答案</summary>

```sql
SELECT C.Cust_Name, COUNT(*)
FROM CUSTOMER C, ORDERS O
WHERE C.Cust_No = O.Cust_No
GROUP BY C.Cust_Name
HAVING COUNT(*) > 1;
```

运行结果：

| Cust_Name | COUNT(*) |
|---|---|
| Amy Chan | 3 |
| Ben Lee | 2 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT 姓名和 COUNT(*)
- 1 分｜连接条件
- 1.5 分｜GROUP BY
- 1.5 分｜HAVING COUNT(*) > 1

</details>

<a id="m2-4e"></a>

### m2-4e　Q4(e) 小额订单视图

`手写 SQL` `6 分` `难度 ★★★` `sql-view`

Create a view SMALL_ORDER that shows the order number, customer name and amount of all orders below 100. (6 marks)

数据表见 [databases.md](databases.md#food)。

<details><summary>中文翻译</summary>

建视图 SMALL_ORDER，显示金额低于 100 的订单：编号、客户名、金额。

</details>

<details><summary>参考答案</summary>

```sql
CREATE VIEW SMALL_ORDER AS
SELECT O.Order_No, C.Cust_Name, O.Amount
FROM ORDERS O, CUSTOMER C
WHERE O.Cust_No = C.Cust_No
  AND O.Amount < 100;
```

运行结果：

| Order_No | Cust_Name | Amount |
|---|---|---|
| O2 | Ben Lee | 95 |
| O6 | David Ho | 75 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜CREATE VIEW … AS
- 2.5 分｜三栏、两张表、连接条件
- 2 分｜Amount < 100

</details>

