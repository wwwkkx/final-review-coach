# First-cut DCD：挑类、抄属性、画导航箭头
<!-- topic: first-cut | min: 60 -->

**First-cut**（第一版）**DCD** 只为**一个用例**画。三步：

## 第一步：挑类

做 Open repair ticket 时会碰到哪些类？Customer（扫码）、Ticket（新开）、TicketLine（每台一行）、Service（查价格、减配件）。Technician 是以后才派的，这个用例用不到，不画。

再加一个控制器：`«controller» TicketHandler`。

## 第二步：抄属性

把领域类图里的属性**全部照抄**，每个前面加 `-`（私有，外面不能直接改），后面加类型：

`-customerID: String`　`-price: Double`　`-partsLeft: Integer`　`-openDate: Date`

方框画三格：名字、属性、方法。方法那一格先空着，最后一课再填。

## 第三步：画导航箭头

**导航箭头**（navigation visibility）表示“做这件事时，从谁走到谁”。跟着用例走一遍：

![first-cut DCD](../img/fc-fixit.svg)

1. **控制器 → 起点**。参与者输入的编号能先找到谁，谁就是起点。
   - 输入 customerID → Customer 是起点
   - 输入 serviceCode → Service 也是起点。起点可以有两个。
2. **主人 → 属于它的**。没有客人就没有这张单：Customer → Ticket
3. **整张 → 明细**。Ticket → TicketLine

> [!TIP]
> 有一条线两头都是“很多”或“一个”分不清方向时，问：**没有甲，乙还会存在吗？** 不会，就是甲 → 乙。

## 什么时候箭头反过来

客人来还租的相机，柜台只扫相机编号。系统最先找到的是“这台相机还没还的那一行” RentalLine，再从那一行走到 Equipment。所以是 Handler → RentalLine → Equipment，从明细往外走。

方向由**这个用例从哪里开始**决定，不是固定的。

> [!WARNING]
> 控制器**只指起点**。常见错误是控制器要谁的资料就连谁，结果每个类都有一条线从控制器出来。画完检查：每个类都连上了吗？控制器出来的线，是不是只有输入编号直接找到的那几个？

> [!IMPORTANT]
> 导航图上**不写多重性**。得分点：类齐、属性有 `-` 和类型、箭头方向对、有控制器、写法对。
