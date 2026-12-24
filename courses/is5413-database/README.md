<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# IS5413 数据库管理系统

从一段业务描述画出 ER 图，变成规范的关系表，再用 SQL 把答案查出来。零基础也能从第 1 天开始。

**我们复习时按这个题型结构练**：2 小时闭卷，四大题各 25 分：概念解释、ER/EER 建模、逻辑设计（转表、函数依赖、3NF）、手写 SQL

[练习册](exercises.md)（80 题） · [背诵卡](memo.md)（8 张） · [模考 1：电影基金 · 网上书店 · 陶艺工作室](mock-1.md) · [模考 2：手作展 · 培训中心 · 外卖平台](mock-2.md) · [练习用数据库](databases.md)

## 复习计划

| 天 | 主题 | 约 | 讲解 | 练习 | 背诵 |
|---|---|---|---|---|---|
| 1 | 数据库是什么 + 实体和属性 | 150 分钟 | [从一堆文件到一个数据库](lessons/01-why-database.md)<br>[实体和属性：先找“东西”，再找“东西的特点”](lessons/02-entity-attribute.md) | [db-01](exercises.md#db-01)、[db-02](exercises.md#db-02)、[db-03](exercises.md#db-03) 等 11 题 | [数据库方法的 5 个好处](memo.md#m-benefit) |
| 2 | 关系的“几对几” + SQL 入门 | 170 分钟 | [关系和“几对几”：看懂并画出鸦脚](lessons/03-cardinality.md)<br>[SQL 入门：SELECT 一步一步加](lessons/08-sql-select.md) | [card-01](exercises.md#card-01)、[card-02](exercises.md#card-02)、[card-03](exercises.md#card-03) 等 12 题 | — |
| 3 | EER 超类子类 + 从文字画图 | 180 分钟 | [超类和子类：共同的放上面，特有的放下面](lessons/04-eer.md)<br>[从一段英文描述画出 ER 图：五步](lessons/05-draw-er.md) | [eer-01](exercises.md#eer-01)、[eer-02](exercises.md#eer-02)、[eer-03](exercises.md#eer-03) 等 7 题 | [数据库方法的 5 个好处](memo.md#m-benefit) |
| 4 | ER 图变成关系表 + 多表连接 | 180 分钟 | [ER 图变成关系表：主键、外键和八条规则](lessons/06-map-to-tables.md)<br>[多表连接：把两张表的行配成对](lessons/10-sql-join.md) | [key-01](exercises.md#key-01)、[key-02](exercises.md#key-02)、[key-03](exercises.md#key-03) 等 13 题 | [为什么公司还要建好几个数据库](memo.md#m-multi) |
| 5 | 函数依赖和三个范式 | 170 分钟 | [函数依赖和三个范式：把一张乱表拆干净](lessons/07-normalization.md) | [fd-01](exercises.md#fd-01)、[fd-02](exercises.md#fd-02)、[fd-03](exercises.md#fd-03) 等 8 题 | [两种坏依赖 + 三个范式](memo.md#m-nf)<br>[数据库方法的 5 个好处](memo.md#m-benefit)<br>[为什么公司还要建好几个数据库](memo.md#m-multi) |
| 6 | 分组、子查询、视图 | 190 分钟 | [聚合和分组：“每个……有多少”](lessons/09-sql-group.md)<br>[子查询、UNION 和视图](lessons/11-sql-sub-view.md) | [agg-01](exercises.md#agg-01)、[agg-02](exercises.md#agg-02)、[agg-03](exercises.md#agg-03) 等 14 题 | [为什么建视图，视图怎么加强安全](memo.md#m-view)<br>[两种坏依赖 + 三个范式](memo.md#m-nf) |
| 7 | 索引、反规范化、云、RAG | 170 分钟 | [索引和反规范化：怎样让查询变快](lessons/12-index-denorm.md)<br>[客户端/服务器、云，以及为什么要好几个数据库](lessons/13-cloud-multi.md)<br>[RAG、Graph RAG、Hybrid RAG：数据库怎样帮大模型少胡说](lessons/14-rag.md) | [idx-01](exercises.md#idx-01)、[idx-02](exercises.md#idx-02)、[idx-03](exercises.md#idx-03) 等 15 题 | [给一条 SQL，在哪些栏建索引](memo.md#m-index)<br>[为什么不把所有表都做到 3NF](memo.md#m-denorm)<br>[客户端/服务器架构怎样放进云](memo.md#m-cloud)<br>[RAG、Graph RAG、Hybrid RAG](memo.md#m-rag) |
| 8 | 模考 1 + 对照得分点自己批 | 180 分钟 | — | [模考 1：电影基金 · 网上书店 · 陶艺工作室](mock-1.md) | [为什么建视图，视图怎么加强安全](memo.md#m-view)<br>[数据库方法的 5 个好处](memo.md#m-benefit)<br>[为什么公司还要建好几个数据库](memo.md#m-multi)<br>[两种坏依赖 + 三个范式](memo.md#m-nf) |
| 9 | 只补错题：薄弱点 + 全部默写 | 150 分钟 | — | — | [为什么建视图，视图怎么加强安全](memo.md#m-view)<br>[数据库方法的 5 个好处](memo.md#m-benefit)<br>[为什么公司还要建好几个数据库](memo.md#m-multi)<br>[两种坏依赖 + 三个范式](memo.md#m-nf)<br>[给一条 SQL，在哪些栏建索引](memo.md#m-index)<br>[为什么不把所有表都做到 3NF](memo.md#m-denorm)<br>[客户端/服务器架构怎样放进云](memo.md#m-cloud)<br>[RAG、Graph RAG、Hybrid RAG](memo.md#m-rag) |
| 10 | 模考 2 | 180 分钟 | — | [模考 2：手作展 · 培训中心 · 外卖平台](mock-2.md) | — |

每天的顺序都一样：先重做上次错的题，再看新讲解，再做题，最后默写学过的背诵卡。
