<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 1：KitchenLab 烹饪学校

先读四道题，再读案例。建议时间：Q1 22 分钟、Q2 22 分钟、Q3 18 分钟、Q4 40 分钟，剩下检查。

- 时间：120 分钟
- 满分：110 分
- 规则：闭卷，全部画在纸上，可以用铅笔和尺子。四题 100 分，加做题不计分。案例是编的。

## 案例

**KitchenLab** is a cooking school that runs small hands-on classes. The owner wants a new system to replace the paper forms at the front desk.

To join KitchenLab, a person registers as a member at the front desk. The receptionist enters the person's name, phone number, e-mail address and date of birth. If the phone number is already registered, the system shows the existing member ID and records nothing. Otherwise, the system gives the new member a member ID and prints a membership card.

KitchenLab offers many courses, such as *Dim Sum Basics* or *French Pastry*. Each course has a course code, a title, a cuisine type, a level (beginner, intermediate or advanced) and a fee. The manager schedules each course to run many times; each run is called a class session. A session has a session ID, a date, a start time, a kitchen room and the number of seats left (at most 12 people can join a session). A newly added course may not have any sessions yet. Every session is taught by one chef. The system keeps each chef's ID, name and specialty, and a chef can teach many sessions.

Members enroll in classes at the front desk. The receptionist scans the membership card, and the system displays the member's name and phone number. Then, for each session the member wants to join, the receptionist enters the session ID. The system displays the course title, the date, the start time and the number of seats left. If the session is full, the system shows a "session full" message and the receptionist goes on with the next session. Otherwise, the system records an enrollment of the member in that session, with today's date and the status "booked", and reduces the number of seats left by one. A member may enroll in many sessions, and a session has many members.

After enrolling, the member pays for the new enrollments in one payment. The system records the payment number, the payment date, the total amount and the method. One payment can cover several enrollments, and each enrollment is paid by one payment.

On the day of a class, the chef checks in the members by scanning their cards, and the system marks the enrollment as "attended". At the end of each month, the manager prints a report of the income of each course.

![Figure 1](img/m1-uc.svg)

<details><summary>中文翻译</summary>

KitchenLab 是一家开小班实操课的烹饪学校，老板想用新系统取代前台的纸质表格。

想参加的人先在前台登记成会员。前台输入姓名、电话、电邮、出生日期。电话已经登记过，系统显示原来的会员编号，什么都不记；否则给新会员一个编号，打印会员卡。

学校开很多门课，每门课有课程代码、课名、菜系、级别、学费。经理把每门课排开很多次，每一次叫一节课（class session），有节次编号、日期、开始时间、厨房房间、剩余名额（每节最多 12 人）。新加的课可能还没排。每节课由一位厨师教，系统记厨师的编号、姓名、专长，一位厨师教很多节。

会员在前台报名。前台扫会员卡，系统显示姓名和电话。会员想上的每一节，前台输入节次编号，系统显示课名、日期、开始时间、剩余名额。已满就显示“已满”，接着下一节；否则记一条报名（今天的日期、状态 booked），名额减一。一位会员可以报很多节，一节有很多会员。

报完名，会员用一次付款付清新的报名，系统记付款编号、日期、总额、方式。一次付款可以付几个报名，每个报名由一次付款付。

上课当天厨师扫卡签到，系统把报名标为 attended。每月底经理打印每门课的收入报表。

</details>

## 题目

<a id="m1-1"></a>

### m1-1　Q1 两张活动图

`画图` `20 分` `难度 ★★★` `activity`

Draw an activity diagram with swimlanes for each of the following use cases: (a) **Register member**; (b) **Enroll in classes**. (20 marks)

<details><summary>中文翻译</summary>

为下面两个用例各画一张带泳道的活动图：(a) 登记会员；(b) 报名上课。

</details>

<details><summary>提示 1：用什么</summary>

两张图都用两格：Receptionist、System。(b) 有 for each，也有 if … otherwise …。

</details>

<details><summary>参考答案</summary>

(a)

![Register member](img/m1-ad1.svg)

(b)

![Enroll in classes](img/m1-ad2.svg)

多画一格 Member 不扣分；循环用菱形绕回也给分。

</details>

<details><summary>得分点</summary>

- 5 分｜参与者：两张图都有前台和系统两格，动作放对
- 4 分｜(a) 输入 → 检查电话 → 两种情况 → 建会员 + 打印卡
- 6 分｜(b) 扫卡 → 显示 → 每一节：输入、显示四项、判断、记报名、名额减一
- 5 分｜写法：起点终点、菱形和条件、同步条、两条路都接到 End for each

</details>

<a id="m1-2"></a>

### m1-2　Q2 领域类图

`画图` `25 分` `难度 ★★★` `class-assoc`

Draw a domain class diagram for the KitchenLab system. Show attributes, associations and multiplicities. (25 marks)

<details><summary>中文翻译</summary>

为 KitchenLab 系统画领域类图，写出属性、关联和多重性。

</details>

<details><summary>提示 1：用什么</summary>

Course 和 ClassSession 是两个类：一门课，开很多节。报名的日期和状态放哪里？

</details>

<details><summary>参考答案</summary>

![参考答案](img/m1-cd.svg)

Enrollment 画成普通类也对；ClassSession 看过去的会员端写 0..12 也对；Payment 那头写 0..1 也对。

</details>

<details><summary>得分点</summary>

- 5 分｜类：Member、ClassSession、Course、Chef、Enrollment、Payment；没有把 Receptionist、Manager、会员卡、报表、cuisineType 画成类
- 5 分｜属性齐全、放对地方（enrollDate、status 在 Enrollment）
- 2 分｜Member — ClassSession：0..* 和 0..*
- 2 分｜ClassSession 0..* — 1 Course
- 2 分｜ClassSession 0..* — 1 Chef
- 2 分｜Enrollment 1..* — 1 Payment
- 2 分｜Enrollment 作关联类，或作普通类连两边
- 5 分｜写法：类名单数大写开头、属性小写开头、每条线两头都有多重性

</details>

<a id="m1-3"></a>

### m1-3　Q3 first-cut DCD

`画图` `30 分` `难度 ★★★` `first-cut`

Draw a first-cut design class diagram for the use case **Enroll in classes**. (30 marks)

<details><summary>中文翻译</summary>

为“报名上课”画 first-cut DCD。

</details>

<details><summary>提示 1：用什么</summary>

前台输入两个编号：memberID、sessionID。

</details>

<details><summary>参考答案</summary>

![参考答案](img/m1-fc.svg)

Enrollment → ClassSession 多画一条也可以。

</details>

<details><summary>得分点</summary>

- 5 分｜类：Member、ClassSession、Enrollment、Course；没有 Payment、Chef
- 5 分｜属性照抄，- 和类型
- 5 分｜控制器：«controller» EnrollHandler
- 5 分｜控制器 → Member、控制器 → ClassSession（两个起点）
- 5 分｜Member → Enrollment、ClassSession → Course
- 5 分｜写法：三格、箭头清楚、没有写多重性

</details>

<a id="m1-4"></a>

### m1-4　Q4 design SSD

`画图` `25 分` `难度 ★★★` `design-ssd`

Draw a design SSD for the use case **Enroll in classes**. Include the view layer and the data access layer. (25 marks)

<details><summary>中文翻译</summary>

为“报名上课”画 design SSD，包括视图层和数据访问层。

</details>

<details><summary>提示 1：用什么</summary>

先自己推出分析 SSD，当外层：

![分析 SSD](img/m1-ssd.svg)

</details>

<details><summary>提示 2：骨架</summary>

Loop 里：控制器建 aS → get → aS 建 aC 拿课名 → 资料一层层回前台 → 才画 Alt。[else]：aM 建 aE → insert；aS reduceSeat() → update。

</details>

<details><summary>参考答案</summary>

![参考答案](img/m1-ds.svg)

</details>

<details><summary>得分点</summary>

- 5 分｜外层：verifyMember、enrollSession 和返回；Loop 只圈第二段
- 5 分｜对象齐全：页面、控制器、四个对象、四个 DA
- 3 分｜控制器建 aM、aS；aS 建 aC；资料回到前台
- 2 分｜先 get，再 Alt [seatsLeft = 0]
- 3 分｜[else]：控制器 → aM addEnrollment，aM 建 aE，insertEnrollment
- 2 分｜reduceSeat() + updateSession(aS)
- 5 分｜写法：:=、实线虚线、方框位置、框的条件

</details>

<a id="m1-5"></a>

### m1-5　加做题（不计入 100 分）complete DCD

`画图` `10 分` `难度 ★★` `complete-dcd`

Based on your design SSD, draw the complete DCD for **Enroll in classes**. (bonus, 10 marks)

<details><summary>中文翻译</summary>

按你自己的 design SSD，画出“报名上课”的 complete DCD。

</details>

<details><summary>参考答案</summary>

![参考答案](img/m1-cdc.svg)

以你自己的 Q4 为准：箭头尖指到谁，就是谁的方法。

</details>

<details><summary>得分点</summary>

- 3 分｜控制器的两个方法
- 5 分｜每个领域类的方法和自己的 Q4 对得上
- 2 分｜没有写 DA、页面、返回；类和属性原样

</details>

