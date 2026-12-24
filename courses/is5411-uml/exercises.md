<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 系统分析与设计　练习册

先做，再点开答案。写代码、手写 SQL、画图和简答题建议写在纸上，写完按得分点自己打分。

[一、用例和活动图](#sec-0) · [二、领域类图](#sec-1) · [三、分析 SSD 和三层](#sec-2) · [四、用例实现](#sec-3)

<a id="sec-0"></a>

## 一、用例和活动图

<a id="map-01"></a>

### map-01　哪张图回答哪个问题

`分类` `难度 ★` `exam-map`

可选：活动图 / 领域类图 / 分析 SSD / first-cut DCD / design SSD

1. 系统要记住哪些东西，它们之间几对几？
2. 做这件事分几步，哪一步是人做、哪一步是系统做？
3. 人输入什么，系统回什么？（系统里面不管）
4. 做这个用例，从哪个类走到哪个类？
5. 系统里面的对象，一个叫一个，按时间怎么发生？

<details><summary>答案和解析</summary>

1. 领域类图
2. 活动图
3. 分析 SSD
4. first-cut DCD
5. design SSD

前三张属于分析阶段，只说“要什么”；后两张属于设计阶段，说“系统里面怎么做”。

</details>

<a id="map-02"></a>

### map-02　外层从哪里来

`选择` `难度 ★` `exam-map`

画 design SSD 时，参与者和页面之间的那几条输入，应该从哪里来？

- **A.** 从领域类图的属性里挑
- **B.** 照抄分析 SSD 的输入，名字和参数不变
- **C.** 自己重新起名，越详细越好
- **D.** 从 complete DCD 里抄

<details><summary>答案和解析</summary>

**B**

分析 SSD 已经定好“人给什么”。design SSD 只是把黑盒打开，外面看到的不该变。complete DCD 是之后才画的。

</details>

<a id="uc-01"></a>

### uc-01　哪一个是用例

`选择` `难度 ★` `use-case`

牙科诊所的系统。哪一个适合当**用例**（use case）？

- **A.** 输入病人的电话号码
- **B.** 管理整间诊所
- **C.** 预约一次看诊（Book a visit）
- **D.** 服务器每天开机

<details><summary>答案和解析</summary>

**C**

用例由一个人一次做完，做完有结果。A 只是一步，B 太大，D 不是人在用系统做事。

</details>

<a id="uc-02"></a>

### uc-02　参与者是谁

`选择` `难度 ★` `use-case`

客人打电话来订位，**接待员**把资料输入系统。这个用例的参与者（actor）是谁？

- **A.** 客人
- **B.** 接待员
- **C.** 电话公司
- **D.** 餐厅老板

<details><summary>答案和解析</summary>

**B**

参与者是**真正操作系统**的人。客人只和接待员说话，没有碰系统。如果客人自己在网页上订位，参与者才是客人。

</details>

<a id="uc-03"></a>

### uc-03　«includes» 指向哪里

`选择` `难度 ★★` `use-case`

“下单”和“退货”都要先“登录”。虚线箭头 `«includes»` 怎么画？

- **A.** 从 Log in 指向 Place order 和 Return item
- **B.** 从 Place order、Return item 各画一条，指向 Log in
- **C.** 从客人指向 Log in
- **D.** 在三个椭圆之间都画实线

<details><summary>答案和解析</summary>

**B**

读作“下单**包含**登录”，从大的指向被包含的那一步。

</details>

<a id="uc-04"></a>

### uc-04　用例图里放哪里

`分类` `难度 ★★` `use-case`

案例：自助洗衣店。会员在机器的屏幕上选程序、付款；店长每晚看收入；维修公司的人用平板登记维修。

可选：参与者 / 用例 / 不画

1. Member
2. Shop manager
3. Repair worker
4. Start a wash
5. View daily income
6. Record repair
7. 洗衣机的水管

<details><summary>答案和解析</summary>

1. 参与者
2. 参与者
3. 参与者
4. 用例
5. 用例
6. 用例
7. 不画

三种人都直接操作系统（屏幕、报表、平板）。水管和信息系统无关。

</details>

<a id="act-01"></a>

### act-01　谁的格子

`选择` `难度 ★` `activity`

“The system checks whether the seat is free.” 这个动作放在哪一格？

- **A.** Customer
- **B.** Clerk
- **C.** System
- **D.** 跨在两格中间

<details><summary>答案和解析</summary>

**C**

主语是 the system。谁做的就放谁的格里。

</details>

<a id="act-02"></a>

### act-02　循环里的两条路

`选择` `难度 ★★` `activity`

循环里有一个菱形：[已满] 显示提示；[有位] 记录报名。两条路做完，接下来怎么画？

- **A.** 两条都直接走到终点
- **B.** [已满] 那条绕回“输入场次”，[有位] 那条接到 End for each
- **C.** 两条都接到 End for each 那根同步条
- **D.** 只有 [有位] 那条需要继续

<details><summary>答案和解析</summary>

**C**

两根同步条已经表示“每一个都重复”。两种情况都算处理完这一个，所以都汇到下面那根条。B 把两种循环画法混在一起。

</details>

<a id="act-03"></a>

### act-03　条件漏了谁

`选择` `难度 ★` `activity`

菱形两边写 `[amount < 100]` 和 `[amount > 100]`。问题在哪？

- **A.** 不能写英文
- **B.** 正好 100 的时候没有路走
- **C.** 条件要写在菱形里面，不能写在线上
- **D.** 菱形只能有一条出口

<details><summary>答案和解析</summary>

**B**

所有情况都要有路。改成 `[amount < 100]` 和 `[amount >= 100]`。

</details>

<a id="act-04"></a>

### act-04　用哪个零件

`分类` `难度 ★★` `activity`

可选：菱形 / 同步条 / 动作框

1. If the card is declined, … otherwise …
2. For each book that the customer buys …
3. The clerk prints the receipt.
4. 两条分开的路重新合成一条（不在循环里）
5. 系统同时发短信和发电邮，两件都做完才继续

<details><summary>答案和解析</summary>

1. 菱形
2. 同步条
3. 动作框
4. 菱形
5. 同步条

二选一和合并用菱形；“都要做”和“每一个都重复”用同步条。

</details>

<a id="act-05"></a>

### act-05　画活动图：健身房登记会员

`画图` `6 分` `难度 ★★` `activity`

A new customer registers as a gym member at the front desk. The receptionist enters the customer's name, phone number and chosen plan. If the phone number is already registered, the system shows the existing member ID. Otherwise, the system creates a member with a member ID and prints a member card. Draw an activity diagram with swimlanes. (6 marks)

<details><summary>中文翻译</summary>

新客人在前台登记成为健身房会员。接待员输入姓名、电话和选的方案。电话已经登记过，系统显示原来的会员编号；否则系统新建会员、给一个编号，并打印会员卡。画带泳道的活动图。

</details>

<details><summary>提示 1：用什么</summary>

用两格：Receptionist、System。If … Otherwise … → 一个菱形出去，再用一个菱形合回来。

</details>

<details><summary>提示 2：骨架</summary>

起点 → Enter … → Check … → ◇ → 左：Show … ／ 右：Create … → Print … → ◇ → 终点

</details>

<details><summary>参考答案</summary>

![参考答案](img/q-gym-ad.svg)

</details>

<details><summary>得分点</summary>

- 1 分｜两个泳道，动作放在对的格里
- 1 分｜起点和终点
- 1 分｜输入和检查两个动作
- 1 分｜菱形，两条线都有 [条件]
- 1 分｜已登记：显示原编号；新客人：建会员 + 打印卡
- 1 分｜两条路合回来再结束

</details>

<details><summary>为什么</summary>

两条路直接各自走到同一个终点也可以。

</details>

<a id="act-06"></a>

### act-06　画活动图：SnapRent 租器材

`画图` `10 分` `难度 ★★★` `activity`

SnapRent rents out cameras, lenses and drones. To rent equipment, the counter staff scans the member card and enters the deposit paid. The system displays the member's name and phone number and opens a new rental. Then, for each piece of equipment, the staff scans the equipment ID and enters the due date. If the piece is not available, the system shows a warning and the staff goes on with the next piece. Otherwise the system shows the brand, model and daily rate, adds a rental line to the rental, and marks the piece as rented. Draw an activity diagram for Rent equipment. (10 marks)

<details><summary>中文翻译</summary>

SnapRent 出租相机、镜头、无人机。租的时候，柜台职员扫会员卡、输入已付按金，系统显示姓名电话并开一张新租借单。每一件器材，职员扫编号、输入到期日。不在架上就显示警告，接着下一件；否则显示品牌、型号、日租价，在租借单里加一行，并把这件标为已租出。

</details>

<details><summary>提示 1：用什么</summary>

for each piece → 上下两根同步条。not available / otherwise → 菱形，两条路都接到下面那根条。

</details>

<details><summary>参考答案</summary>

![参考答案](img/snap-ad.svg)

</details>

<details><summary>得分点</summary>

- 2 分｜两个泳道，每个动作放对
- 2 分｜扫卡 → 显示资料 → 开新租借单
- 2 分｜For each / End for each 两根同步条
- 2 分｜菱形、两个条件，两条路都接到 End for each
- 2 分｜有货那边三步齐全：显示、加一行、标为已租出

</details>

<a id="sec-1"></a>

## 二、领域类图

<a id="cls-01"></a>

### cls-01　类、属性，还是都不是：牙科诊所

`分类` `难度 ★★` `class-attr`

诊所系统要记住：病人的编号、姓名、电话、过敏药；每次看诊的日期、时间、诊断；医生的编号、姓名、专科；药的代码、名称、单价。前台帮病人预约，月底打印看诊人数。

可选：类 / 属性 / 都不是

1. Patient
2. Visit（一次看诊）
3. Doctor
4. specialty（专科，一位医生一个）
5. diagnosis（诊断）
6. Medicine
7. Receptionist（只负责操作，没说要记资料）
8. Monthly visit report
9. unitPrice

<details><summary>答案和解析</summary>

1. 类
2. 类
3. 类
4. 属性
5. 属性
6. 类
7. 都不是
8. 都不是
9. 属性

专科虽然有很多种，但对一位医生来说只是一个值。报表是算出来的，不存。

</details>

<a id="cls-02"></a>

### cls-02　房型怎么画

`选择` `难度 ★` `class-attr`

酒店有单人房、双人房、家庭房，每间房都只记房号、楼层、价格。房型怎么画最好？

- **A.** Room 下面画三个子类
- **B.** 在 Room 里加一个属性 roomType
- **C.** 每种房型一个独立的类，互相不连
- **D.** 不用记

<details><summary>答案和解析</summary>

**B**

三种房要记的资料一模一样，拆成子类后子类里是空的。各自有**不同资料**时才拆子类。

</details>

<a id="cls-03"></a>

### cls-03　厨师要不要画成类

`选择` `难度 ★★` `class-attr`

烹饪学校的系统里，厨师自己用平板给学员签到；系统也记每位厨师的编号、姓名、专长，用来排课。厨师是？

- **A.** 只是参与者
- **B.** 只是类
- **C.** 既是参与者，也是类
- **D.** 都不是

<details><summary>答案和解析</summary>

**C**

他操作系统 → 用例图里是参与者。系统要记他的资料 → 领域类图里也是类。两张图回答不同的问题。

</details>

<a id="cls-04"></a>

### cls-04　多重性写在哪一头

`选择` `难度 ★` `class-assoc`

一位客人可以有很多张维修单，一张单只属于一位客人。Customer —— Ticket 这条线怎么标？

- **A.** Customer 旁边写 0..*，Ticket 旁边写 1
- **B.** Customer 旁边写 1，Ticket 旁边写 0..*
- **C.** 两头都写 0..*
- **D.** 两头都写 1

<details><summary>答案和解析</summary>

**B**

“一位客人有几张单”的答案写在 Ticket 旁边：0..*。“一张单有几位客人”写在 Customer 旁边：1。

</details>

<a id="cls-05"></a>

### cls-05　最少是 0 还是 1

`选择` `难度 ★★` `class-assoc`

“A pet can be adopted only once. New pets are waiting for a home.” 从 Pet 看过去，Adoption 那一头写什么？

- **A.** 1
- **B.** 0..1
- **C.** 0..*
- **D.** 1..*

<details><summary>答案和解析</summary>

**B**

最多一次 → 上限 1；还在等人领养的宠物没有领养记录 → 下限 0。

</details>

<a id="cls-06"></a>

### cls-06　日期放在哪

`选择` `难度 ★★` `class-assoc`

会员可以报很多节课，一节课有很多会员。系统要记每次报名的日期和状态（booked / attended）。放在哪里？

- **A.** Member 的属性
- **B.** ClassSession 的属性
- **C.** 关联类 Enrollment，连在 Member 和 ClassSession 之间
- **D.** 不用记

<details><summary>答案和解析</summary>

**C**

日期和状态属于“这位会员报了这一节”。放在任何一边，另一边换一个人就错了。

</details>

<a id="cls-07"></a>

### cls-07　一个笼舍最多三只

`选择` `难度 ★★` `class-assoc`

“A kennel can hold up to three pets and may be empty. Each pet is kept in one kennel.” 哪个对？

- **A.** Pet 那头 0..3，Kennel 那头 1
- **B.** Pet 那头 1，Kennel 那头 0..3
- **C.** Pet 那头 1..3，Kennel 那头 1
- **D.** Pet 那头 3，Kennel 那头 0..1

<details><summary>答案和解析</summary>

**A**

may be empty → 最少 0；up to three → 最多 3。写在 Pet 那头，因为问的是“一个笼舍有几只宠物”。

</details>

<a id="cls-08"></a>

### cls-08　画领域类图：牙科诊所

`画图` `10 分` `难度 ★★` `class-assoc`

A dental clinic keeps the patient ID, name, phone number and drug allergy of each patient. A patient makes many visits; a new patient may not have any visit yet. Each visit has a date, a start time and a diagnosis, and is seen by one doctor. The clinic keeps each doctor's ID, name and specialty. During a visit the doctor may prescribe several medicines; the system records the dosage and the number of days for each medicine in that visit. Each medicine has a code, a name and a unit price. Draw a domain class diagram. (10 marks)

<details><summary>中文翻译</summary>

诊所记住每位病人的编号、姓名、电话、药物过敏。病人会来很多次，新病人可以还没来过。每次看诊有日期、开始时间、诊断，由一位医生看。医生有编号、姓名、专科。一次看诊可以开几种药，系统记每种药在**这次看诊里**的用量和天数。药有代码、名称、单价。

</details>

<details><summary>提示 1：用什么</summary>

用量和天数属于“这次看诊开了这种药” → 关联类，或者中间画一个普通类。

</details>

<details><summary>参考答案</summary>

![参考答案](img/q-clinic-cd.svg)

Prescription 画成普通类也对：Visit 1 — 0..* Prescription 0..* — 1 Medicine。

</details>

<details><summary>得分点</summary>

- 2 分｜四个类：Patient、Visit、Doctor、Medicine
- 2 分｜属性放对地方
- 1.5 分｜Patient 1 — 0..* Visit
- 1.5 分｜Visit 0..* — 1 Doctor
- 2 分｜Prescription（关联类或普通类），有 dosage 和 days
- 1 分｜写法：类名大写开头、每条线两头都有多重性

</details>

<a id="cls-09"></a>

### cls-09　画领域类图：SnapRent

`画图` `15 分` `难度 ★★★` `class-assoc`

SnapRent rents out cameras, lenses and drones to registered members. A member has a member ID, a name, a phone number, an e-mail and an address. Each piece of equipment has an equipment ID, a brand, a model, a category (camera, lens or drone), a daily rate and a status (available, rented or under repair). A member makes rentals; a rental has a rental number, a rental date and a deposit. A rental contains one or more pieces of equipment, and over time the same piece appears in many rentals. For each piece in a rental, the system keeps the due date, the return date and the late fee. Draw a domain class diagram. (15 marks)

<details><summary>中文翻译</summary>

SnapRent 出租相机、镜头、无人机给登记会员。会员有编号、姓名、电话、电邮、地址。每件器材有编号、品牌、型号、类别、日租价、状态。会员开租借单，单上有单号、日期、按金。一张单有一件或多件器材；同一件器材会先后出现在很多张单里。单里的每一件，系统记到期日、归还日、逾期罚款。

</details>

<details><summary>提示 1：用什么</summary>

到期日属于“这张单里的这一件” → RentalLine。类别和状态各是一个值。

</details>

<details><summary>参考答案</summary>

![参考答案](img/snap-cd.svg)

也可以画成 Rental 0..* — 1..* Equipment，再加关联类 RentalLine。

</details>

<details><summary>得分点</summary>

- 3 分｜四个类；category、status 没有画成类
- 3 分｜属性齐全
- 2 分｜Member 1 — 0..* Rental
- 4 分｜RentalLine 连 Rental 和 Equipment，多重性对
- 2 分｜dueDate、returnDate、lateFee 放在 RentalLine
- 1 分｜写法

</details>

<a id="sec-2"></a>

## 三、分析 SSD 和三层

<a id="ssd-01"></a>

### ssd-01　参数能不能写

`选择` `难度 ★` `ssd`

前台帮客人开一张新的维修单。单号由系统自动产生。哪一条输入对？

- **A.** `openTicket(ticketNo)`
- **B.** `openTicket(customerID, ticketNo)`
- **C.** `openTicket(customerID)`
- **D.** `ticketNo`

<details><summary>答案和解析</summary>

**C**

单号是系统刚生成的，前台事先不知道。它写在返回的虚线上。

</details>

<a id="ssd-02"></a>

### ssd-02　系统在里面做的事

`选择` `难度 ★` `ssd`

“The system checks the stock and reduces it by one.” 分析 SSD 里怎么画？

- **A.** 从 :System 画一条实线回到自己
- **B.** 画一条实线从参与者到系统：reduceStock()
- **C.** 不画，这是系统里面的事
- **D.** 画一条虚线回给参与者

<details><summary>答案和解析</summary>

**C**

分析 SSD 把系统当黑盒，只画穿过边界的输入和返回。减库存留到 design SSD 才画。

</details>

<a id="ssd-03"></a>

### ssd-03　Loop、Alt 还是 Opt

`分类` `难度 ★★` `ssd`

可选：Loop / Alt / Opt

1. For each parcel, the clerk enters the weight and the destination.
2. If the card is valid, show the balance; otherwise, show an error message.
3. If the customer is a VIP, the system also gives a gift voucher.
4. The staff scans the pets one by one until all pets are entered.
5. If the session is full, show "session full"; otherwise, record the booking and show the date.

<details><summary>答案和解析</summary>

1. Loop
2. Alt
3. Opt
4. Loop
5. Alt

两边都有事发生用 Alt；只有一边有事，另一边什么都不做，用 Opt。

</details>

<a id="ssd-04"></a>

### ssd-04　什么放进 Loop

`选择` `难度 ★★` `ssd`

前台先扫会员卡，再逐个输入想上的课。Loop 框里应该有什么？

- **A.** 扫会员卡和输入课
- **B.** 只有输入课和它的返回
- **C.** 只有扫会员卡
- **D.** 整张图

<details><summary>答案和解析</summary>

**B**

会员卡只扫一次。只有重复的那段放进框里。

</details>

<a id="ssd-05"></a>

### ssd-05　画分析 SSD：寄包裹

`画图` `8 分` `难度 ★★` `ssd`

At a parcel shop, the clerk enters the sender's phone number, and the system shows the sender's name and address. For each parcel, the clerk enters the weight and the destination; the system shows the parcel number and the price. When all parcels are entered, the clerk enters the payment method, and the system shows the total price and a receipt number. Draw an analysis SSD. (8 marks)

<details><summary>中文翻译</summary>

寄件店里，前台输入寄件人电话，系统显示姓名和地址。每个包裹，前台输入重量和目的地，系统显示包裹编号和价钱。全部输完后，前台输入付款方式，系统显示总价和收据编号。画分析 SSD。

</details>

<details><summary>提示 1：用什么</summary>

三条输入，三条返回。包裹那一对在 Loop 里。parcelNo 和 receiptNo 是谁先知道的？

</details>

<details><summary>参考答案</summary>

![参考答案](img/q-ship-ssd.svg)

</details>

<details><summary>得分点</summary>

- 1 分｜参与者 Clerk 和 :System 两列
- 2 分｜三条输入，动词名词(参数)，实线
- 2 分｜三条返回，只写资料，虚线
- 2 分｜Loop 只圈包裹那一段，写了条件
- 1 分｜parcelNo、receiptNo 在返回上，不在括号里

</details>

<a id="lay-01"></a>

### lay-01　谁的活

`分类` `难度 ★` `layers`

可选：视图层 / 控制器 / 领域层 / 数据访问层

1. 把“缺配件”显示在屏幕上
2. 收到页面的输入，决定该叫哪个对象
3. 记住这位客人的姓名和电话
4. 把新的维修单写进数据库
5. 剩余配件减一这条规则
6. 按编号从数据库读出客人资料

<details><summary>答案和解析</summary>

1. 视图层
2. 控制器
3. 领域层
4. 数据访问层
5. 领域层
6. 数据访问层

业务规则在领域层；“写进、读出数据库”永远是 DA。

</details>

<a id="lay-02"></a>

### lay-02　aCust:Customer 是什么意思

`选择` `难度 ★` `layers`

- **A.** 类 aCust 继承了 Customer
- **B.** 一个叫 aCust 的对象，它属于 Customer 这个类
- **C.** aCust 有一个属性叫 Customer
- **D.** aCust 和 Customer 有关联

<details><summary>答案和解析</summary>

**B**

冒号前是对象名，后面是类名。只有一个、不用起名的，就写 `:TicketHandler`。

</details>

<a id="lay-03"></a>

### lay-03　领域对象要资料

`选择` `难度 ★★` `layers`

aCust 刚新建，只知道 customerID，还需要姓名。它应该？

- **A.** 直接连数据库读
- **B.** 让页面再问一次客人
- **C.** 叫 :CustomerDA getCustomerInfo(customerID)
- **D.** 叫控制器去读数据库

<details><summary>答案和解析</summary>

**C**

每个领域对象找自己的 DA，只有 DA 碰数据库。

</details>

<a id="lay-04"></a>

### lay-04　只画了三列

`选择` `难度 ★★` `layers`

同学的 design SSD 里只有 Clerk、:TicketHandler、aCust:Customer。漏了哪些？

- **A.** 什么都没漏
- **B.** 只漏了数据库
- **C.** 只漏了系统边界
- **D.** 漏了页面 :TicketPage 和 :CustomerDA

<details><summary>答案和解析</summary>

**D**

参与者是人，后面要有一个页面收他的输入；每个要读写资料的领域对象，旁边要有自己的 DA。

</details>

<a id="sec-3"></a>

## 四、用例实现

<a id="fc-01"></a>

### fc-01　控制器先指向谁

`选择` `难度 ★` `first-cut`

用例“退房”：前台输入房号，系统找到住在这间房的入住记录，再算钱、打印账单。类有 Room、Stay（入住记录）、Guest、Bill。控制器应该指向？

- **A.** Bill，因为最后要打印它
- **B.** Room 或由房号直接找到的 Stay，也就是输入编号最先找到的那个
- **C.** 四个类都连
- **D.** Guest，因为账单是给客人的

<details><summary>答案和解析</summary>

**B**

起点看**输入的编号先找到谁**。后面的类由起点一层层走过去，控制器不用全连。

</details>

<a id="fc-02"></a>

### fc-02　箭头往哪边指

`分类` `难度 ★★` `first-cut`

每一对都问：没有甲，乙还会存在吗？

可选：左 → 右 / 右 → 左

1. Customer —— Order（客人下了订单）
2. OrderLine —— Order（订单里的一行）
3. Payment —— Order（为这张订单付的款）
4. Course —— ClassSession（一门课开很多节，用例是“看这门课的时间表”）
5. CartItem —— ShoppingCart（购物车里的一件）

<details><summary>答案和解析</summary>

1. 左 → 右
2. 右 → 左
3. 右 → 左
4. 左 → 右
5. 右 → 左

主人指向属于它的，整张指向明细。不要因为一个类写在左边，就当它是起点。

</details>

<a id="fc-03"></a>

### fc-03　两个起点

`选择` `难度 ★★` `first-cut`

用例“报名上课”：前台扫会员卡（memberID），再输入场次编号（sessionID）。类有 Member、ClassSession、Enrollment、Course。哪一组箭头最好？

- **A.** Handler → Member、Member → ClassSession、ClassSession → Enrollment
- **B.** Handler → Member、Handler → ClassSession、Handler → Enrollment、Handler → Course
- **C.** Handler → Member、Handler → ClassSession、Member → Enrollment、ClassSession → Course
- **D.** Handler → Enrollment、Enrollment → Member、Enrollment → Course

<details><summary>答案和解析</summary>

**C**

输入了两个编号，就有两个起点。Enrollment 属于会员，Course 是场次要显示的课名。B 让控制器做了所有事。

</details>

<a id="fc-04"></a>

### fc-04　从明细开始的用例

`选择` `难度 ★★` `first-cut`

“归还器材”：职员只扫 equipmentID，系统找到这件器材**还没还的那一行** RentalLine，记归还日，再把器材标为在架上。箭头是？

- **A.** ReturnHandler → RentalLine → Equipment
- **B.** ReturnHandler → Member → Rental → RentalLine
- **C.** ReturnHandler → Rental → Member
- **D.** Equipment → ReturnHandler

<details><summary>答案和解析</summary>

**A**

这个用例从那一行开始。会员是谁，这次不用找。同一批类，用例不同，箭头方向就不同。

</details>

<a id="fc-05"></a>

### fc-05　属性怎么写

`选择` `难度 ★` `first-cut`

领域类图里 Pet 有 name、fee、status。first-cut DCD 里哪种写法对？

- **A.** `name, fee, status`
- **B.** `-name: String`、`-fee: Double`、`-status: String`
- **C.** `+name()`、`+fee()`、`+status()`
- **D.** 只写用得到的 fee

<details><summary>答案和解析</summary>

**B**

全部照抄，前面加 `-`（私有），后面加类型。`+…()` 是方法，最后一张图才写。

</details>

<a id="fc-06"></a>

### fc-06　画 first-cut DCD：登记客人

`画图` `8 分` `难度 ★★` `first-cut`

Use case **Register customer**: the clerk enters the customer's name, phone, e-mail and address. The system creates the customer and gives a customer ID. The domain class diagram has Customer(customerID, name, phone, email) 1 — 1 Address(street, district, city). Draw a first-cut DCD. (8 marks)

<details><summary>中文翻译</summary>

用例“登记客人”：前台输入姓名、电话、电邮、地址，系统新建客人并给编号。领域类图里有 Customer 和 Address，一对一。画 first-cut DCD。

</details>

<details><summary>提示 1：用什么</summary>

这次没有输入编号，因为客人还不存在。最先**新建**的那个就是起点。

</details>

<details><summary>参考答案</summary>

![参考答案](img/q-reg-fc.svg)

</details>

<details><summary>得分点</summary>

- 2 分｜«controller» RegisterHandler 和两个类
- 2 分｜属性全部照抄，有 - 和类型
- 2 分｜RegisterHandler → Customer
- 2 分｜Customer → Address（不是控制器 → Address）

</details>

<a id="fc-07"></a>

### fc-07　画 first-cut DCD：SnapRent 租器材

`画图` `10 分` `难度 ★★★` `first-cut`

Use the SnapRent domain class diagram below. Draw a first-cut DCD for the use case **Rent equipment**: the staff scans the member card (memberID) and enters the deposit; the system opens a rental; for each piece the staff scans equipmentID and enters dueDate; if it is available, the system adds a rental line and marks the piece as rented. (10 marks)

<details><summary>中文翻译</summary>

用下面的领域类图，为“租器材”画 first-cut DCD。职员扫会员卡、输入按金，系统开租借单；每一件扫 equipmentID、输入到期日；在架上就加一行，并标为已租出。

</details>

> [!NOTE]
> ![SnapRent 领域类图](img/snap-cd.svg)

<details><summary>提示 1：用什么</summary>

输入了哪两个编号？它们各找到谁？那就是两个起点。

</details>

<details><summary>参考答案</summary>

![参考答案](img/snap-fc.svg)

RentalLine → Equipment 多画一条也可以。

</details>

<details><summary>得分点</summary>

- 2 分｜控制器 + 四个类
- 2 分｜属性照抄，- 和类型
- 2 分｜RentHandler → Member、RentHandler → Equipment
- 2 分｜Member → Rental
- 2 分｜Rental → RentalLine

</details>

<a id="fc-08"></a>

### fc-08　画 first-cut DCD：SnapRent 归还

`画图` `6 分` `难度 ★★★` `first-cut`

Use case **Return equipment**: the staff scans the equipment ID; the system finds its open rental line, records the return date, calculates the late fee from the daily rate, and marks the piece as available. Draw a first-cut DCD. (6 marks)

<details><summary>中文翻译</summary>

用例“归还器材”：职员扫器材编号，系统找到还没还的那一行，记归还日，按日租价算逾期罚款，把器材标为在架上。画 first-cut DCD。类和属性见 SnapRent 的领域类图。

</details>

> [!NOTE]
> ![SnapRent 领域类图](img/snap-cd.svg)

<details><summary>参考答案</summary>

![参考答案](img/ret-fc.svg)

</details>

<details><summary>得分点</summary>

- 2 分｜控制器、RentalLine、Equipment，没有多画 Member 和 Rental
- 2 分｜属性照抄
- 2 分｜ReturnHandler → RentalLine → Equipment

</details>

<a id="ds-01"></a>

### ds-01　输入怎么走

`选择` `难度 ★` `design-ssd`

前台输入 customerID。design SSD 里第一条消息从哪到哪？

- **A.** Clerk → :TicketHandler
- **B.** Clerk → aCust:Customer
- **C.** Clerk → :TicketPage
- **D.** :TicketPage → Clerk

<details><summary>答案和解析</summary>

**C**

参与者 → 页面 → 控制器。每一条输入都走这条路，第二条、第三条也一样。

</details>

<a id="ds-02"></a>

### ds-02　谁新建 Ticket

`选择` `难度 ★★` `design-ssd`

first-cut 的箭头是 TicketHandler → Customer → Ticket → TicketLine。谁新建 aTicket？

- **A.** :TicketHandler
- **B.** aCust
- **C.** :TicketDA
- **D.** aLine

<details><summary>答案和解析</summary>

**B**

新建顺着箭头。Customer → Ticket，所以由 aCust 发出 `aTicket:=createTicket(customerID)`。

</details>

<a id="ds-03"></a>

### ds-03　Alt 的位置

`选择` `难度 ★★` `design-ssd`

条件是 `[seatsLeft = 0]`。`getSessionInfo(sessionID)` 应该放在哪？

- **A.** Alt 上半格里面
- **B.** Alt 两半格里各放一次
- **C.** Alt 框的上面
- **D.** Alt 框的下面

<details><summary>答案和解析</summary>

**C**

先拿到 seatsLeft，才能判断它是不是 0。放进框里等于还不知道就先判断。

</details>

<a id="ds-04"></a>

### ds-04　发给 DA 的动词

`分类` `难度 ★★` `design-ssd`

可选：get / insert / update

1. 用 petID 读出宠物的名字和状态
2. 把刚新建的领养记录存进去
3. 宠物的状态改成 adopted 以后，存回去
4. 剩余名额减一以后，存回去
5. 找出最近一次打针的日期
6. 登记一位新会员

<details><summary>答案和解析</summary>

1. get
2. insert
3. update
4. update
5. get
6. insert

本来就有、只是读 → get；第一次存 → insert；改了已有的 → update。

</details>

<a id="ds-05"></a>

### ds-05　“状态改成 adopted”

`选择` `难度 ★★` `design-ssd`

案例：the system changes the pet's status to "adopted"。design SSD 要画哪两条？

- **A.** `aP:=createPet(petID)` 和 `insertPet(aP)`
- **B.** 只要 `updatePet(aP)`
- **C.** `markAdopted()` 发给 aP，然后 aP 发 `updatePet(aP)` 给 :PetDA
- **D.** 参与者发 `adopted` 给页面

<details><summary>答案和解析</summary>

**C**

先让对象自己改，再让它的 DA 存。宠物本来就有，不是新建，所以不是 insert。

</details>

<a id="ds-06"></a>

### ds-06　新编号从哪回来

`选择` `难度 ★★` `design-ssd`

adoptionNo 是存进数据库时自动产生的。它第一次出现在哪条线上？

- **A.** 职员的输入 `adoptPet(petID, adoptionNo)`
- **B.** `aD:=createAdoption(adoptionNo)`
- **C.** `insertAdoption(aD)` 的返回虚线
- **D.** `getPetInfo(petID)` 的返回虚线

<details><summary>答案和解析</summary>

**C**

存进去才有编号，所以从 insert 的返回来，再一层层回到职员。

</details>

<a id="ds-07"></a>

### ds-07　最后回什么

`选择` `难度 ★★` `design-ssd`

用例是“**查看**逾期器材清单”。最后一条回给经理的虚线写什么？

- **A.** confirmation
- **B.** equipmentID, model, memberName, dueDate
- **C.** getOverdueList()
- **D.** updateList

<details><summary>答案和解析</summary>

**B**

查看类用例，要的就是资料。confirmation 用在“存”或“改”的时候。带括号的是消息，不是返回。

</details>

<a id="ds-08"></a>

### ds-08　画 design SSD：登记客人

`画图` `10 分` `难度 ★★` `design-ssd`

Draw a design SSD for **Register customer**. The clerk enters name, phone, email and address. The system creates the customer and the address, saves both, and shows the customer ID. Navigation: RegisterHandler → Customer → Address. (10 marks)

<details><summary>中文翻译</summary>

为“登记客人”画 design SSD。前台输入姓名、电话、电邮、地址；系统新建客人和地址，都存起来，显示客户编号。导航：RegisterHandler → Customer → Address。

</details>

<details><summary>提示 1：用什么</summary>

先数列：前台、页面、控制器、aC、:CustomerDA、aA、:AddressDA，一共 7 列。

</details>

<details><summary>提示 2：骨架</summary>

谁新建 aA？顺着箭头，是 aC。customerID 从哪条线第一次回来？

</details>

<details><summary>参考答案</summary>

![参考答案](img/q-reg-ds.svg)

</details>

<details><summary>得分点</summary>

- 2 分｜输入：Clerk → 页面 → 控制器，参数齐全
- 2 分｜控制器新建 aC，aC 新建 aA
- 2 分｜aC → :CustomerDA insert，aA → :AddressDA insert
- 2 分｜customerID 从 insertCustomer 返回，一层层回到前台
- 2 分｜写法：aX:=createXxx、方框画在新建的那一行、虚线实线

</details>

<a id="ds-09"></a>

### ds-09　画 design SSD：SnapRent 租器材

`画图` `15 分` `难度 ★★★` `design-ssd`

Draw a design SSD for **Rent equipment**. Use the analysis SSD and the first-cut DCD below. After a piece is rented, its status must be changed to "rented". (15 marks)

<details><summary>中文翻译</summary>

用下面的分析 SSD 和 first-cut DCD，为“租器材”画 design SSD。租出后，器材的状态要改成 rented。

</details>

> [!NOTE]
> ![分析 SSD](img/snap-ssd.svg)
> 
> ![first-cut DCD](img/snap-fc.svg)

<details><summary>提示 1：用什么</summary>

11 列：职员、:RentPage、:RentHandler、四个对象，各带一个 DA。纸横放。

</details>

<details><summary>提示 2：骨架</summary>

Loop 里的次序：输入进来 → 控制器新建 aE → get → 资料回到控制器 → Alt。[else] 里：加一行（顺着箭头走到 aR）→ insert → markRented() → update。

</details>

<details><summary>参考答案</summary>

![参考答案](img/snap-ds.svg)

控制器直接对 aR 发 addRentalLine，也给分。

</details>

<details><summary>得分点</summary>

- 3 分｜外层两条输入和返回；Loop 只圈第二段
- 3 分｜列齐全：页面、控制器、四个对象、四个 DA
- 2 分｜控制器建 aM、aE；aM 建 aR；aR 建 aRL
- 2 分｜先 getEquipmentInfo，资料回到控制器，再画 Alt
- 2 分｜rentalNo 从 insertRental 返回；insertRentalLine
- 2 分｜markRented() + updateEquipment(aE)
- 1 分｜写法：:=、框的条件、虚线

</details>

<a id="ds-10"></a>

### ds-10　画 design SSD：SnapRent 归还

`画图` `10 分` `难度 ★★★` `design-ssd`

Draw a design SSD for **Return equipment**. The system finds the open rental line of the piece, records the return date and the late fee, marks the piece as available, and shows the return date and the late fee. Navigation: ReturnHandler → RentalLine → Equipment. (10 marks)

<details><summary>中文翻译</summary>

为“归还器材”画 design SSD。系统找到这件器材没还的那一行，记归还日和逾期罚款，把器材标为在架上，显示归还日和罚款。

</details>

> [!NOTE]
> ![分析 SSD](img/ret-ssd.svg)

<details><summary>提示 1：用什么</summary>

两样东西改了：RentalLine（归还日、罚款）和 Equipment（状态）。各要“改 + update”。

</details>

<details><summary>参考答案</summary>

![参考答案](img/ret-ds.svg)

算罚款要用 dueDate 和 dailyRate，所以两个 get 都在 recordReturn() 前面。

</details>

<details><summary>得分点</summary>

- 2 分｜输入走进来，最后回 returnDate, lateFee
- 2 分｜控制器建 aRL，aRL 建 aE
- 2 分｜两个 get 在修改之前
- 2 分｜recordReturn() + updateRentalLine(aRL)
- 2 分｜markAvailable() + updateEquipment(aE)

</details>

<a id="cdc-01"></a>

### cdc-01　这是谁的方法

`选择` `难度 ★` `complete-dcd`

design SSD 里，aM:Member 向 aR:Rental 发了 `addRentalLine(equipmentID, dueDate)`。它写进哪个类？

- **A.** Member
- **B.** Rental
- **C.** RentalLine
- **D.** 控制器

<details><summary>答案和解析</summary>

**B**

箭头**尖**指到 Rental，被叫的那个类要有这个方法。

</details>

<a id="cdc-02"></a>

### cdc-02　要不要写进 complete DCD

`分类` `难度 ★★` `complete-dcd`

可选：写 / 不写

1. aCust:=createCustomer(customerID)
2. 控制器收到的 openTicket(customerID)
3. aTicket 发给 :TicketDA 的 insertTicket(aTicket)
4. 虚线 name, phone
5. 控制器发给 aServ 的 usePart()
6. Clerk 发给 :TicketPage 的 openTicket(customerID)

<details><summary>答案和解析</summary>

1. 写
2. 写
3. 不写
4. 不写
5. 写
6. 不写

只收**指向控制器和领域类**的实线。DA 和页面不画进这张图，返回不是方法。

</details>

<a id="cdc-03"></a>

### cdc-03　新建消息怎么写成方法

`选择` `难度 ★` `complete-dcd`

`aE:=createEquipment(equipmentID)` 写进 Equipment 的第三格，是？

- **A.** `aE:=createEquipment(equipmentID)`
- **B.** `-createEquipment: String`
- **C.** `+createEquipment(equipmentID)`
- **D.** 新建不算方法，不用写

<details><summary>答案和解析</summary>

**C**

去掉对象名和 `:=`，前面加 `+`。新建也算。

</details>

<a id="cdc-04"></a>

### cdc-04　画 complete DCD：SnapRent 租器材

`画图` `10 分` `难度 ★★` `complete-dcd`

Based on the design SSD below, complete the DCD for **Rent equipment**. (10 marks)

<details><summary>中文翻译</summary>

按下面的 design SSD，画出“租器材”的 complete DCD。

</details>

> [!NOTE]
> ![design SSD](img/snap-ds.svg)

<details><summary>提示 1：用什么</summary>

一列一列看：指向这一列的实线有哪几条？

</details>

<details><summary>参考答案</summary>

![参考答案](img/snap-cdc.svg)

如果用自己画的 design SSD，就以自己那张为准。

</details>

<details><summary>得分点</summary>

- 2 分｜控制器两个方法
- 2 分｜Member：createMember、openRental、addRentalLine
- 2 分｜Rental：createRental、addRentalLine
- 2 分｜RentalLine 和 Equipment 的方法，有 markRented
- 2 分｜类、属性、箭头原样；没有写 DA、页面、返回

</details>

<a id="cdc-05"></a>

### cdc-05　画 complete DCD：SnapRent 归还

`画图` `5 分` `难度 ★★` `complete-dcd`

Based on the design SSD below, complete the DCD for **Return equipment**. (5 marks)

<details><summary>中文翻译</summary>

按下面的 design SSD，画出“归还器材”的 complete DCD。

</details>

> [!NOTE]
> ![design SSD](img/ret-ds.svg)

<details><summary>参考答案</summary>

![参考答案](img/ret-cdc.svg)

</details>

<details><summary>得分点</summary>

- 1 分｜控制器 returnEquipment
- 1.5 分｜RentalLine：createRentalLine、recordReturn
- 1.5 分｜Equipment：createEquipment、markAvailable
- 1 分｜没有把 getOpenLine、update… 写进领域类

</details>

