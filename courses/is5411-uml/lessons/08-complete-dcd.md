# Complete DCD：把方法填进第三格
<!-- topic: complete-dcd | min: 35 -->

最后一张最机械，也最容易拿满分。

## 一条规则

> **箭头尖指到哪个类，那条实线消息就是哪个类的方法。**

在 design SSD 上，一列一列看指向它的实线：

| 列 | 指向它的实线 | 写进第三格 |
|---|---|---|
| :TicketHandler | openTicket、addDevice | `+openTicket(customerID)`、`+addDevice(serviceCode, deviceModel)` |
| aCust:Customer | createCustomer、addTicket、addLine | 三个都写 |
| aTicket:Ticket | createTicket、addLine | 两个都写 |
| aServ:Service | createService、usePart | 两个都写 |
| aLine:TicketLine | createTicketLine | 一个 |

`+` 表示公开，别的对象可以叫它。新建消息也算方法，写的时候去掉前面的 `aCust:=`。

![complete DCD](../img/cdc-fixit.svg)

## 四样东西不写

- **DA**：`:CustomerDA` 不画进这张图，指向它的消息也不写
- **页面**：不画
- **返回**：虚线不是方法
- first-cut 的类、属性、箭头：**原样不动**，只加第三格

> [!WARNING]
> 方法归**被叫的那个类**，不是发消息的类。`getCustomerInfo` 是 aCust 发出去的，箭头尖在 CustomerDA，所以它不是 Customer 的方法。

> [!IMPORTANT]
> 自己的 design SSD 是什么样，complete DCD 就怎么写。两张图对得上，就有分。
