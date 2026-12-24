# 分析 SSD：人给什么，系统回什么
<!-- topic: ssd | min: 45 -->

## 把系统当成一个黑盒

**系统顺序图**（system sequence diagram，SSD）只有两列：左边是参与者，右边是 `:System`。时间从上往下走。这时还不管系统里面怎么做。

![Open repair ticket 的分析 SSD](../img/ssd-fixit.svg)

| 零件 | 画法 |
|---|---|
| 输入 | 实线箭头，`动词名词(参数)`，例如 `openTicket(customerID)` |
| 返回 | 虚线箭头，只写资料：`name, ticketNo` |
| 重复 | `Loop` 框，写条件 `[for each device]` |
| 二选一 | `Alt` 框，中间一条虚线，两半各写条件 |
| 有才做 | `Opt` 框，只有一半 |

## 从活动图来：只看穿过边界的箭头

活动图里，从 Clerk 格走到 System 格的箭头 → 输入；从 System 走回 Clerk 的 → 返回。系统自己在里面做的检查、计算、减库存，**不画**。

## 括号里只放手上有的

前台手上有什么？客人的二维码、服务代码、机型。所以：

- `openTicket(customerID)` ✔
- `openTicket(customerID, ticketNo)` ✘ 单号是系统刚生成的，前台不可能先知道。它应该写在返回那条虚线上。

> [!TIP]
> 问自己：这个资料是谁先知道的？人先知道 → 参数；系统先知道 → 返回。

## Alt 还是 Opt

- 两种情况**都有事发生**（缺配件 → 显示消息；有配件 → 显示价格）→ `Alt`
- 只有一种情况有事，另一种什么都不做（是会员 → 打折，不是 → 照旧）→ `Opt`

> [!WARNING]
> 只有重复的部分放进 Loop。扫二维码只做一次，放在框外面。
