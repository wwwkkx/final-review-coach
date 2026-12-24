# 活动图：谁先做，谁后做
<!-- topic: activity | min: 50 -->

## 七个零件

**活动图**（activity diagram）把一个用例从头到尾画成步骤。

| 零件 | 样子 | 什么时候用 |
|---|---|---|
| 泳道 swimlane | 竖着的大格 | 每个参与者一格，系统一格 |
| 起点、终点 | 实心圆、圈里有实心圆 | 各一个，不能漏 |
| 动作 | 圆角方框 | 写具体动作：Enter service code |
| 箭头 | 实线箭头 | 下一步 |
| 判断 | 菱形 | 出来的每条线都写条件，放在方括号里 |
| 合并 | 还是菱形 | 分开的路重新合成一条 |
| 同步条 synchronization bar | 粗横线 | 同时做几件事，或圈住“每一个都重复” |

## 从案例到图：Open repair ticket

一句话一句话地拆，先问**谁做**，再问**做什么**：

1. the clerk scans the customer's QR code → Clerk 格：Scan customer's QR code
2. the system shows the name and opens a new ticket → System 格
3. **For each** device → 画一根粗条，旁边写 For each device
4. the clerk enters the service code and the device model → Clerk 格
5. the system shows the service name and the price → System 格
6. **If** no spare part is left … **Otherwise** … → 菱形，两条线
7. 两条路做完，都走到下面那根粗条 End for each → 终点

![Open repair ticket](../img/act-fixit.svg)

> [!WARNING]
> 菱形分出去的**两条路都要接到 End for each 那根条上**。只有一条接过去，或者另一条自己绕回上面，是最常丢的一分。

## 重复的另一种画法

用菱形问“还有吗”，有就绕回去，也看得懂：

![菱形绕回](../img/act-diamond.svg)

两种画法选一种，从头到尾用同一种。

## 条件要写全

`[under 18]` 和 `[over 18]` 漏了正好 18 岁的人。写成 `[under 18]` 和 `[18 or over]`，每一种情况都有路走。

> [!IMPORTANT]
> 得分点：参与者的格子对；步骤齐全、次序对；起点、终点、菱形、条件、同步条写法对。动作不要只写 Info，要写 Show name and phone。
