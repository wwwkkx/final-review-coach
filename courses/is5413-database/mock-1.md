<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 1：电影基金 · 网上书店 · 陶艺工作室

四大题各 25 分。先通读一遍，再从最有把握的一题开始。

- 时间：120 分钟
- 满分：100 分
- 规则：闭卷，写在纸上；四大题全部要答，每题约 30 分钟。题目里的机构和数据都是编的。

<a id="m1-1a"></a>

### m1-1a　Q1(a) 该不该多存一栏

`简答` `5 分` `难度 ★★` `denorm`

A courier company's tracking page joins PARCEL with BRANCH on every request, only to show the branch name. A manager wants to copy Branch_Name into PARCEL. Branch names change about once a year. (a) Name this technique, and say which normal form PARCEL will break. (2 marks) (b) Do you agree with the manager? Give one reason for, one risk, and one way to control the risk. (3 marks)

<details><summary>中文翻译</summary>

快递公司的查件页面，每次都要把 PARCEL 和 BRANCH 连起来，只为了显示分店名。经理想把 Branch_Name 抄进 PARCEL。分店名一年左右改一次。(a) 这种做法叫什么，PARCEL 会违反第几范式？(b) 你同意吗？写一个理由、一个风险、一个控制风险的办法。

</details>

<details><summary>参考答案</summary>

(a) Denormalization. PARCEL breaks 3NF, because Parcel_No → Branch_ID → Branch_Name is a transitive dependency.
(b) I agree. The page is read all the time and branch names rarely change, so avoiding the join makes it faster. The risk is inconsistency: after a change, some parcels may still show the old name. To control it, update BRANCH and all copies in PARCEL in one transaction, or refresh the copies every night.

</details>

<details><summary>得分点</summary>

- 1 分｜(a) denormalization
- 1 分｜(a) 3NF，传递依赖
- 1 分｜(b) 理由：读得多、改得少，不用连表
- 1 分｜(b) 风险：不一致（或多占空间）
- 1 分｜(b) 控制的办法合理

</details>

<a id="m1-1b"></a>

### m1-1b　Q1(b) 诊所搬上云

`简答` `5 分` `难度 ★★` `arch-cloud`

A clinic's booking system has a phone app, an application server with the booking rules and a database server in the clinic's back room. The clinic has no technical staff except one programmer who maintains the booking rules. (a) Which layer does each of the three parts belong to? (1.5 marks) (b) Which cloud service model fits the clinic best, and why not the other two? (3.5 marks)

<details><summary>中文翻译</summary>

诊所的预约系统有手机 App、放预约规则的应用服务器、后面房间里的数据库服务器。除了一位维护预约规则的程序员，没有别的技术人员。(a) 三个部分各属于哪一层？(b) 哪种云服务最适合，为什么不是另外两种？

</details>

<details><summary>参考答案</summary>

(a) The phone app is the presentation layer, the application server is the processing layer, and the database server is the storage layer.
(b) PaaS fits best. The provider runs the machines, the operating system and the database platform, and the programmer only looks after the booking code. With IaaS, the clinic would still have to install and update the operating system and the DBMS, but it has nobody to do so. With SaaS, it would use a ready-made booking product and might lose its own booking rules.

</details>

<details><summary>得分点</summary>

- 1.5 分｜(a) 三层各 0.5
- 1.5 分｜(b) PaaS：供应商管机器和平台，自己只管程序
- 1 分｜(b) 不选 IaaS：还要自己装系统和 DBMS
- 1 分｜(b) 不选 SaaS：用现成产品，规则未必能保留

</details>

<a id="m1-1c"></a>

### m1-1c　Q1(c) 索引不是越多越好

`简答` `5 分` `难度 ★★` `index`

Consider SENSOR_READING(Reading_ID, Sensor_ID, Read_Time, Value) and SENSOR(Sensor_ID, Street). 5,000 new readings arrive every second. The most common query is:
SELECT S.Street, R.Value FROM SENSOR S, SENSOR_READING R WHERE S.Sensor_ID = R.Sensor_ID AND R.Read_Time > '2027-01-15 08:00';
(a) Name two columns, besides the primary keys, that deserve an index, with a reason for each. (3 marks) (b) A colleague wants an index on Value as well. Explain why you disagree. (2 marks)

<details><summary>中文翻译</summary>

每秒有 5,000 条新读数进来。上面是最常用的查询。(a) 除了主键，写出两栏该建索引的，各说理由。(b) 同事想在 Value 上也建一个，说明为什么不同意。

</details>

<details><summary>参考答案</summary>

(a) SENSOR_READING.Sensor_ID, a foreign key used in the join; SENSOR_READING.Read_Time, compared with a value in WHERE. An index lets the DBMS find these rows without reading the whole table.
(b) Value is not used in WHERE, the join or ORDER BY, so the index would not help this query. Every new reading would also have to update the index, which slows down 5,000 inserts a second and takes storage.

</details>

<details><summary>得分点</summary>

- 1.5 分｜(a) Sensor_ID：连接用的外键
- 1.5 分｜(a) Read_Time：WHERE 里比较
- 1 分｜(b) Value 没有用来找、连、排
- 1 分｜(b) 每次新增都要改索引，变慢、占空间

</details>

<a id="m1-1d"></a>

### m1-1d　Q1(d) 三种 RAG

`简答` `5 分` `难度 ★★` `rag`

Explain RAG, Graph RAG and Hybrid RAG. (5 marks)

<details><summary>中文翻译</summary>

解释 RAG、Graph RAG、Hybrid RAG。

</details>

<details><summary>参考答案</summary>

RAG retrieves related passages first (chunks turned into vectors, kept in a vector database), then the LLM answers from them, which reduces hallucination; it may miss facts spread over several documents. Graph RAG stores things and relationships in a knowledge graph and follows the links; it may lose detail. Hybrid RAG uses vector search and graph search together.

</details>

<details><summary>得分点</summary>

- 1.5 分｜RAG：先检索再生成 + 向量数据库
- 1 分｜减少幻觉；会漏跨文件的联系
- 1 分｜Graph RAG：知识图谱，顺着关系
- 0.5 分｜Graph RAG 会丢细节
- 1 分｜Hybrid：两种一起

</details>

<a id="m1-1e"></a>

### m1-1e　Q1(e) 视图，哪几句错了

`简答` `5 分` `难度 ★★` `sql-view`

Read these statements about views. Two are correct and three are wrong. Say which are wrong and correct them. (5 marks)

<details><summary>中文翻译</summary>

关于视图有五句话，两句对，三句错。指出错的并改正。

</details>

> [!NOTE]
> 1. A view keeps its own copy of the rows.
> 2. When a row of the base table changes, the view shows the new value the next time it is queried.
> 3. A user who may read a view may automatically read the base table.
> 4. A view can hide both columns and rows.
> 5. To combine two tables in a view, you must first store the result in a new table.

<details><summary>参考答案</summary>

Statements 1, 3 and 5 are wrong.
1. A view stores only its SELECT statement, not the rows. The data stay in the base tables.
3. Access is granted separately. A user can have access to the view but not to the base table, and this is how a view protects data.
5. A view can join tables directly in its SELECT statement; no new table is needed.

</details>

<details><summary>得分点</summary>

- 1 分｜找出 1、3、5（多指或漏指扣 0.5）
- 1.5 分｜第 1 句改正：只存 SELECT，不存数据
- 1.5 分｜第 3 句改正：权限分开给
- 1 分｜第 5 句改正：视图里直接连表

</details>

<a id="m1-2a"></a>

### m1-2a　Q2(a) 列出实体和关系

`简答` `10 分` `难度 ★★★` `er-draw`

**ReelFund** is an online platform on which film funds support young directors. Each fund announces several calls; a call has a name, a total budget and a deadline. Directors, each working for one studio, submit pitches to a call. A pitch has a title, a submission date, a requested amount and a status. Each pitch is led by one lead director and may have several co-directors; a director can lead some pitches and co-direct others. The fund invites directors to judge pitches. For each judgement, ReelFund keeps a score, comments and a date; a pitch receives several judgements. A selected pitch becomes a production, with a funded amount, a start date and an end date. Productions lead to releases. Every release is either a film (length, language) or an exhibition (venue, number of visitors), and has a title and a year. A release may be supported by more than one production.
(a) List all the entities and relationships. (10 marks)

<details><summary>中文翻译</summary>

ReelFund 是电影基金扶持年轻导演的平台。每个基金公布几次征集，征集有名称、总预算、截止日期。导演各属于一间工作室，向某次征集提交企划。企划有标题、提交日期、申请金额、状态。每份企划有一位主导演，也可以有几位联合导演；同一位导演可以主导一些、参与另一些。基金邀请导演评审企划，每份评审有分数、意见、日期；一份企划收到好几份评审。选中的企划变成一个制作项目，有资助金额、开始和结束日期。制作项目推出作品，每件作品要么是影片（片长、语言），要么是展览（地点、参观人数），都有标题和年份。一件作品可以由几个制作项目支持。

</details>

<details><summary>提示 1：用什么</summary>

圈名词。主导演和联合导演是两件事 → 两条线。评审有自己的资料 → 实体。

</details>

<details><summary>参考答案</summary>

```
Entities: FUND, CALL, STUDIO, DIRECTOR, PITCH, JUDGEMENT, PRODUCTION,
          RELEASE (supertype) with FILM and EXHIBITION as subtypes
Relationships:
FUND - Announces - CALL (1:M)
PITCH - Submitted To - CALL (M:1)
DIRECTOR - Works For - STUDIO (M:1)
DIRECTOR - Leads - PITCH (1:M)
DIRECTOR - Co-directs - PITCH (M:N)
DIRECTOR - Writes - JUDGEMENT (1:M)
PITCH - Has - JUDGEMENT (1:M)
PITCH - Becomes - PRODUCTION (1:1, production optional)
PRODUCTION - Leads To - RELEASE (M:N)
```

</details>

<details><summary>得分点</summary>

- 3 分｜实体齐全（基金、征集、工作室、导演、企划、评审、制作、作品 + 两个子类）
- 2 分｜主导演和联合导演分成两条：1:M 和 M:N
- 2 分｜评审是实体，连导演和企划
- 1.5 分｜Announces、Submitted To、Works For
- 1.5 分｜Becomes 1:1；Leads To M:N（may be supported by more than one production）

</details>

<a id="m1-2b"></a>

### m1-2b　Q2(b) 画 EER 图

`画图` `15 分` `难度 ★★★` `er-draw`

(b) Draw an EER diagram for ReelFund. Include meaningful attributes for each entity. (15 marks)

<details><summary>中文翻译</summary>

(b) 为 ReelFund 画 EER 图，每个实体写出有意义的属性。

</details>

<details><summary>提示 1：用什么</summary>

Every release is either … or … → 双线 + d。选中的才变成制作项目 → 那头最少是 0。

</details>

<details><summary>参考答案</summary>

![参考答案](img/mock1-er.svg)

</details>

<details><summary>得分点</summary>

- 3 分｜超类 RELEASE：d + 双线 + 判别属性和取值
- 3 分｜每条线两头的符号齐全，和 (a) 一致
- 3 分｜属性有意义，标识符有下划线
- 2 分｜JUDGEMENT 画成实体，连两边
- 2 分｜Becomes 的 PRODUCTION 端是零或一；Leads 和 Co-directs 是两条线
- 2 分｜每条线都有动词

</details>

<a id="m1-3a"></a>

### m1-3a　Q3(a) 转成关系模式

`简答` `10 分` `难度 ★★★` `rel-map`

The EER diagram below is for an online bookstore. (a) Convert it into a relational schema. Identify primary keys and foreign keys. (10 marks)

![题目给的图](img/mock1-q3.svg)

<details><summary>中文翻译</summary>

下图是一家网上书店。(a) 转成关系模式，标出主键和外键。

</details>

<details><summary>参考答案</summary>

```
CUSTOMER     (Cust_ID, Cust_Name, Email)                    PK: Cust_ID
CUST_PHONE   (Cust_ID, Phone)                               PK: Cust_ID + Phone；FK: Cust_ID → CUSTOMER
ORDER        (Order_ID, Order_Date, Cust_ID)                PK: Order_ID；FK: Cust_ID → CUSTOMER
BOOK         (ISBN, Title, Price, Publisher_Name, Publisher_Phone, Book_Type)   PK: ISBN
EBOOK        (ISBN, File_Size)                              PK: ISBN；FK: ISBN → BOOK
PRINTED_BOOK (ISBN, Weight, Stock_Qty)                      PK: ISBN；FK: ISBN → BOOK
ORDER_LINE   (Order_ID, ISBN, Quantity)                     PK: Order_ID + ISBN；FK: Order_ID → ORDER, ISBN → BOOK
```

</details>

<details><summary>得分点</summary>

- 2 分｜CUSTOMER、ORDER、BOOK 三张表和主键
- 1.5 分｜ORDER 里的外键 Cust_ID
- 1.5 分｜CUST_PHONE 主键是两栏
- 2 分｜EBOOK、PRINTED_BOOK 主键 = ISBN，同时是外键
- 2 分｜ORDER_LINE 主键两栏，Quantity 在里面
- 1 分｜主外键记号清楚

</details>

<a id="m1-3b"></a>

### m1-3b　Q3(b) 函数依赖

`简答` `7 分` `难度 ★★★` `norm-fd`

(b) Write down all the functional dependencies. (7 marks)

<details><summary>中文翻译</summary>

(b) 写出所有函数依赖。

</details>

<details><summary>提示 1：用什么</summary>

每张表主键 → 其他栏，再查非主键里谁决定谁。

</details>

<details><summary>参考答案</summary>

```
Cust_ID → Cust_Name, Email
Order_ID → Order_Date, Cust_ID
ISBN → Title, Price, Publisher_Name, Publisher_Phone, Book_Type
Publisher_Name → Publisher_Phone          （传递依赖）
ISBN → File_Size
ISBN → Weight, Stock_Qty
Order_ID, ISBN → Quantity
```
CUST_PHONE 两栏都是主键，没有别的依赖。

</details>

<details><summary>得分点</summary>

- 2 分｜Cust_ID、Order_ID 两条
- 1 分｜ISBN → BOOK 的其他栏
- 2 分｜找到 Publisher_Name → Publisher_Phone
- 1 分｜两张子类表
- 1 分｜Order_ID, ISBN → Quantity

</details>

<a id="m1-3c"></a>

### m1-3c　Q3(c) 3NF

`简答` `8 分` `难度 ★★★` `norm-3nf`

(c) Design relations that are all in 3NF, and mark their primary and foreign keys. (8 marks)

<details><summary>中文翻译</summary>

(c) 设计全部满足 3NF 的关系，标出主键和外键。

</details>

<details><summary>参考答案</summary>

BOOK is not in 3NF, because ISBN → Publisher_Name → Publisher_Phone is a transitive dependency. Split it:
```
PUBLISHER    (Publisher_Name, Publisher_Phone)              PK: Publisher_Name
BOOK         (ISBN, Title, Price, Publisher_Name, Book_Type) PK: ISBN；FK: Publisher_Name → PUBLISHER
```
The other relations are already in 3NF（照样重写）: CUSTOMER, CUST_PHONE, ORDER, EBOOK, PRINTED_BOOK, ORDER_LINE.

</details>

<details><summary>得分点</summary>

- 3 分｜指出 BOOK 不是 3NF，并写出依赖链
- 3 分｜拆出 PUBLISHER，BOOK 留下外键
- 2 分｜其余的表重写一遍，主外键标对

</details>

<a id="m1-4a"></a>

### m1-4a　Q4(a) 所有城市

`手写 SQL` `4 分` `难度 ★★` `sql-view`

List all the cities that appear either as a studio city or as a learner's home city. (4 marks)

数据表见 [databases.md](databases.md#clay)。

<details><summary>中文翻译</summary>

列出出现在工作室城市或学员居住城市里的所有城市。

</details>

<details><summary>参考答案</summary>

```sql
SELECT City FROM STUDIO
UNION
SELECT Home_City FROM LEARNER;
```

运行结果：

| City |
|---|
| Hong Kong |
| Macau |
| Shanghai |
| Taipei |

</details>

<details><summary>得分点</summary>

- 1 分｜工作室城市
- 1 分｜学员城市
- 2 分｜UNION

</details>

<a id="m1-4b"></a>

### m1-4b　Q4(b) 每间工作室开几个班

`手写 SQL` `5 分` `难度 ★★` `sql-agg`

For each studio, show the studio name and the number of workshops. (5 marks)

数据表见 [databases.md](databases.md#clay)。

<details><summary>中文翻译</summary>

每间工作室的名称和开了几个班。

</details>

<details><summary>参考答案</summary>

```sql
SELECT S.Studio_Name, COUNT(*)
FROM STUDIO S, WORKSHOP W
WHERE S.Studio_ID = W.Studio_ID
GROUP BY S.Studio_Name;
```

运行结果：

| Studio_Name | COUNT(*) |
|---|---|
| Blue Kiln | 3 |
| Mud and Fire | 2 |
| River Clay | 2 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜SELECT 工作室名和 COUNT(*)
- 1.5 分｜两张表 + 连接条件
- 2 分｜GROUP BY 工作室名

</details>

<a id="m1-4c"></a>

### m1-4c　Q4(c) 还没报过名的学员

`手写 SQL` `5 分` `难度 ★★` `sql-sub`

List the names of the learners who have not signed up for any workshop. (5 marks)

数据表见 [databases.md](databases.md#clay)。

<details><summary>中文翻译</summary>

列出一个班都没有报的学员姓名。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Learner_Name
FROM LEARNER
WHERE Learner_ID NOT IN (SELECT Learner_ID FROM SIGNUP);
```

运行结果：

| Learner_Name |
|---|
| David Ho |

</details>

<details><summary>得分点</summary>

- 2 分｜外层只查 LEARNER
- 1.5 分｜NOT IN
- 1.5 分｜括号里的名单

</details>

<a id="m1-4d"></a>

### m1-4d　Q4(d) 平均学费高的程度

`手写 SQL` `5 分` `难度 ★★` `sql-agg`

For each level, show the level and the average fee, but only for levels whose average fee is above 400. (5 marks)

数据表见 [databases.md](databases.md#clay)。

<details><summary>中文翻译</summary>

每个程度的名称和平均学费，只显示平均高于 400 的。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Level, AVG(Fee)
FROM WORKSHOP
GROUP BY Level
HAVING AVG(Fee) > 400;
```

运行结果：

| Level | AVG(Fee) |
|---|---|
| Advanced | 760 |
| Intermediate | 470 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜SELECT Level, AVG(Fee)
- 1.5 分｜GROUP BY Level
- 2 分｜HAVING

</details>

<a id="m1-4e"></a>

### m1-4e　Q4(e) 入门班视图

`手写 SQL` `6 分` `难度 ★★` `sql-view`

Create a view STARTER_CLASS that shows the studio name, title and fee of all workshops at the level "Beginner". (6 marks)

数据表见 [databases.md](databases.md#clay)。

<details><summary>中文翻译</summary>

建视图 STARTER_CLASS，显示所有 Beginner 程度的班：工作室名、班名、学费。

</details>

<details><summary>参考答案</summary>

```sql
CREATE VIEW STARTER_CLASS AS
SELECT S.Studio_Name, W.Title, W.Fee
FROM STUDIO S, WORKSHOP W
WHERE S.Studio_ID = W.Studio_ID
  AND W.Level = 'Beginner';
```

运行结果：

| Studio_Name | Title | Fee |
|---|---|---|
| Blue Kiln | First Cup | 280 |
| Mud and Fire | First Bowl | 320 |
| River Clay | Hand Building | 240 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜CREATE VIEW … AS
- 2.5 分｜三栏、两张表、连接条件
- 2 分｜Level = 'Beginner'，带引号

</details>

