<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 2：PawHome 动物收容所

建议时间：Q1 25 分钟、Q2 20 分钟、Q3 15 分钟、Q4 40 分钟、Q5 15 分钟，剩 5 分钟查 design SSD 那 6 句。

- 时间：120 分钟
- 满分：100 分
- 规则：闭卷，全部画在纸上，可以用铅笔和尺子。五题 100 分。案例是编的。

## 案例

**PawHome** is an animal shelter that finds new homes for abandoned cats and dogs. The manager wants a new system to replace the paper records at the counter.

A person who wants to adopt a pet must first register as an adopter at the counter. The staff enters the person's name, phone number, e-mail address, home address, date of birth and home type (flat, village house or house with a garden). An adopter must be at least 18 years old. If the person is under 18, the system shows a message and nothing is recorded. Otherwise, the system gives the new adopter an adopter ID and prints an adopter card.

When a pet arrives, the staff adds it to the system. Each pet has a pet ID, a name, a species (cat or dog), a breed, an estimated age, a gender, an adoption fee and a status (available, reserved or adopted). Each pet is kept in one kennel. A kennel has a kennel number, a size and a building; a kennel can hold up to three pets and may be empty.

The shelter works with several vets. The system keeps each vet's ID, name and clinic phone number. When a vet gives a pet a vaccine, the vet records a vaccination with the vaccine name and the date. A pet may receive many vaccinations; each vaccination is given to one pet by one vet, and a vet gives many vaccinations.

Registered adopters adopt pets at the counter. The staff scans the adopter card, and the system displays the adopter's name and phone number. Then, for each pet the adopter wants to take home, the staff enters the pet ID. The system displays the pet's name, species, adoption fee and the date of its last vaccination. If the pet's status is not "available", the system shows a "not available" message and the staff goes on with the next pet. Otherwise, the system records a new adoption with an adoption number, today's date and the fee, shows the adoption number, and changes the pet's status to "adopted". An adopter may adopt many pets over time, each adoption is for one pet, and a pet can be adopted only once.

At the end of each month, the manager prints a report of the number of cats and dogs adopted in that month.

![Figure 1](img/m2-uc.svg)

<details><summary>中文翻译</summary>

PawHome 是一家动物收容所，帮被遗弃的猫狗找新家。经理想用新系统取代柜台的纸质记录。

想领养的人先在柜台登记。职员输入姓名、电话、电邮、住址、出生日期、住所类型。领养人必须年满 18 岁。未满 18 岁，系统显示提示，什么都不记；否则给一个领养人编号，打印领养人卡。

宠物送来时，职员把它加进系统：编号、名字、物种（猫或狗）、品种、估计年龄、性别、领养费、状态（可领养、已预留、已领养）。每只宠物住一个笼舍。笼舍有编号、大小、楼栋，最多住三只，也可以空着。

收容所和几位兽医合作，系统记兽医的编号、姓名、诊所电话。打针时，兽医记疫苗名称和日期。一只宠物可以打很多针，每条记录是一位兽医给一只宠物打的，一位兽医打很多针。

登记过的领养人在柜台领养。职员扫领养人卡，系统显示姓名和电话。想带走的每一只，职员输入宠物编号，系统显示名字、物种、领养费、最近一次打针的日期。状态不是 available，就显示“不可领养”，接着下一只；否则记一条新的领养（领养编号、今天、领养费），显示领养编号，把状态改成 adopted。一位领养人可以领养很多只，每条领养只对应一只，一只宠物只能被领养一次。

每月底经理打印本月领养了多少猫和狗。

</details>

## 题目

<a id="m2-1"></a>

### m2-1　Q1 两张活动图

`画图` `20 分` `难度 ★★★` `activity`

Draw an activity diagram with swimlanes for each of the following use cases: (a) **Register adopter**; (b) **Adopt pets**. (20 marks)

<details><summary>中文翻译</summary>

为下面两个用例各画一张带泳道的活动图：(a) 登记领养人；(b) 领养宠物。

</details>

<details><summary>参考答案</summary>

(a)

![Register adopter](img/m2-ad1.svg)

(b)

![Adopt pets](img/m2-ad2.svg)

</details>

<details><summary>得分点</summary>

- 5 分｜参与者：两张图都有职员和系统两格，动作放对
- 4 分｜(a) 输入 → 检查年龄 → 两种情况 → 建领养人 + 打印卡；正好 18 岁有路走
- 6 分｜(b) 扫卡 → 显示 → 每一只：输入、显示四项、判断、记领养、改状态
- 5 分｜写法：起点终点、菱形和条件、同步条、两条路都接到 End for each

</details>

<a id="m2-2"></a>

### m2-2　Q2 领域类图

`画图` `20 分` `难度 ★★★` `class-assoc`

Draw a domain class diagram for the PawHome system. (20 marks)

<details><summary>中文翻译</summary>

为 PawHome 系统画领域类图。

</details>

<details><summary>提示 1：用什么</summary>

“一只宠物只能被领养一次”，但还在等的宠物呢？

</details>

<details><summary>参考答案</summary>

![参考答案](img/m2-cd.svg)

Adoption 画成 Adopter 和 Pet 之间的关联类也对。

</details>

<details><summary>得分点</summary>

- 4 分｜类：Adopter、Adoption、Pet、Kennel、Vaccination、Vet；没有把职员、经理、卡、报表、species、status 画成类
- 4 分｜属性齐全、放对地方
- 2 分｜Adopter 1 — 0..* Adoption
- 2 分｜Adoption 0..1 — 1 Pet
- 2 分｜Pet 0..3 — 1 Kennel
- 2 分｜Pet 1 — 0..* Vaccination 0..* — 1 Vet
- 4 分｜写法

</details>

<a id="m2-3"></a>

### m2-3　Q3 first-cut DCD

`画图` `20 分` `难度 ★★★` `first-cut`

Draw a first-cut design class diagram for the use case **Adopt pets**. (20 marks)

<details><summary>中文翻译</summary>

为“领养宠物”画 first-cut DCD。

</details>

<details><summary>参考答案</summary>

![参考答案](img/m2-fc.svg)

Adoption → Pet 多画一条也可以。

</details>

<details><summary>得分点</summary>

- 3 分｜类：Adopter、Pet、Adoption、Vaccination；没有 Kennel、Vet
- 4 分｜属性照抄，- 和类型
- 3 分｜«controller» AdoptHandler
- 4 分｜控制器 → Adopter、控制器 → Pet
- 3 分｜Adopter → Adoption、Pet → Vaccination
- 3 分｜写法

</details>

<a id="m2-4"></a>

### m2-4　Q4 design SSD

`画图` `25 分` `难度 ★★★` `design-ssd`

Draw a design SSD for the use case **Adopt pets**. Include the view layer and the data access layer. (25 marks)

<details><summary>中文翻译</summary>

为“领养宠物”画 design SSD，包括视图层和数据访问层。

</details>

<details><summary>提示 1：用什么</summary>

先自己推出分析 SSD，当外层：

![分析 SSD](img/m2-ssd.svg)

</details>

<details><summary>提示 2：骨架</summary>

四个对象：aA、aP、aV（最近一次打针）、aD。领养编号从哪条线第一次回来？

</details>

<details><summary>参考答案</summary>

![参考答案](img/m2-ds.svg)

</details>

<details><summary>得分点</summary>

- 5 分｜外层：verifyAdopter、adoptPet 和返回；Loop 只圈第二段
- 5 分｜对象齐全：页面、控制器、四个对象、四个 DA
- 3 分｜控制器建 aA、aP；aP 建 aV；资料回到职员
- 2 分｜先 get，再 Alt [status not "available"]
- 3 分｜[else]：aA 建 aD，adoptionNo 从 insertAdoption 返回，一层层回去
- 2 分｜markAdopted() + updatePet(aP)
- 5 分｜写法

</details>

<a id="m2-5"></a>

### m2-5　Q5 complete DCD

`画图` `15 分` `难度 ★★★` `complete-dcd`

Based on your design SSD, draw the complete DCD for **Adopt pets**. (15 marks)

<details><summary>中文翻译</summary>

按你自己的 design SSD，画出“领养宠物”的 complete DCD。

</details>

<details><summary>参考答案</summary>

![参考答案](img/m2-cdc.svg)

以你自己的 Q4 为准。

</details>

<details><summary>得分点</summary>

- 3 分｜控制器：verifyAdopter、adoptPet
- 8 分｜每个领域类的方法和自己的 Q4 对得上，参数写了
- 2 分｜没有写 DA、页面、返回
- 2 分｜写法：+方法(参数)，类、属性、箭头原样

</details>

