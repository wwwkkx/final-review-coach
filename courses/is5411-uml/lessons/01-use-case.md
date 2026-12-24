# 一个案例，一条链：考的是什么，用例图怎么画
<!-- topic: exam-map, use-case | min: 45 -->

## 系统分析在做什么

有人开了一家手机维修店 **FixIt**，前台现在用纸登记。老板想换成一个系统。动手写程序之前，要先弄清楚三件事：谁会用它、用它做什么、它要记住哪些资料。把这些画成大家都看得懂的图，就是这门课。

下面这一段案例会一直用到最后一课：

> FixIt is a phone repair shop. A customer registers once at the counter; the clerk records the name, phone and e-mail, and the system gives a customer ID. To hand in devices, the clerk scans the customer's QR code; the system shows the customer's name and opens a new repair ticket with a ticket number and today's date. For each device, the clerk enters the service code and the device model, and the system shows the service name and the price. If no spare part is left for that service, the system shows "out of parts" and the clerk goes on with the next device. Otherwise the system adds a line to the ticket with the device model and the agreed price, and reduces the number of parts left by one. Later the manager assigns one technician to each ticket. At the end of each month the manager prints a report.

> [!NOTE]
> 中文：客人第一次来先登记，前台记姓名、电话、电邮，系统给客户编号。交机器时，前台扫客人的二维码，系统显示姓名，开一张新的维修单（单号、今天日期）。每一台机器，前台输入服务代码和机型，系统显示服务名和价格。这项服务的配件用完了，就显示“缺配件”，接着处理下一台；否则在维修单里加一行（机型、谈好的价钱），剩余配件减一。之后经理给每张单派一位技师。每月底经理打印报表。

## 一条链：每张图都从上一张图来

![一条链](../img/chain.svg)

**DCD** 是 design class diagram，设计类图；**SSD** 是 system sequence diagram，系统顺序图。考试通常给一段案例，让你画其中几张，不用一次记住，后面每课画一张。

| 图 | 回答的问题 |
|---|---|
| 用例图 use case diagram | 谁用系统做什么？ |
| 活动图 activity diagram | 做这件事分几步，谁做哪一步？ |
| 领域类图 domain class diagram | 系统要记住哪些东西？ |
| 分析 SSD | 人给系统什么，系统回什么？ |
| first-cut DCD | 做这个用例要用到哪些类，从谁走到谁？ |
| design SSD | 系统里面的对象怎么一个叫一个？ |
| complete DCD | 每个类要有哪些方法？ |

## 用例：小，但做完了有意义

**用例**（use case）是一个人、在一个地方、一次做完，而且做完就有结果的一件事。

- “开维修单”：前台一次做完，多了一张单。✔
- “输入电话号码”：太小，只是其中一步。✘
- “管理整家店”：太大，不是一次做完的。✘

名字写成**动词 + 名词**：Register customer、Open repair ticket。

## 用例图只有四样东西

![FixIt 用例图](../img/uc-fixit.svg)

1. **参与者**（actor）：真正操作系统的人，画小人。客人站在柜台前，但按键的是前台，所以参与者是 Clerk。
2. **用例**：椭圆，里面写动词 + 名词。
3. **系统边界**（system boundary）：大方框，用例在里面，人在外面。
4. **连线**：谁做就连谁。

几个用例都要先做同一步，就把那一步抽出来，用虚线箭头 `«includes»` 指过去。下图读作“Book visit 包含 Verify patient”：

![includes](../img/uc-includes.svg)

> [!WARNING]
> 箭头从**大的**指向**被包含的**那一步，别画反。

> [!IMPORTANT]
> 得分点：边界、参与者在外面、动词 + 名词、连线正确。
