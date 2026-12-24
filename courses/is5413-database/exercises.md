<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 数据库管理系统　练习册

先做，再点开答案。写代码、手写 SQL、画图和简答题建议写在纸上，写完按得分点自己打分。

[一、数据库基本概念](#sec-0) · [二、ER 与 EER 建模](#sec-1) · [三、逻辑设计](#sec-2) · [四、SQL](#sec-3) · [五、性能、架构与 AI](#sec-4)

<a id="sec-0"></a>

## 一、数据库基本概念

<a id="db-01"></a>

### db-01　数据还是信息

`选择` `难度 ★` `db-basics`

下面哪一句是**信息**（information），而不只是数据？

- **A.** 38
- **B.** Latte
- **C.** Latte 上周卖了 120 杯，比前一周多两成，建议多备牛奶
- **D.** 2026-12-01

<details><summary>答案和解析</summary>

**C**

数据没有上下文；信息放进了上下文，能帮人做决定。A、B、D 单独看都不知道在说什么。

</details>

<a id="db-02"></a>

### db-02　元数据是哪个

`选择` `难度 ★` `db-basics`

哪一项是**元数据**（metadata）？

- **A.** Amy 的工资是 28000
- **B.** 全公司的平均工资是 23000
- **C.** Salary 这一栏是整数，单位是港元，不能为空
- **D.** 上个月的工资报表

<details><summary>答案和解析</summary>

**C**

元数据是“描述数据的数据”：栏名、类型、单位、允许的范围。A 是数据，B 和 D 是算出来的信息。

</details>

<a id="db-03"></a>

### db-03　文件系统的毛病对应哪条好处

`分类` `难度 ★` `db-basics`

把每种麻烦配到能治它的数据库好处。

可选：程序与数据独立 / 冗余受控 / 一致性 / 数据共享

1. 会员表加一栏，十个程序都要跟着改
2. 同一位客户的地址在三个部门各存一份
3. 收银台看到新电话，外卖组看到旧电话
4. 市场部想看销售记录，但文件在财务的电脑里
5. 换了字段长度，旧报表程序打不开文件

<details><summary>答案和解析</summary>

1. 程序与数据独立
2. 冗余受控
3. 一致性
4. 数据共享
5. 程序与数据独立

“各存一份”是冗余本身；“看到的不一样”是冗余带来的结果，也就是不一致。

</details>

<a id="db-04"></a>

### db-04　数据仓库

`选择` `难度 ★` `db-basics`

哪个问题最适合去**数据仓库**（data warehouse）里查？

- **A.** O5 这张订单付款了没有
- **B.** 把 Amy 的电话改成新号码
- **C.** 过去三年，每个地区的茶饮销量怎么变化
- **D.** 给新员工开一个账号

<details><summary>答案和解析</summary>

**C**

数据仓库放多年的历史数据，用来看趋势、做决定。A、B、D 都是每天的业务操作，在业务数据库里做。

</details>

<a id="db-05"></a>

### db-05　五个毛病，对上五个好处

`简答` `5 分` `难度 ★★` `db-basics`

A bakery chain keeps its customers in a separate spreadsheet at each branch. Read what happened last month. For each event, name the benefit of a database that would prevent it. (5 marks)

<details><summary>中文翻译</summary>

一家连锁面包店，每间分店各有一份客户表格。看看上个月发生的事，每件事写出数据库的哪个好处可以避免它。

</details>

> [!NOTE]
> 1. 王太太换了电话，A 店改了，B 店没改
> 2. 同一位客人的资料存了三份
> 3. 总店想知道全部客人有几位，要打电话问每间店
> 4. 表格加了一栏“生日”，打印会员卡的程序就坏了
> 5. 每间店自己写程序，同样的功能改了七遍

<details><summary>提示 1：用什么</summary>

五个好处的关键词：一致、冗余、共享、独立、维护。

</details>

<details><summary>参考答案</summary>

1. Better data consistency: the phone number is stored once, so every branch sees the new one.
2. Controlled data redundancy: each customer is stored once, not three times.
3. Easier data sharing: head office can query all customers.
4. Program-data independence: adding a column does not break the programs.
5. Less program maintenance: one shared program is changed once.

</details>

<details><summary>得分点</summary>

- 1 分｜一致性 consistency
- 1 分｜控制重复 controlled redundancy
- 1 分｜共享 data sharing
- 1 分｜程序和数据独立 program-data independence
- 1 分｜少维护 less program maintenance

</details>

<a id="sec-1"></a>

## 二、ER 与 EER 建模

<a id="ent-01"></a>

### ent-01　实体类型和实例

`选择` `难度 ★` `er-entity`

STAFF 表里有一行 `E2, Ben, Barista`。哪个说法对？

- **A.** Ben 是实体类型
- **B.** STAFF 是实体类型，Ben 这一行是实体实例
- **C.** Barista 是实体实例
- **D.** Staff_Name 是实体类型

<details><summary>答案和解析</summary>

**B**

类型是一整类东西（一张表），实例是其中一个（一行）。Barista 是属性 Job_Title 的一个值。

</details>

<a id="ent-02"></a>

### ent-02　实体、属性，还是不画

`分类` `难度 ★★` `er-entity`

系统：一家琴行管理钢琴课。给每个名词分堆。

可选：实体 / 属性 / 不画

1. 学生 Student
2. 学生的电话号码
3. 一节课 Lesson（有日期、时间、教室）
4. 琴行自己（全系统只有一家）
5. 老师的专长
6. 每月收入报表
7. 乐谱 Sheet Music（有编号、名称、难度，会借给学生）
8. 在前台用系统的职员（系统不存他的资料）

<details><summary>提示</summary>

问三句：要记住吗？会有很多个吗？自己有好几项资料吗？

</details>

<details><summary>答案和解析</summary>

1. 实体
2. 属性
3. 实体
4. 不画
5. 属性
6. 不画
7. 实体
8. 不画

报表是算出来的结果；琴行只有一家；职员只是使用者。乐谱要记住、有很多本、有自己的资料，所以是实体。

</details>

<a id="ent-03"></a>

### ent-03　书和书的一册

`选择` `难度 ★★` `er-entity`

图书馆同一本书买了 5 册，读者借走的是其中一册。哪种设计对？

- **A.** 只要 BOOK 一个实体，加一个属性“数量 5”
- **B.** BOOK 和 COPY 两个实体：书名在 BOOK，条码和书架在 COPY
- **C.** 只要 COPY 一个实体，每册都写一遍书名和作者
- **D.** BOOK 和 COPY 合成一个实体，用 ISBN 当标识符

<details><summary>答案和解析</summary>

**B**

只记数量就不知道是哪一册被借走；每册都写书名会重复 5 遍；ISBN 认不出是哪一册。

</details>

<a id="att-01"></a>

### att-01　复合还是多值

`选择` `难度 ★` `er-attr`

一个员工会说好几种语言。Language 是哪种属性？

- **A.** 复合属性 composite
- **B.** 多值属性 multivalued
- **C.** 派生属性 derived
- **D.** 标识符 identifier

<details><summary>答案和解析</summary>

**B**

“好几个同样的东西”是多值，写成 {Language}。复合是一个东西拆成几块，例如地址拆成街道和城市。

</details>

<a id="att-02"></a>

### att-02　给健身会员的资料分类

`分类` `难度 ★★` `er-attr`

可选：标识符 / 复合 / 多值 / 派生 / 可选

1. Member ID，每人一个，不会变
2. Member Name，分姓和名
3. Phone，一个人可以留三个
4. Remaining Days，由到期日算出来
5. Referrer，介绍人，很多人没有
6. Age，由生日算出来
7. Home Address，分街道、大厦、地区

<details><summary>答案和解析</summary>

1. 标识符
2. 复合
3. 多值
4. 派生
5. 可选
6. 派生
7. 复合

能用别的栏算出来的就是派生，不用存，否则过了生日就错了。

</details>

<a id="att-03"></a>

### att-03　哪个标识符最好

`选择` `难度 ★★` `er-attr`

给网店的 CUSTOMER 选标识符，哪个最合适？

- **A.** 姓名
- **B.** 手机号码
- **C.** 电邮地址
- **D.** 系统给的 Customer ID

<details><summary>答案和解析</summary>

**D**

姓名会重复，手机号和电邮会换、也可能没有。好的标识符不变、不空、不重复、不带多余含义。

</details>

<a id="card-01"></a>

### card-01　学生和课程

`选择` `难度 ★` `er-card`

一个学生可以选很多门课，一门课有很多学生。这是什么关系？

- **A.** 一对一
- **B.** 一对多
- **C.** 多对多
- **D.** 一元关系

<details><summary>答案和解析</summary>

**C**

左右各问一次，两边都是“很多”，就是 M:N。

</details>

<a id="card-02"></a>

### card-02　符号怎么选

`选择` `难度 ★★` `er-card`

Each order must be placed by exactly one customer. A customer may have placed no orders yet, or many.

CUSTOMER 和 ORDER 之间有一条线。照下面的规则，**ORDER 那一头**画什么？

<details><summary>中文翻译</summary>

每张订单一定由一位客户下。客户可能还没下过单，也可能下过很多。

</details>

- **A.** 一竖一竖（正好一个）
- **B.** 圆圈 + 一竖（零或一个）
- **C.** 一竖 + 鸦脚（一个或多个）
- **D.** 圆圈 + 鸦脚（零个或多个）

<details><summary>答案和解析</summary>

**D**

站在客户那边看：“一位客户有几张订单？”最少 0（no orders yet），最多很多。所以 ORDER 那一头是圆圈 + 鸦脚。CUSTOMER 那一头才是正好一个。

</details>

<a id="card-03"></a>

### card-03　判断几对几

`分类` `难度 ★★` `er-card`

可选：1:1 / 1:M / M:N

1. 一个国家有一个首都，一个首都属于一个国家
2. 一间门店有很多员工，一个员工只属于一间门店
3. 一部电影有很多演员，一个演员演很多电影
4. 一张订单有很多种商品，一种商品出现在很多订单里
5. 一位房东有很多房子，一套房子只有一位房东
6. 一门课程开很多班，一个班只属于一门课程

<details><summary>答案和解析</summary>

1. 1:1
2. 1:M
3. M:N
4. M:N
5. 1:M
6. 1:M

两个方向都要问。只问一边，M:N 就会错成 1:M。

</details>

<a id="card-04"></a>

### card-04　关系的属性放哪里

`选择` `难度 ★★` `er-card`

学生修课会得到成绩 Grade。STUDENT 和 COURSE 是多对多。Grade 应该放在哪里？

- **A.** STUDENT 里
- **B.** COURSE 里
- **C.** 两者之间的关系上（或变成关联实体 ENROLMENT）
- **D.** 不用存

<details><summary>答案和解析</summary>

**C**

同一个学生不同课成绩不同，同一门课不同学生成绩也不同。成绩属于“这个学生修这门课”这件事。

</details>

<a id="weak-01"></a>

### weak-01　哪个是弱实体

`选择` `难度 ★★` `er-weak`

哪一个最像弱实体（weak entity）？

- **A.** 有全国唯一身份证号的 CITIZEN
- **B.** 有 ISBN 的 BOOK
- **C.** 每栋楼都从 1 开始编号的 FLOOR
- **D.** 有工号的 EMPLOYEE

<details><summary>答案和解析</summary>

**C**

“3 楼”离开了是哪一栋楼就认不出来，要用 楼栋编号 + 楼层号 才能识别，所以是弱实体。其他三个都有自己的唯一编号。

</details>

<a id="weak-02"></a>

### weak-02　经理管理员工

`选择` `难度 ★★` `er-weak`

“一个员工最多有一个经理；老板没有经理；有的员工不管任何人。”经理那一头应该画什么？

- **A.** 正好一个
- **B.** 零或一个
- **C.** 一个或多个
- **D.** 零个或多个

<details><summary>答案和解析</summary>

**B**

问“一个员工有几个经理？”最少 0（老板没有），最多 1。下属那一头才是零个或多个。

</details>

<a id="weak-03"></a>

### weak-03　两件事

`选择` `难度 ★★` `er-weak`

每个项目有一位负责人（也是员工）；很多员工参加一个项目，一个员工也能参加很多项目。EMPLOYEE 和 PROJECT 之间画几条线？

- **A.** 一条 1:M
- **B.** 一条 M:N
- **C.** 两条：Leads 1:M，Works On M:N
- **D.** 一条 1:1

<details><summary>答案和解析</summary>

**C**

“负责”和“参加”是两件事，几对几也不同，合成一条就丢了信息。

</details>

<a id="eer-01"></a>

### eer-01　属性继承

`选择` `难度 ★` `eer`

VEHICLE 是超类，有 Brand；CAR 是子类，有 Seats。一辆轿车有哪些属性？

- **A.** 只有 Seats
- **B.** 只有 Brand
- **C.** Brand 和 Seats 都有
- **D.** 要看有没有画双线

<details><summary>答案和解析</summary>

**C**

子类继承超类的全部属性，再加上自己特有的。双线说的是“超类的每个实例是否一定属于某个子类”，和继承无关。

</details>

<a id="eer-02"></a>

### eer-02　选画法 ①

`选择` `难度 ★★` `eer`

Every ticket sold by a cinema is either a standard ticket or a member ticket, never both.

<details><summary>中文翻译</summary>

影院卖的每张票要么是普通票，要么是会员票，不会两种都是。

</details>

- **A.** 双线 + d
- **B.** 单线 + d
- **C.** 双线 + o
- **D.** 单线 + o

<details><summary>答案和解析</summary>

**A**

Every … is either → 每一张都属于某一种 → total，双线。never both → 不能同时 → d。

</details>

<a id="eer-03"></a>

### eer-03　选画法 ②

`选择` `难度 ★★` `eer`

A club member may be a player, a coach, or both. Some members are neither.

<details><summary>中文翻译</summary>

俱乐部会员可以是球员、教练，或两者都是；有些会员两样都不是。

</details>

- **A.** 双线 + d
- **B.** 单线 + d
- **C.** 双线 + o
- **D.** 单线 + o

<details><summary>答案和解析</summary>

**D**

Some are neither → partial，单线。or both → overlap，写 o。判别属性要用两个是/否：Player? 和 Coach?。

</details>

<a id="eer-04"></a>

### eer-04　判别属性

`选择` `难度 ★★` `eer`

disjoint（d）的子类，判别属性通常怎么写？

- **A.** 超类里一个简单属性，例如 Ticket Type，取值 "S" 或 "M"
- **B.** 每个子类一个是/否属性
- **C.** 写在子类方框里
- **D.** 不需要判别属性

<details><summary>答案和解析</summary>

**A**

只能是一种，一个属性记一个值就够。overlap 才需要每个子类一个是/否。判别属性放在**超类**里。

</details>

<a id="eer-05"></a>

### eer-05　关系连在哪

`选择` `难度 ★★★` `eer`

只有住院病人需要分配床位；所有病人都有主治医生。PATIENT 是超类，INPATIENT 和 OUTPATIENT 是子类。怎么连？

- **A.** BED 和 DOCTOR 都连 PATIENT
- **B.** BED 和 DOCTOR 都连 INPATIENT
- **C.** BED 连 INPATIENT，DOCTOR 连 PATIENT
- **D.** BED 连 PATIENT，DOCTOR 连 INPATIENT

<details><summary>答案和解析</summary>

**C**

大家都有的关系连超类，只有一种才有的关系连子类。

</details>

<a id="draw-01"></a>

### draw-01　宠物诊所

`画图` `8 分` `难度 ★★` `er-draw`

A pet clinic keeps the owner ID, name and phone of each pet owner. Each owner has one or more pets. For each pet, the clinic keeps the pet ID, name, species and birth date. When a pet visits the clinic, one vet handles the visit. The clinic records the visit number, date, symptom and fee. Each vet has a vet ID, a name and several specialties. Medicines may be used during a visit; each medicine has a code, a name and a unit price, and the dosage used in that visit is recorded.
Draw an ER diagram with crow's foot notation. (8 marks)

<details><summary>中文翻译</summary>

宠物诊所记录每位主人的编号、姓名、电话。每位主人有一只或多只宠物。每只宠物记录编号、名字、物种、生日。宠物来看诊时，由一位兽医负责，诊所记录看诊编号、日期、症状、费用。每位兽医有编号、姓名和几项专长。看诊时可能用到药品；每种药有代码、名称、单价，并记录这次用的剂量。
用鸦脚符号画 ER 图。

</details>

<details><summary>提示 1：用什么</summary>

五步：圈名词 → 找动词 → 每条线两头各问最多最少 → 写属性 → 检查。

</details>

<details><summary>提示 2：骨架</summary>

实体 5 个：OWNER、PET、VISIT、VET、MEDICINE。dosage 每次不同，它属于谁和谁之间？

</details>

<details><summary>参考答案</summary>

![参考答案](img/ans-vet.svg)

- OWNER 1 — 1..M PET（Owns）
- PET 1 — 0..M VISIT（Has）
- VET 1 — 0..M VISIT（Handles）
- VISIT M:N MEDICINE（Uses），关系属性 Dosage
- {Specialty} 是多值属性

</details>

<details><summary>得分点</summary>

- 2 分｜五个实体齐全，标识符有下划线
- 2 分｜四条关系都有动词，几对几正确
- 2 分｜每一头都画了最少和最多两个符号（may be used → 最少 0；one or more pets → 最少 1）
- 1 分｜{Specialty} 写成多值
- 1 分｜Dosage 放在 VISIT 和 MEDICINE 的关系上（或关联实体里）

</details>

<details><summary>为什么</summary>

诊所自己不画。费用 fee 属于这次看诊，单价 unit price 属于药品，不要放反。

</details>

<a id="draw-02"></a>

### draw-02　招聘平台（含超类子类）

`画图` `12 分` `难度 ★★★` `er-draw`

An online recruitment platform has two kinds of users: job seekers and recruiters. Every user belongs to exactly one kind. For every user, the platform keeps the user ID, e-mail and join date. Job seekers also have a full name and a list of skills; recruiters also have a position. Each recruiter works for one company, and a company has at least one recruiter on the platform. A company has an ID, a name and an industry. Recruiters post jobs; each job post has an ID, a title, a salary and a closing date. Job seekers submit applications for job posts. Each application has a number, a date and a status, and is for one job post.
(a) List all entities and relationships. (4 marks) (b) Draw an EER diagram. (8 marks)

<details><summary>中文翻译</summary>

一个招聘平台有两类用户：求职者和招聘者，每个用户只属于一类。所有用户都有用户编号、电邮、加入日期。求职者还有姓名和若干技能；招聘者还有职位。每位招聘者为一家公司工作，一家公司在平台上至少有一位招聘者。公司有编号、名称、行业。招聘者发布职位，每个职位有编号、标题、薪水、截止日期。求职者为职位提交申请，每份申请有编号、日期、状态，对应一个职位。
(a) 列出所有实体和关系；(b) 画 EER 图。

</details>

<details><summary>提示 1：用什么</summary>

Every user belongs to exactly one kind → 双线还是单线？d 还是 o？申请 application 有自己的编号，做成实体。

</details>

<details><summary>提示 2：骨架</summary>

关系：Submits、Is For、Posts、Employs。只有求职者才提交申请，所以线连在子类上。

</details>

<details><summary>参考答案</summary>

**(a)**
```
Entities: USER (supertype), JOB SEEKER, RECRUITER, COMPANY, JOB POST, APPLICATION
JOB SEEKER and RECRUITER are subtypes of USER.
Relationships:
JOB SEEKER - Submits - APPLICATION (1:M)
APPLICATION - Is For - JOB POST (M:1)
RECRUITER - Posts - JOB POST (1:M)
COMPANY - Employs - RECRUITER (1:M)
```
**(b)**

![参考答案](img/ans-jobs.svg)

</details>

<details><summary>得分点</summary>

- 2 分｜(a) 六个实体齐全，写明超类子类
- 2 分｜(a) 四条关系和几对几
- 3 分｜(b) 双线 + d + 判别属性 User Type 和两个取值
- 2 分｜(b) 关系连在正确的子类上（Submits 连求职者，Posts、Employs 连招聘者）
- 2 分｜(b) 每一头两个符号都画，公司至少一位招聘者 → 最少 1
- 1 分｜(b) {Skill} 多值，属性放对位置

</details>

<a id="sec-2"></a>

## 三、逻辑设计

<a id="key-01"></a>

### key-01　外键

`选择` `难度 ★` `rel-keys`

STAFF 表里的 Store_ID 是外键。它的值必须满足什么？

- **A.** 不能重复
- **B.** 要么为空，要么能在 STORE 表的主键里找到
- **C.** 必须是数字
- **D.** 必须和 Staff_ID 一样

<details><summary>答案和解析</summary>

**B**

这叫参照完整性。外键可以重复：S1 店有三个员工，S1 就出现三次。

</details>

<a id="key-02"></a>

### key-02　违反了哪条规则

`选择` `难度 ★★` `rel-keys`

往 STAFF 插入一行：`(NULL, 'Gina', 'Barista', 17500, 'S2')`。违反了什么？

- **A.** 域完整性
- **B.** 实体完整性
- **C.** 参照完整性
- **D.** 没有违反

<details><summary>答案和解析</summary>

**B**

主键 Staff_ID 为空，违反实体完整性。S2 存在，所以参照完整性没问题。

</details>

<a id="key-03"></a>

### key-03　删掉一家还有员工的店

`选择` `难度 ★★` `rel-keys`

规则是 set null。删掉 S3 这家店后，Fred 会怎样？

- **A.** Fred 这一行也被删掉
- **B.** 数据库不允许删 S3
- **C.** Fred 还在，但他的 Store_ID 变成空
- **D.** Fred 自动转去 S1

<details><summary>答案和解析</summary>

**C**

连着一起删是 cascade；不许删是 restrict；清空外键是 set null。

</details>

<a id="map-01"></a>

### map-01　一对多怎么转

`选择` `难度 ★` `rel-map`

STORE 1:M STAFF。外键放在哪张表？

- **A.** STORE 里放 Staff_ID
- **B.** STAFF 里放 Store_ID
- **C.** 新建一张表放两个编号
- **D.** 两张表都放

<details><summary>答案和解析</summary>

**B**

外键放在“多”的那边：每个员工只有一家店，一格放得下。放在 STORE 里，一格要塞好几个员工。

</details>

<a id="map-02"></a>

### map-02　多值属性

`选择` `难度 ★★` `rel-map`

MAKER（手作人）有多值属性 {Skill}。转成表后，新表的主键是什么？

- **A.** Maker_ID
- **B.** Skill
- **C.** Maker_ID + Skill
- **D.** 新加一个 Skill_ID，和 MAKER 没有关系

<details><summary>答案和解析</summary>

**C**

只用 Maker_ID，一个人就只能有一项技能；只用 Skill，一项技能就只能属于一个人。

</details>

<a id="map-03"></a>

### map-03　子类的主键

`选择` `难度 ★★` `rel-map`

GOLD 是 MEMBER 的子类。GOLD 表的主键是什么？

- **A.** Locker_No
- **B.** Member_ID，它同时也是指向 MEMBER 的外键
- **C.** 新的 Gold_ID
- **D.** 不需要主键

<details><summary>答案和解析</summary>

**B**

金卡会员也是会员，用同一个编号就能连回 MEMBER 拿到姓名。

</details>

<a id="map-04"></a>

### map-04　这条线变成什么

`分类` `难度 ★★` `rel-map`

可选：在“多”的那边加外键 / 建一张新表 / 在自己表里加外键 / 外键放在可有可无的那边

1. CUSTOMER 1:M ORDER
2. STUDENT M:N COURSE，带成绩
3. EMPLOYEE 一元 1:M（Manages）
4. EMPLOYEE 1:1 PARKING SPACE，不是每人都有车位，每个车位都有主人
5. ACTOR M:N MOVIE

<details><summary>答案和解析</summary>

1. 在“多”的那边加外键
2. 建一张新表
3. 在自己表里加外键
4. 外键放在可有可无的那边
5. 建一张新表

车位的例子：每个车位都有主人，但不是每个员工都有车位，所以“可有可无”的是车位这一边。把 Employee_ID 放进 PARKING SPACE，每行都填得上。

</details>

<a id="map-05"></a>

### map-05　健身中心 ER 图转表

`简答` `8 分` `难度 ★★` `rel-map`

Convert the diagram into a relational schema. Underline primary keys and show where each foreign key points. (8 marks)

![题目给的图](img/q-gym.svg)

<details><summary>中文翻译</summary>

把图转成关系模式。主键画下划线，写出每个外键指向哪张表。

</details>

<details><summary>提示 1：用什么</summary>

先抄方框 → 花括号 → 每条线 → 标主外键。一共 7 张表。

</details>

<details><summary>提示 2：骨架</summary>

MEMBER (…)；MEMBER_PHONE (…)；GOLD (…)；STUDENT (…)；COACH (…)；CLASS (…, ____)；ENROL (____, ____, Enrol_Date)

</details>

<details><summary>参考答案</summary>

```
MEMBER       (Member_ID, Name, Member_Type)              PK: Member_ID
MEMBER_PHONE (Member_ID, Phone)                          PK: Member_ID + Phone      FK: Member_ID → MEMBER
GOLD         (Member_ID, Locker_No)                      PK: Member_ID              FK: Member_ID → MEMBER
STUDENT      (Member_ID, School)                         PK: Member_ID              FK: Member_ID → MEMBER
COACH        (Coach_ID, Coach_Name)                      PK: Coach_ID
CLASS        (Class_ID, Class_Name, Start_Time, Coach_ID) PK: Class_ID              FK: Coach_ID → COACH
ENROL        (Member_ID, Class_ID, Enrol_Date)           PK: Member_ID + Class_ID   FK: Member_ID → MEMBER, Class_ID → CLASS
```

</details>

<details><summary>得分点</summary>

- 2 分｜MEMBER、COACH、CLASS 三张表和主键
- 1.5 分｜CLASS 里有外键 Coach_ID
- 1.5 分｜MEMBER_PHONE 的主键是两栏合起来
- 1.5 分｜GOLD、STUDENT 的主键 = Member_ID，同时是外键
- 1.5 分｜ENROL 新表，主键两栏，Enrol_Date 放在里面

</details>

<a id="fd-01"></a>

### fd-01　读懂箭头

`选择` `难度 ★` `norm-fd`

`Room_No → Capacity` 是什么意思？

- **A.** 知道房号，就能确定容量
- **B.** 知道容量，就能确定房号
- **C.** 房号和容量都是主键
- **D.** 房号是外键

<details><summary>答案和解析</summary>

**A**

箭头左边决定右边，反过来不一定：两个房间可以都是 40 人。

</details>

<a id="fd-02"></a>

### fd-02　给依赖分类

`分类` `难度 ★★` `norm-fd`

表 `ENROLMENT (Student_ID, Course_ID, Grade, Course_Title, Teacher_ID, Teacher_Office)`，主键是 Student_ID + Course_ID。

可选：完全依赖 / 部分依赖 / 传递依赖

1. Student_ID, Course_ID → Grade
2. Course_ID → Course_Title
3. Course_ID → Teacher_ID
4. Teacher_ID → Teacher_Office

<details><summary>答案和解析</summary>

1. 完全依赖
2. 部分依赖
3. 部分依赖
4. 传递依赖

左边是整个主键 → 完全；左边是主键的一半 → 部分；左边是非主键 → 传递。

</details>

<a id="fd-03"></a>

### fd-03　不可能有部分依赖

`选择` `难度 ★★` `norm-fd`

哪张表**不可能**有部分依赖？

- **A.** 主键只有一栏的表
- **B.** 主键有两栏的表
- **C.** 有外键的表
- **D.** 栏数超过 5 的表

<details><summary>答案和解析</summary>

**A**

部分依赖是“主键的一部分就能决定”。主键只有一栏，没有“一部分”。它仍然可能有传递依赖。

</details>

<a id="fd-04"></a>

### fd-04　哪种异常

`选择` `难度 ★★` `norm-fd`

一张表把员工和部门资料放在一起：`(Emp_ID, Emp_Name, Dept_ID, Dept_Phone)`。部门电话换了，要改 50 行。这是什么异常？

- **A.** 插入异常
- **B.** 删除异常
- **C.** 修改异常
- **D.** 没有异常

<details><summary>答案和解析</summary>

**C**

同一个事实存了 50 遍，改漏一行就不一致。新部门没员工就存不进来，才是插入异常。

</details>

<a id="nf-01"></a>

### nf-01　这张表到第几范式

`选择` `难度 ★★` `norm-3nf`

`EMPLOYEE (Emp_ID, Emp_Name, Dept_ID, Dept_Phone)`，主键 Emp_ID，每格一个值。它最高满足哪个范式？

- **A.** 还不是 1NF
- **B.** 1NF
- **C.** 2NF
- **D.** 3NF

<details><summary>答案和解析</summary>

**C**

主键一栏，没有部分依赖，所以到 2NF；但 Dept_ID → Dept_Phone 是传递依赖，不到 3NF。

</details>

<a id="nf-02"></a>

### nf-02　怎么拆

`选择` `难度 ★★` `norm-3nf`

把上一题的表拆到 3NF，哪个对？

- **A.** EMPLOYEE (Emp_ID, Emp_Name)，DEPARTMENT (Dept_ID, Dept_Phone)
- **B.** EMPLOYEE (Emp_ID, Emp_Name, Dept_ID)，DEPARTMENT (Dept_ID, Dept_Phone)
- **C.** EMPLOYEE (Emp_ID, Emp_Name, Dept_Phone)，DEPARTMENT (Dept_ID, Dept_Phone)
- **D.** EMPLOYEE (Emp_ID, Emp_Name, Dept_ID, Dept_Phone)，DEPARTMENT (Dept_ID)

<details><summary>答案和解析</summary>

**B**

决定者 Dept_ID 带着 Dept_Phone 搬家，旧表留下 Dept_ID 当外键。A 少了外键，不知道员工在哪个部门。

</details>

<a id="nf-03"></a>

### nf-03　把租车表拆到 3NF

`简答` `8 分` `难度 ★★` `norm-3nf`

一张表记录租车明细，主键是 Rental_No + Car_No：

| Rental_No | Rental_Date | Cust_ID | Cust_Phone | Car_No | Brand | Daily_Rate | Days |
|---|---|---|---|---|---|---|---|
| R1 | 12-01 | C1 | 9123 | K1 | Toyota | 400 | 3 |
| R1 | 12-01 | C1 | 9123 | K7 | Tesla | 700 | 1 |
| R2 | 12-02 | C2 | 6555 | K1 | Toyota | 400 | 2 |

(a) 写出所有函数依赖，并标出哪些是部分依赖、哪些是传递依赖。(4 分)
(b) 拆成 3NF，标出主键和外键。(4 分)

<details><summary>提示 1：用什么</summary>

两查：主键的一半能决定谁？非主键里谁决定谁？

</details>

<details><summary>提示 2：骨架</summary>

Rental_No → …；Car_No → …；Rental_No, Car_No → Days；____ → Cust_Phone

</details>

<details><summary>参考答案</summary>

**(a)**
```
Rental_No, Car_No → Days                 完全依赖
Rental_No → Rental_Date, Cust_ID         部分依赖
Car_No → Brand, Daily_Rate               部分依赖
Cust_ID → Cust_Phone                     传递依赖
```
**(b)**
```
RENTAL_LINE (Rental_No, Car_No, Days)          PK: Rental_No + Car_No；FK: Rental_No → RENTAL, Car_No → CAR
CAR         (Car_No, Brand, Daily_Rate)        PK: Car_No
RENTAL      (Rental_No, Rental_Date, Cust_ID)  PK: Rental_No；FK: Cust_ID → CUSTOMER
CUSTOMER    (Cust_ID, Cust_Phone)              PK: Cust_ID
```

</details>

<details><summary>得分点</summary>

- 2 分｜两条部分依赖都写对
- 2 分｜找到传递依赖 Cust_ID → Cust_Phone，并写出 Days 由两栏决定
- 2 分｜拆出 CAR 和 RENTAL，主键正确
- 2 分｜拆出 CUSTOMER，RENTAL 留下 Cust_ID 当外键

</details>

<a id="nf-04"></a>

### nf-04　已经是 3NF 怎么写

`简答` `6 分` `难度 ★★★` `norm-3nf`

给定关系，主键已标：
```
MEMBER (Member_ID, Name, Email)          PK: Member_ID
CLASS  (Class_ID, Title, Coach_ID)       PK: Class_ID，FK: Coach_ID → COACH
COACH  (Coach_ID, Coach_Name)            PK: Coach_ID
ENROL  (Member_ID, Class_ID, Date)       PK: Member_ID + Class_ID
```
(a) 写出所有函数依赖。(3 分)　(b) 它们是 3NF 吗？说明理由并写出最终的关系。(3 分)

<details><summary>提示 1：用什么</summary>

逐张表两查。都没有坏依赖，也要把表重写一遍。

</details>

<details><summary>参考答案</summary>

**(a)** Member_ID → Name, Email；Class_ID → Title, Coach_ID；Coach_ID → Coach_Name；Member_ID, Class_ID → Date

**(b)** All relations are already in 3NF: there is no partial dependency and no transitive dependency. 然后照原样重写四张表，主键下划线，外键 Coach_ID → COACH、ENROL.Member_ID → MEMBER、ENROL.Class_ID → CLASS。

</details>

<details><summary>得分点</summary>

- 3 分｜四条函数依赖都对
- 1 分｜说出已经是 3NF，没有部分依赖和传递依赖
- 2 分｜重写了全部四张表，标好主键外键

</details>

<details><summary>为什么</summary>

Coach_Name 在 COACH 里，不在 CLASS 里，所以 CLASS 没有传递依赖。

</details>

<a id="sec-3"></a>

## 四、SQL

<a id="sel-01"></a>

### sel-01　书写顺序

`选择` `难度 ★` `sql-select`

哪个顺序对？

- **A.** SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY
- **B.** FROM → SELECT → WHERE → ORDER BY → GROUP BY
- **C.** SELECT → WHERE → FROM → ORDER BY → HAVING
- **D.** SELECT → FROM → GROUP BY → WHERE → ORDER BY → HAVING

<details><summary>答案和解析</summary>

**A**

记住首字母 S·F·W·G·H·O。写反了数据库会直接报语法错。

</details>

<a id="sel-02"></a>

### sel-02　引号

`选择` `难度 ★` `sql-select`

找职位是 Barista、工资高于 18000 的员工。哪条对？

- **A.** WHERE Job_Title = Barista AND Salary > 18000
- **B.** WHERE Job_Title = 'Barista' AND Salary > 18000
- **C.** WHERE Job_Title = 'Barista' WHERE Salary > 18000
- **D.** WHERE 'Job_Title' = Barista AND 'Salary' > 18000

<details><summary>答案和解析</summary>

**B**

文字的值加单引号，栏名和数字不加。WHERE 只写一次，第二个条件用 AND 接。

</details>

<a id="sel-03"></a>

### sel-03　list 还是 how many

`选择` `难度 ★` `sql-select`

题目：“List all the sales of store S2.” SELECT 后面写什么？

- **A.** *
- **B.** COUNT(*)
- **C.** SUM(Qty)
- **D.** Store_ID = 'S2'

<details><summary>答案和解析</summary>

**A**

list 要看到每一行，用 `*` 或具体的栏名。how many 才用 COUNT(*)。条件写在 WHERE 里。

</details>

<a id="sel-04"></a>

### sel-04　咖啡类饮品

`手写 SQL` `3 分` `难度 ★` `sql-select`

List the name and price of all the drinks in the category "Coffee", from the highest price to the lowest.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

列出类别是 Coffee 的饮品的名称和价格，从贵到便宜。

</details>

<details><summary>提示 1：用什么</summary>

照第 4 步的例子写。高到低用 DESC。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Drink_Name, Price
FROM DRINK
WHERE Category = 'Coffee'
ORDER BY Price DESC;
```

运行结果：

| Drink_Name | Price |
|---|---|
| Latte | 38 |
| Espresso | 28 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT 两栏，FROM DRINK
- 1 分｜WHERE Category = 'Coffee'
- 1 分｜ORDER BY Price DESC

</details>

<a id="sel-05"></a>

### sel-05　某天的销售

`手写 SQL` `3 分` `难度 ★` `sql-select`

List the store ID, drink ID and quantity of all the sales made on or after 2026-12-02 with a quantity of at least 2.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

列出 2026-12-02 当天或以后、数量至少 2 的销售：门店编号、饮品编号、数量。

</details>

<details><summary>提示 1：用什么</summary>

两个条件：日期 >= 和数量 >=，用 AND 接。at least 2 包括 2。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Store_ID, Drink_ID, Qty
FROM SALE
WHERE Sale_Date >= '2026-12-02' AND Qty >= 2;
```

运行结果：

| Store_ID | Drink_ID | Qty |
|---|---|---|
| S2 | D1 | 5 |
| S3 | D4 | 4 |
| S1 | D1 | 2 |
| S2 | D3 | 2 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT 三栏，FROM SALE
- 1 分｜日期条件，带引号，包括当天
- 1 分｜AND Qty >= 2（不是 > 2）

</details>

<a id="agg-01"></a>

### agg-01　咖啡师的平均工资

`手写 SQL` `2 分` `难度 ★` `sql-agg`

Find the number of baristas and their average salary.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

找出咖啡师的人数和平均工资。

</details>

<details><summary>参考答案</summary>

```sql
SELECT COUNT(*), AVG(Salary)
FROM STAFF
WHERE Job_Title = 'Barista';
```

运行结果：

| COUNT(*) | AVG(Salary) |
|---|---|
| 3 | 18000 |

</details>

<details><summary>得分点</summary>

- 1 分｜COUNT(*) 和 AVG(Salary)
- 1 分｜WHERE Job_Title = 'Barista'

</details>

<a id="agg-02"></a>

### agg-02　哪条会报错

`选择` `难度 ★★` `sql-agg`

哪一条在大多数数据库里会报错？

- **A.** SELECT Store_ID, COUNT(*) FROM STAFF GROUP BY Store_ID
- **B.** SELECT COUNT(*) FROM STAFF
- **C.** SELECT Store_ID, Staff_Name, COUNT(*) FROM STAFF GROUP BY Store_ID
- **D.** SELECT Job_Title, AVG(Salary) FROM STAFF GROUP BY Job_Title

<details><summary>答案和解析</summary>

**C**

Staff_Name 没有套聚合函数，也不在 GROUP BY 里。S1 这一堆有三个名字，数据库不知道该显示哪一个。

</details>

<a id="agg-03"></a>

### agg-03　每家店卖了多少杯

`手写 SQL` `4 分` `难度 ★★` `sql-agg`

For each store, show the store ID and the total quantity sold.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

每家店的门店编号和总杯数。

</details>

<details><summary>提示 1：用什么</summary>

for each → GROUP BY。总杯数是 SUM(Qty)，不是 COUNT(*)。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Store_ID, SUM(Qty) AS TotalQty
FROM SALE
GROUP BY Store_ID;
```

运行结果：

| Store_ID | TotalQty |
|---|---|
| S1 | 7 |
| S2 | 8 |
| S3 | 5 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT Store_ID
- 1.5 分｜SUM(Qty)（写 COUNT(*) 不给分：那是几笔，不是几杯）
- 1.5 分｜GROUP BY Store_ID

</details>

<a id="agg-04"></a>

### agg-04　卖得多的饮品

`手写 SQL` `5 分` `难度 ★★` `sql-agg`

Show the drink ID and the total quantity sold, but only for the drinks with a total quantity of more than 4.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

只显示总杯数超过 4 的饮品：饮品编号和总杯数。

</details>

<details><summary>提示 1：用什么</summary>

筛的是“堆”，用 HAVING。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Drink_ID, SUM(Qty)
FROM SALE
GROUP BY Drink_ID
HAVING SUM(Qty) > 4;
```

运行结果：

| Drink_ID | SUM(Qty) |
|---|---|
| D1 | 11 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜SELECT Drink_ID, SUM(Qty)
- 1.5 分｜GROUP BY Drink_ID
- 2 分｜HAVING SUM(Qty) > 4（写在 WHERE 里不给分）

</details>

<a id="agg-05"></a>

### agg-05　WHERE 还是 HAVING

`选择` `难度 ★★` `sql-agg`

“只看 12 月 2 日以后的销售，找出总杯数超过 3 的门店。”两个条件各放哪里？

- **A.** 都放 WHERE
- **B.** 都放 HAVING
- **C.** 日期放 WHERE，总杯数放 HAVING
- **D.** 日期放 HAVING，总杯数放 WHERE

<details><summary>答案和解析</summary>

**C**

日期是一行一行筛的，分组前就做。总杯数要分组算完才知道。

</details>

<a id="join-01"></a>

### join-01　笛卡尔积有几行

`手算` `难度 ★` `sql-join`

STAFF 有 6 行，STORE 有 4 行。`SELECT * FROM STAFF, STORE` 有几行？

<details><summary>答案和步骤</summary>

- **24**

没有连接条件，每个员工配每家店：6 × 4 = 24。

</details>

<a id="join-02"></a>

### join-02　湾仔店的员工

`手写 SQL` `3 分` `难度 ★★` `sql-join`

List the names of the staff who work in the district "Wan Chai".

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

列出在 Wan Chai 区上班的员工姓名。

</details>

<details><summary>提示 1：用什么</summary>

姓名在 STAFF，地区在 STORE → 连两张表。

</details>

<details><summary>参考答案</summary>

```sql
SELECT E.Staff_Name
FROM STAFF E, STORE S
WHERE E.Store_ID = S.Store_ID
  AND S.District = 'Wan Chai';
```

运行结果：

| Staff_Name |
|---|
| Amy |
| Ben |
| Eva |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT Staff_Name，FROM 两张表
- 1 分｜连接条件
- 1 分｜地区条件

</details>

<a id="join-03"></a>

### join-03　三张表

`手写 SQL` `5 分` `难度 ★★` `sql-join`

For all the sales of tea, list the store name, drink name and quantity.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

列出所有茶类饮品的销售：店名、饮品名、数量。

</details>

<details><summary>提示 1：用什么</summary>

店名在 STORE，饮品名和类别在 DRINK，数量在 SALE。三张表两个连接条件。

</details>

<details><summary>参考答案</summary>

```sql
SELECT S.Store_Name, D.Drink_Name, A.Qty
FROM SALE A, STORE S, DRINK D
WHERE A.Store_ID = S.Store_ID
  AND A.Drink_ID = D.Drink_ID
  AND D.Category = 'Tea';
```

运行结果：

| Store_Name | Drink_Name | Qty |
|---|---|---|
| Harbour Cafe | Green Tea | 2 |
| Peak Cafe | Green Tea | 2 |
| Garden Cafe | Lemon Tea | 4 |

</details>

<details><summary>得分点</summary>

- 1 分｜SELECT 三栏
- 1 分｜FROM 三张表
- 2 分｜两个连接条件（每个 1 分）
- 1 分｜Category = 'Tea'

</details>

<a id="join-04"></a>

### join-04　每家店的员工数（显示店名）

`手写 SQL` `5 分` `难度 ★★★` `sql-join`

For each store that has staff, show the store name and the number of staff.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

每家有员工的店：店名和员工人数。

</details>

<details><summary>提示 1：用什么</summary>

先连接，再分组。SELECT 里写 Store_Name，GROUP BY 也写 Store_Name。

</details>

<details><summary>参考答案</summary>

```sql
SELECT S.Store_Name, COUNT(*)
FROM STORE S, STAFF E
WHERE S.Store_ID = E.Store_ID
GROUP BY S.Store_Name;
```

运行结果：

| Store_Name | COUNT(*) |
|---|---|
| Garden Cafe | 1 |
| Harbour Cafe | 3 |
| Peak Cafe | 2 |

</details>

<details><summary>得分点</summary>

- 1.5 分｜SELECT Store_Name, COUNT(*)
- 1.5 分｜FROM 两张表 + 连接条件
- 2 分｜GROUP BY S.Store_Name，和 SELECT 里的栏一致

</details>

<a id="join-05"></a>

### join-05　LEFT JOIN 有几行

`手算` `难度 ★★` `sql-join`

STORE 有 4 家店，STAFF 6 人分布在 S1（3 人）、S2（2 人）、S3（1 人）。`STORE LEFT JOIN STAFF` 按 Store_ID 连接，有几行？

<details><summary>答案和步骤</summary>

- **7**

配上的 3 + 2 + 1 = 6 行，加上没有员工的 S4 一行（员工栏是 NULL），共 7 行。

</details>

<a id="sub-01"></a>

### sub-01　报了 Boxing 的会员

`手写 SQL` `4 分` `难度 ★★` `sql-sub`

List the names of the members who have enrolled in the class "Boxing".

数据表见 [databases.md](databases.md#gym)。

<details><summary>中文翻译</summary>

列出报了 Boxing 的会员姓名。

</details>

<details><summary>提示 1：用什么</summary>

课名在 CLASS，报名在 ENROL，姓名在 MEMBER。可以三表连接，也可以两层 IN。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Member_Name
FROM MEMBER
WHERE Member_ID IN
  (SELECT Member_ID FROM ENROL WHERE Class_ID IN
    (SELECT Class_ID FROM CLASS WHERE Class_Name = 'Boxing'));
```
三表连接也满分：
```
SELECT M.Member_Name FROM MEMBER M, ENROL E, CLASS C
WHERE M.Member_ID = E.Member_ID AND E.Class_ID = C.Class_ID AND C.Class_Name = 'Boxing';
```

运行结果：

| Member_Name |
|---|
| Ada |
| Bob |
| Cindy |

</details>

<details><summary>得分点</summary>

- 1 分｜外层 SELECT Member_Name
- 2 分｜通过 ENROL 连到 CLASS，两处编号对得上
- 1 分｜Class_Name = 'Boxing'

</details>

<a id="sub-02"></a>

### sub-02　没报过课的会员

`手写 SQL` `4 分` `难度 ★★` `sql-sub`

List the ID and name of the members who have never enrolled in any class.

数据表见 [databases.md](databases.md#gym)。

<details><summary>中文翻译</summary>

列出从来没有报过任何课的会员编号和姓名。

</details>

<details><summary>提示 1：用什么</summary>

“没有……的” → NOT IN。外层 FROM 只放 MEMBER。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Member_ID, Member_Name
FROM MEMBER
WHERE Member_ID NOT IN (SELECT Member_ID FROM ENROL);
```

运行结果：

| Member_ID | Member_Name |
|---|---|
| M4 | Derek |

</details>

<details><summary>得分点</summary>

- 1.5 分｜外层只查 MEMBER，两栏都有
- 1.5 分｜WHERE Member_ID NOT IN ( … )
- 1 分｜括号里 SELECT Member_ID FROM ENROL

</details>

<a id="sub-03"></a>

### sub-03　某个月没报课的会员

`手写 SQL` `5 分` `难度 ★★★` `sql-sub`

List the names of the members who did not enrol in any class on or after 2026-12-01.

数据表见 [databases.md](databases.md#gym)。

<details><summary>中文翻译</summary>

列出 2026-12-01 当天或以后没有报过课的会员姓名（以前报过也算在内）。

</details>

<details><summary>提示 1：用什么</summary>

日期条件放在括号里面：先列出“12 月以后报过课的人”，再排除他们。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Member_Name
FROM MEMBER
WHERE Member_ID NOT IN
  (SELECT Member_ID FROM ENROL WHERE Enrol_Date >= '2026-12-01');
```

运行结果：

| Member_Name |
|---|
| Ada |
| Bob |
| Derek |

</details>

<details><summary>得分点</summary>

- 1.5 分｜外层只查 MEMBER
- 1.5 分｜NOT IN
- 2 分｜日期条件写在括号里（写在外层会报错或逻辑错）

</details>

<a id="sub-04"></a>

### sub-04　比平均贵的饮品

`手写 SQL` `3 分` `难度 ★★` `sql-sub`

List the names and prices of the drinks whose price is higher than the average price of all drinks.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

列出价格高于全部饮品平均价的饮品名称和价格。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Drink_Name, Price
FROM DRINK
WHERE Price > (SELECT AVG(Price) FROM DRINK);
```

运行结果：

| Drink_Name | Price |
|---|---|
| Latte | 38 |
| Cocoa | 36 |

</details>

<details><summary>得分点</summary>

- 1 分｜外层 SELECT 两栏
- 2 分｜WHERE Price > (SELECT AVG(Price) FROM DRINK)（直接写 Price > AVG(Price) 不给分）

</details>

<details><summary>为什么</summary>

WHERE 里不能直接用聚合函数，因为它一行一行判断，那时平均值还没算出来。

</details>

<a id="sub-05"></a>

### sub-05　会教 A 不会教 B

`手写 SQL` `5 分` `难度 ★★★` `sql-sub`

List the names of the coaches who teach at least one class but do not teach "Yoga".

数据表见 [databases.md](databases.md#gym)。

<details><summary>中文翻译</summary>

列出至少教一门课、但不教 Yoga 的教练姓名。

</details>

<details><summary>提示 1：用什么</summary>

两个名单：IN（有教课的）和 NOT IN（教 Yoga 的）。

</details>

<details><summary>参考答案</summary>

```sql
SELECT Coach_Name
FROM COACH
WHERE Coach_ID IN (SELECT Coach_ID FROM CLASS)
  AND Coach_ID NOT IN (SELECT Coach_ID FROM CLASS WHERE Class_Name = 'Yoga');
```

运行结果：

| Coach_Name |
|---|
| Gary |

</details>

<details><summary>得分点</summary>

- 1 分｜外层只查 COACH
- 2 分｜IN：有教课
- 2 分｜NOT IN：不在教 Yoga 的名单里（写成同一行 <> 'Yoga' 不给分）

</details>

<a id="view-01"></a>

### view-01　出现在任何一边

`手写 SQL` `4 分` `难度 ★★` `sql-view`

List all the districts where either a member or a coach lives.

数据表见 [databases.md](databases.md#gym)。

<details><summary>中文翻译</summary>

列出有会员或教练居住的所有地区。

</details>

<details><summary>提示 1：用什么</summary>

either … or … → UNION。两边各选一栏。

</details>

<details><summary>参考答案</summary>

```sql
SELECT District FROM MEMBER
UNION
SELECT District FROM COACH;
```

运行结果：

| District |
|---|
| Central |
| Kwun Tong |
| Sha Tin |
| Tai Po |

</details>

<details><summary>得分点</summary>

- 1 分｜查会员的地区
- 1 分｜查教练的地区
- 2 分｜UNION 接起来（用连接只会得到两边都有的地区）

</details>

<a id="view-02"></a>

### view-02　建一个视图

`手写 SQL` `5 分` `难度 ★★` `sql-view`

Create a view BARISTA_LIST that shows the staff name and store name of all the baristas.

数据表见 [databases.md](databases.md#shop)。

<details><summary>中文翻译</summary>

建一个视图 BARISTA_LIST，显示所有咖啡师的姓名和所在店名。

</details>

<details><summary>提示 1：用什么</summary>

CREATE VIEW 名字 AS + 一条普通的 SELECT。两张表要写连接条件。

</details>

<details><summary>参考答案</summary>

```sql
CREATE VIEW BARISTA_LIST AS
SELECT E.Staff_Name, S.Store_Name
FROM STAFF E, STORE S
WHERE E.Store_ID = S.Store_ID
  AND E.Job_Title = 'Barista';
```

运行结果：

| Staff_Name | Store_Name |
|---|---|
| Ben | Harbour Cafe |
| Cara | Peak Cafe |
| Eva | Harbour Cafe |

</details>

<details><summary>得分点</summary>

- 1 分｜CREATE VIEW BARISTA_LIST AS
- 2 分｜两栏来自两张表，连接条件正确
- 2 分｜职位条件，带引号

</details>

<a id="view-03"></a>

### view-03　视图里的数据

`选择` `难度 ★★` `sql-view`

基表 STAFF 新加了一位咖啡师。之前建好的视图 BARISTA_LIST 会怎样？

- **A.** 要重新 CREATE 才会有新人
- **B.** 要手动插入一行
- **C.** 下次查视图时自动就有新人
- **D.** 视图会报错

<details><summary>答案和解析</summary>

**C**

视图不存数据，每次查都重新跑那条 SELECT。

</details>

<a id="view-04"></a>

### view-04　诊所的三种人

`简答` `6 分` `难度 ★★` `sql-view`

A clinic has one table PATIENT(Patient_ID, Name, Phone, Diagnosis, Doctor_ID). The receptionist needs names and phone numbers. Dr. D3 needs everything about her own patients only. (a) Describe the two views you would create. (3 marks) (b) After the views are created, why must the clinic also change the access rights? (3 marks)

<details><summary>中文翻译</summary>

诊所有一张表 PATIENT。前台要姓名和电话；D3 医生要自己病人的全部资料，不能看别人的。(a) 说明你会建哪两个视图。(b) 建好以后，为什么还要改权限？

</details>

<details><summary>提示 1：用什么</summary>

一个藏栏，一个藏行。(b) 前台如果还能直接查基表，会怎样？

</details>

<details><summary>参考答案</summary>

(a) View 1, FRONT_DESK, selects only Patient_ID, Name and Phone, so the Diagnosis column is hidden. View 2, D3_PATIENTS, selects all columns WHERE Doctor_ID = 'D3', so the rows of other doctors are hidden.
(b) A view is only a stored SELECT statement. If the receptionist can still query the base table PATIENT, she can read every diagnosis. The clinic must therefore grant access to the view and remove access to the base table.

</details>

<details><summary>得分点</summary>

- 1.5 分｜前台视图：只选需要的栏，藏掉诊断
- 1.5 分｜医生视图：WHERE Doctor_ID = 'D3'，藏掉别人的行
- 1 分｜视图只是一条存起来的 SELECT
- 2 分｜给视图的权限，收回基表的权限

</details>

<a id="sec-4"></a>

## 五、性能、架构与 AI

<a id="idx-01"></a>

### idx-01　这栏要不要建索引

`分类` `难度 ★★` `index`

查询：
```sql
SELECT D.Drink_Name, A.Qty
FROM SALE A, DRINK D
WHERE A.Drink_ID = D.Drink_ID AND A.Sale_Date = '2026-12-02'
ORDER BY A.Qty;
```

可选：主键 / 连接用的外键 / WHERE 里和常数比 / ORDER BY 排序 / 不用建

1. DRINK.Drink_ID
2. SALE.Drink_ID
3. SALE.Sale_Date
4. SALE.Qty
5. DRINK.Drink_Name

<details><summary>答案和解析</summary>

1. 主键
2. 连接用的外键
3. WHERE 里和常数比
4. ORDER BY 排序
5. 不用建

Drink_Name 只是显示出来，不参加查找。

</details>

<a id="idx-02"></a>

### idx-02　哪一栏最不该建索引

`选择` `难度 ★★` `index`

哪一栏建索引最没有用？

- **A.** 有 50 万个不同值的 Order_No
- **B.** 经常用来连接的 Cust_No
- **C.** 只有 "Y" 和 "N" 两种值的 Is_Active
- **D.** 经常用来筛选的 Order_Date

<details><summary>答案和解析</summary>

**C**

只有两种值，查 "Y" 会指向一半的行，跳来跳去不如直接扫一遍。

</details>

<a id="idx-03"></a>

### idx-03　给一条 SQL 选索引

`简答` `5 分` `难度 ★★` `index`

Consider TRUCK(Truck_ID, Depot_ID, Plate, Load_Limit) and DEPOT(Depot_ID, Depot_Name, District), and a query that runs very often:
SELECT D.Depot_Name, T.Plate FROM DEPOT D, TRUCK T WHERE D.Depot_ID = T.Depot_ID AND T.Load_Limit > 5 ORDER BY D.Depot_Name;
On which columns should indexes be created? Give a reason for each. (5 marks)

<details><summary>中文翻译</summary>

有一条经常运行的查询（如上）。应该在哪些栏上建索引？每一栏说明理由。

</details>

<details><summary>提示 1：用什么</summary>

主 · 连 · 找 · 排，四样各找一个。

</details>

<details><summary>参考答案</summary>

An index is a separate table that shows where the rows are, so the DBMS can find them quickly.
- DEPOT.Depot_ID: primary key, used in the join.
- TRUCK.Depot_ID: foreign key used in the join.
- TRUCK.Load_Limit: compared with a value in WHERE (search field).
- DEPOT.Depot_Name: used in ORDER BY.

</details>

<details><summary>得分点</summary>

- 1 分｜先说索引是什么
- 1 分｜DEPOT.Depot_ID：主键 / 连接
- 1 分｜TRUCK.Depot_ID：连接用的外键
- 1 分｜TRUCK.Load_Limit：WHERE 里和常数比
- 1 分｜DEPOT.Depot_Name：ORDER BY

</details>

<a id="den-01"></a>

### den-01　反规范化是什么

`选择` `难度 ★` `denorm`

哪一句说的是反规范化（denormalization）？

- **A.** 把大表拆成很多小表，消除重复
- **B.** 故意把已经拆开的表合回一部分，换取更快的查询
- **C.** 删掉不用的旧数据
- **D.** 忘了做规范化

<details><summary>答案和解析</summary>

**B**

关键词是“故意”和“换速度”。拆表是规范化；忘了做不叫反规范化。

</details>

<a id="den-02"></a>

### den-02　哪种情况适合

`选择` `难度 ★★` `denorm`

哪个栏最适合重复存一份（反规范化）？

- **A.** 每分钟都在变的库存数量
- **B.** 几乎不变、每次显示订单都要用到的客户姓名
- **C.** 从来没人查的备注
- **D.** 每个人都不同的密码

<details><summary>答案和解析</summary>

**B**

读得多、改得少才划算。经常变的数据重复存，很快就会不一致。

</details>

<a id="den-03"></a>

### den-03　首页太慢

`简答` `5 分` `难度 ★★` `denorm`

MovieBox shows its film list two million times a day. Each time, the query joins FILM(Film_ID, Title, Director_ID) with DIRECTOR(Director_ID, Director_Name). A developer suggests storing Director_Name in FILM as well. (a) What is this change called? (1 mark) (b) Give one benefit and two costs. (3 marks) (c) Would you do the same for a table that changes every minute but is rarely read? Why? (1 mark)

<details><summary>中文翻译</summary>

MovieBox 的电影列表一天显示两百万次，每次都要把 FILM 和 DIRECTOR 连起来。开发人员建议在 FILM 里也存导演姓名。(a) 这叫什么？(b) 一个好处、两个代价。(c) 如果一张表每分钟都在改、却很少有人看，你会这样做吗？

</details>

<details><summary>提示 1：用什么</summary>

读很多、改很少，才划算。

</details>

<details><summary>参考答案</summary>

(a) Denormalization: FILM is deliberately left below 3NF.
(b) Benefit: the list needs no join, so it is faster. Costs: the same name is stored many times and takes more storage; if a director's name is corrected in one row but not in the others, the data becomes inconsistent.
(c) No. The table is read rarely, so there is little time to save, and every update would have to change many copies.

</details>

<details><summary>得分点</summary>

- 1 分｜(a) 反规范化
- 1 分｜(b) 不用连表，更快
- 2 分｜(b) 重复占空间；可能不一致
- 1 分｜(c) 不会：读得少、改得多，不划算

</details>

<a id="cloud-01"></a>

### cloud-01　IaaS、PaaS、SaaS

`分类` `难度 ★★` `arch-cloud`

可选：IaaS / PaaS / SaaS

1. 租一台虚拟机，自己装操作系统和数据库
2. 把写好的网站代码上传，平台负责运行和扩容
3. 用浏览器打开就能用的网上文档
4. 租硬盘空间存备份，格式和软件自己决定
5. 公司每人每月付费使用现成的客户管理系统

<details><summary>答案和解析</summary>

1. IaaS
2. PaaS
3. SaaS
4. IaaS
5. SaaS

问一句“我还要自己管什么？”操作系统都要自己管 → IaaS；只管自己的代码 → PaaS；什么都不用管 → SaaS。

</details>

<a id="cloud-02"></a>

### cloud-02　三层架构

`选择` `难度 ★★` `arch-cloud`

三层架构里，“会员打 9 折”这条规则应该写在哪里？

- **A.** 每台电脑的浏览器里
- **B.** 应用服务器
- **C.** 硬盘
- **D.** 打印机

<details><summary>答案和解析</summary>

**B**

业务规则属于处理层。写在每台客户端里，改一次折扣要更新所有电脑。

</details>

<a id="cloud-03"></a>

### cloud-03　三家店，三种租法

`简答` `6 分` `难度 ★★` `arch-cloud`

Three shops move to the cloud. Shop 1 rents virtual machines and installs its own database server on them. Shop 2 uploads its order-processing code to a ready platform. Shop 3 stops its own system and uses a ready-made shop website by subscription. For each shop, name the cloud service model and say which layer (presentation, processing or storage) the shop no longer runs on its own hardware. (6 marks)

<details><summary>中文翻译</summary>

三家店搬上云。1 号租虚拟机，自己在上面装数据库服务器；2 号把处理订单的程序放到现成的平台上；3 号停掉自己的系统，按月订一个做好的开店网站。每家用的是哪种云服务，哪一层不再放在自己的机器上？

</details>

<details><summary>提示 1：用什么</summary>

租机器 / 租平台 / 租软件。

</details>

<details><summary>参考答案</summary>

Shop 1 uses IaaS: the storage layer (database server) runs on rented machines, but the shop still installs and maintains the DBMS. Shop 2 uses PaaS: the processing layer runs on the provider's platform, and the shop looks after only its code. Shop 3 uses SaaS: all three layers are run by the provider, and the shop only uses a browser.

</details>

<details><summary>得分点</summary>

- 1 分｜1 号 IaaS
- 1 分｜存储层在租来的机器上，DBMS 还是自己管
- 1 分｜2 号 PaaS
- 1 分｜处理层在平台上，只管程序
- 1 分｜3 号 SaaS
- 1 分｜三层都由供应商管，自己只用浏览器

</details>

<a id="multi-01"></a>

### multi-01　为什么另建一个库

`分类` `难度 ★` `multi-db`

可选：用途不同 / 速度 / 地点 / 安全

1. 年度分析一跑就让收银变慢，所以另建数据仓库
2. 北京分店断网时也要能收银
3. 工资只有人事部能进
4. 一台机器扛不住，把订单分到三台

<details><summary>答案和解析</summary>

1. 用途不同
2. 地点
3. 安全
4. 速度

第一条既提到慢也提到分析，重点是两种工作性质不同（写业务和做分析），所以归用途。

</details>

<a id="multi-02"></a>

### multi-02　好几个数据库的代价

`选择` `难度 ★★` `multi-db`

公司建了好几个数据库之后，最需要多做的一件事是什么？

- **A.** 取消所有主键
- **B.** 在各库之间同步和整合数据，避免不一致
- **C.** 改用 Excel
- **D.** 停止备份

<details><summary>答案和解析</summary>

**B**

数据又分散了，不同步就会回到“改了一份忘了另一份”。

</details>

<a id="rag-01"></a>

### rag-01　RAG 先做什么

`选择` `难度 ★` `rag`

RAG 收到一个问题后，第一步是什么？

- **A.** 重新训练模型
- **B.** 让模型直接回答
- **C.** 从资料库里找出最相关的几段
- **D.** 建一张知识图谱

<details><summary>答案和解析</summary>

**C**

R 是 Retrieval（检索）。先找资料，再让模型照着写。它不改模型本身。

</details>

<a id="rag-02"></a>

### rag-02　哪一种 RAG

`分类` `难度 ★★` `rag`

可选：RAG（向量） / Graph RAG / Hybrid RAG

1. 把问题变成向量，找意思最近的段落
2. 沿着“供应、装在、放在”的线一步步走
3. 同时用向量检索和图检索
4. 容易漏掉散在几份文件里的联系
5. 只剩点和线，丢了原文细节

<details><summary>答案和解析</summary>

1. RAG（向量）
2. Graph RAG
3. Hybrid RAG
4. RAG（向量）
5. Graph RAG

弱点也要记：向量漏关系，图丢细节，两样一起用就是为了互相补。

</details>

<a id="rag-03"></a>

### rag-03　选哪种

`选择` `难度 ★★` `rag`

问题：“如果供应商 A 停产，哪些门店会受影响？”答案要跨三份文件一步步推。用哪种最合适？

- **A.** 直接问模型，不给资料
- **B.** 只用向量检索
- **C.** 用 Graph RAG 或 Hybrid RAG
- **D.** 把温度调高

<details><summary>答案和解析</summary>

**C**

这是一连串关系，没有哪一段文字单独像这个问题，向量检索容易漏。

</details>

<a id="rag-04"></a>

### rag-04　解释三种 RAG

`简答` `6 分` `难度 ★★` `rag`

Explain RAG, Graph RAG and Hybrid RAG. State one weakness of each of the first two. (6 marks)

<details><summary>中文翻译</summary>

解释 RAG、Graph RAG 和 Hybrid RAG，并说出前两种各一个弱点。

</details>

<details><summary>提示 1：用什么</summary>

每种写：怎么做 + 弱点。Hybrid 要写它补了谁的短处。

</details>

<details><summary>参考答案</summary>

RAG (Retrieval-Augmented Generation) first retrieves related passages, then the LLM answers from them. Documents are cut into chunks, turned into vectors and kept in a vector database. This reduces hallucination. Weakness: it may miss facts spread over several documents.
Graph RAG stores things and their relationships in a knowledge graph and follows the links. Weakness: it may lose the detail in the original text.
Hybrid RAG uses vector search and graph search together, so each covers the other's weakness.

</details>

<details><summary>得分点</summary>

- 1.5 分｜RAG：先检索再生成
- 1 分｜小段、向量、向量数据库
- 1 分｜RAG 的弱点：漏掉跨文件的联系
- 1 分｜Graph RAG：知识图谱，顺着关系找
- 0.5 分｜Graph RAG 的弱点：丢细节
- 1 分｜Hybrid：两种一起，互相补短

</details>

