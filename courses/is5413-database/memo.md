<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 数据库管理系统　背诵卡

粗体是得分词。先看中文讲解弄懂，再合上写英文。

<a id="m-benefit"></a>

## 数据库方法的 5 个好处

题目这样问：*What goes wrong when every department keeps its own files, and how does a database help?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Program-data independence**: when the data structure changes, the programs need not change. | 程序和数据独立：结构改了，程序不用跟着改 | 数据的说明存在数据库里，不写死在每个程序里 |
| **Controlled redundancy**: each fact is stored in one place as far as possible. | 冗余受控：每个事实尽量只存一处 | 不是完全没有重复，外键就是必要的重复 |
| **Better consistency**: update once, and every user sees the same value. | 更一致：改一次，大家看到的都一样 | 它是上一条带来的结果 |
| **Easier data sharing**: all departments use the same data, with their own access rights. | 好共享：各部门用同一份数据，各有各的权限 | 写上权限更完整 |
| **Less program maintenance**: less time is spent on fixing old programs. | 维护少：不用老修旧程序 | 它是第一条带来的结果 |

怎么记：独 · 冗 · 致 · 享 · 护

<a id="m-multi"></a>

## 为什么公司还要建好几个数据库

题目这样问：*When is one database not enough?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Different jobs**: an operational database for daily work, a **data warehouse** for decisions. | 用途不同：日常业务一个库，做决策用数据仓库 | 两种工作放一起会互相拖慢 |
| **Different users**: a small team may need only its own small database. | 使用者不同 |  |
| **Performance**: the workload is split over several servers. | 更快：工作量分开 |  |
| **Location**: each branch keeps a local database and works even when the network is down. | 地点：分店有本地库，断网也能用 |  |
| **Security**: sensitive data is kept in a separate database. | 安全：敏感资料单独放 | 例如工资 |

怎么记：活 · 人 · 快 · 地 · 密

<a id="m-view"></a>

## 为什么建视图，视图怎么加强安全

题目这样问：*What is a view for, and how does it hide data?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| A view is a **virtual table** defined by a **SELECT** statement; it stores **no data** itself. | 视图是由一条 SELECT 定义的虚拟表，自己不存数据 | 先下定义 |
| It **simplifies queries**: users query the view, not a long join. | 简化查询 |  |
| It is always **up to date**, because the data comes from the base tables. | 总是最新 |  |
| Each user gets a **customised view** of the data. | 每人看自己需要的 |  |
| Security: a view **hides columns and rows** the user should not see. | 安全：藏栏、藏行 |  |
| Users are **granted access to the view, not to the base tables**. | 权限只给视图，不给基表 | 少了这句，藏了也没用 |

怎么记：虚 · 简 · 新 · 定 · 藏 · 权

<a id="m-nf"></a>

## 两种坏依赖 + 三个范式

题目这样问：*Define partial and transitive dependency. State the conditions for 1NF, 2NF and 3NF.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Partial dependency**: a non-key attribute depends on only **part of a composite primary key**. | 部分依赖：非主键栏只由复合主键的一部分决定 |  |
| **Transitive dependency**: a non-key attribute depends on **another non-key attribute**. | 传递依赖：非主键栏由另一个非主键栏决定 |  |
| **1NF**: every cell holds **a single value** and there is a primary key. | 每格一个值，有主键 |  |
| **2NF**: 1NF and **no partial dependency**. | 1NF + 没有部分依赖 |  |
| **3NF**: 2NF and **no transitive dependency**. | 2NF + 没有传递依赖 |  |

怎么记：一半是部分，非主键是传递

<a id="m-index"></a>

## 给一条 SQL，在哪些栏建索引

题目这样问：*On which columns should indexes be created to speed up this query? Give reasons.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| An index is a **separate table that shows where the rows are**, so the DBMS finds them quickly. | 索引是另外一张记位置的表 |  |
| The **primary key** of each table. | 每张表的主键 |  |
| **Foreign keys used in the join**. | 连接用的外键 | 写成 栏 = 栏 的 |
| Columns **compared with a value in WHERE**. | WHERE 里和常数比的栏 | 写成 栏 = 常数 的 |
| Columns in **ORDER BY** and **GROUP BY**. | 排序和分组的栏 |  |
| Not for **small tables**, columns with **few different values**, or very long text; every index **slows down updates**. | 小表、值种类少、很长的栏不建；索引会拖慢更新 |  |

怎么记：主 · 连 · 找 · 排，小少长空不要建

<a id="m-denorm"></a>

## 为什么不把所有表都做到 3NF

题目这样问：*Should we store this column twice to avoid a join?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Denormalization** means joining normalized tables back together **on purpose**. | 反规范化：故意把表合回去 |  |
| Benefit: **fewer joins**, so queries run faster. | 好处：少连接，更快 |  |
| Cost: **duplicated data** takes more storage. | 代价：重复存，占空间 |  |
| Risk: **inconsistency** and update anomalies may come back. | 风险：不一致、异常回来 |  |
| Example: keep **Cust_Name in ORDER**, so an order list needs no join with CUSTOMER. | 例子：ORDER 里多存客户名 | 题目写了 with an example 就一定要写 |

怎么记：定义 · 快 · 费 · 险 · 例

<a id="m-cloud"></a>

## 客户端/服务器架构怎样放进云

题目这样问：*Which cloud service model takes over which layer?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Client/server splits work into **presentation, processing and storage**. | 三种活：显示、处理、存储 |  |
| In a **three-tier** design, a thin client talks to an **application server**, which talks to a **database server**. | 三层：瘦客户端 → 应用服务器 → 数据库服务器 |  |
| **IaaS** rents hardware: the database server runs on virtual machines. | 租机器，数据库装在上面 |  |
| **PaaS** rents a ready platform: we only deploy our processing code. | 租环境，只放自己的代码 |  |
| **SaaS** rents finished software: users only need a browser. | 租软件，打开浏览器就用 |  |
| **Win-win**: customers pay for what they use; providers share machines among many customers. | 双赢：用多少付多少；机器分给很多客户 |  |

怎么记：I 管机器，P 管环境，S 管软件

<a id="m-rag"></a>

## RAG、Graph RAG、Hybrid RAG

题目这样问：*Explain RAG, Graph RAG and Hybrid RAG.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **RAG** (Retrieval-Augmented Generation) **retrieves** related passages first, then the LLM answers from them. | 先检索相关段落，再让模型照着回答 |  |
| Documents are cut into **chunks**, turned into **vectors** and kept in a **vector database**. | 切小段、变向量、存向量数据库 |  |
| It **reduces hallucination** and can use the latest company data. | 幻觉少，能用最新资料 |  |
| But similar passages may **miss facts spread over several documents**. | 弱点：散在几份文件里的事实会漏 |  |
| **Graph RAG** stores things and their **relationships** in a **knowledge graph** and follows the links. | 存成知识图谱，顺着关系找 |  |
| It may **lose the detail** in the original text. | 弱点：丢了原文细节 |  |
| **Hybrid RAG** uses **vector search and graph search together**, so each covers the other's weakness. | 两种一起用，互相补短 |  |

怎么记：像的段落 · 连的关系 · 两样都要

