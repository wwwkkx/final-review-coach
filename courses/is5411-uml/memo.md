<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 系统分析与设计　背诵卡

粗体是得分词。先看中文讲解弄懂，再合上写英文。

<a id="m-act"></a>

## 活动图 5 条

题目这样问：*What must an activity diagram with swimlanes show?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Swimlanes**: one for each actor and one for the system. | 泳道：每个参与者一格，系统一格 | 谁做的动作就放在谁的格里 |
| **Start and end points**: one filled circle and one bull's-eye. | 起点和终点各一个 | 最容易漏的一分 |
| **Decision**: a diamond, with a condition in [ ] on every outgoing line. | 菱形出来的每条线都写条件 | 所有情况都要有路走 |
| **Synchronization bars**: For each … / End for each. | 重复用上下两根同步条 | 也可以用菱形绕回，选一种用到底 |
| **Merge**: all branches meet again before the next step. | 分开的路要汇合 | 在循环里就汇到 End for each 那根条 |

怎么记：格 · 头 · 菱 · 条 · 汇

<a id="m-class"></a>

## 领域类图 5 条

题目这样问：*How do you decide what goes into a domain class diagram?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **A class** is something the system must remember, with several attributes and many instances. | 类：要记住、有几项资料、有很多个 | 三个都是“对”才画 |
| **An attribute** is one value, such as status or category. | 一个值是属性 | 状态有三种取值也只是一个属性 |
| **Multiplicity** is written at the other end of the line. | 多重性写在对面那一头 | 问“一位客人几张单”，写在 Ticket 旁边 |
| **0..1 or 0..*** when it happens later. | “之后才有”的，最少是 0 | 例如之后才派技师 |
| **Association class**: data that belongs to the pair. | 资料属于“这两个碰在一起”，用关联类 | 例如选课的成绩 |

怎么记：记 · 值 · 对 · 晚 · 中

<a id="m-ssd"></a>

## 分析 SSD 4 条

题目这样问：*What are the rules of an analysis SSD?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Input**: solid arrow, verbNoun(parameters). | 输入：实线，动词名词(参数) | 名字连写，带括号 |
| **Output**: dashed arrow, data only. | 返回：虚线，只写资料 |  |
| **Parameters** are only what the actor already has. | 括号里只放参与者手上有的 | 系统生成的编号写在返回上 |
| **Loop / Alt / Opt**: repeat, two cases, one case. | 重复 / 两种都有事 / 只有一种有事 | 系统自己的检查和计算不画 |

怎么记：进 · 出 · 手 · 框

<a id="m-fc"></a>

## First-cut DCD 5 条

题目这样问：*How do you draw a first-cut design class diagram?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Choose** only the classes used in this use case, plus a controller. | 只挑这个用例用到的类，加控制器 |  |
| **Copy** all attributes as -name: Type. | 属性全部照抄：-名字: 类型 | 方法那一格空着 |
| **Controller → starting class**: the one found by the ID that the actor enters. | 控制器只指起点，起点可以有两个 |  |
| **Owner → what it owns**. | 主人指向属于它的 | 没有甲就没有乙，就是甲 → 乙 |
| **Whole → detail**. | 整张指向明细 | 从明细开始的用例，箭头反过来 |

怎么记：挑 · 抄 · 起 · 主 · 细

<a id="m-ds"></a>

## Design SSD 6 条

题目这样问：*What are the rules of a design SSD?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Every input** goes actor → page → controller. | 每条输入：参与者 → 页面 → 控制器 | 名字和参数照抄分析 SSD |
| **Create along the arrows**: aX:=createXxx(…). | 新建顺着 first-cut 的箭头 | 箭头指向方框，方框画在那一行 |
| **Each object asks its own DA**: get / insert / update. | 每个对象找自己的 DA | 领域对象不直接碰数据库 |
| **Get the data before the Alt frame**. | 先拿资料，再画 Alt | 条件要用的资料得先回来 |
| **Change, then update**: object.change() + DA update(object). | 改完要存 | 案例写“减一、标记、改状态”时 |
| **Return** to the one who asked, step by step. | 返回一层层回去 | 系统生成的编号从 insert 返回 |

怎么记：进 · 建 · 找 · 先 · 存 · 回

<a id="m-cdc"></a>

## Complete DCD 3 条

题目这样问：*How do you complete the design class diagram?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **A method belongs to the class at the arrowhead**. | 箭头尖指到谁，就是谁的方法 | 不是发消息的那个 |
| **+method(parameters)**, create messages included. | 写 +方法(参数)，新建也算 | 去掉前面的 aX:= |
| **Not included**: data access classes, pages and returns. | DA、页面、返回都不写 | 属性和箭头原样不动 |

怎么记：尖 · 加 · 免

