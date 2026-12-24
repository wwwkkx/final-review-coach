# Design SSD：系统里面谁叫谁
<!-- topic: design-ssd | min: 90 -->

这是分量最重的一张图。它把分析 SSD 的黑盒打开，用的就是 first-cut DCD 里的类和箭头。

## 第一步：输入走进来

外层照抄分析 SSD。每一条输入都走同一条路：**参与者 → 页面 → 控制器**，名字和参数不变。然后控制器新建起点对象。

![第一步](../img/ds-1.svg)

新建对象写 `aCust:=createCustomer(customerID)`，箭头指向**方框**，方框画在新建的那一行，不画在顶上。

## 第二步：对象去找自己的 DA

刚新建的 aCust 只知道一个编号，姓名还在数据库里。它叫 `:CustomerDA` 去拿：

![第二步](../img/ds-2.svg)

返回用虚线，**谁问的就回给谁**，一层一层回到参与者。

## 第三步：顺着 first-cut 的箭头往下走

谁来新建 Ticket？看箭头：Customer → Ticket，所以由 aCust 新建，不是控制器。谁来新建 TicketLine？Ticket → TicketLine，由 aTicket 新建。

![完整的 design SSD](../img/ds-fixit.svg)

## 线上写什么：只有五种

| 情况 | 写法 | 例子 |
|---|---|---|
| 外层输入 | 照抄分析 SSD | `addDevice(serviceCode, deviceModel)` |
| 新建对象 | `aX:=createXxx(…)` | `aLine:=createTicketLine(…)` |
| 叫已有的对象做事 | 动词名词() | `usePart()` |
| 叫 DA | 拿 get、新存 insert、改 update | `insertTicket(aTicket)` |
| 返回（虚线） | 只写资料 | `ticketNo` |

## 三个最常丢分的地方

**一、先拿资料，再画 Alt。** Alt 的条件是 `[partsLeft = 0]`，要先知道 partsLeft 才能判断。所以 `getServiceInfo` 和它的返回在 Alt 框**上面**。

**二、改了就要存。** 案例说“配件减一”，对象自己改完（`usePart()`）还要叫 DA 存（`updateService(aServ)`）。两条都要有。

**三、系统生成的编号从 insert 返回。** ticketNo 是存进数据库时才产生的：`insertTicket(aTicket)` 的虚线带回 `ticketNo`。

> [!TIP]
> 动笔前先数列：参与者 1 + 页面 1 + 控制器 1 + 每个领域对象 1 + 每个 DA 1。纸横过来放，每个 DA 紧挨着它的对象。Loop 和 Alt 的框在左边先留 1 厘米。

> [!IMPORTANT]
> 得分点：外层对话齐全；页面、控制器、对象、DA 都有；对象之间的消息顺着箭头；实线虚线、`:=`、框的写法对。
