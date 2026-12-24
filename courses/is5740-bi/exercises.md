<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 管理支持与商业智能　练习册

先做，再点开答案。写代码、手写 SQL、画图和简答题建议写在纸上，写完按得分点自己打分。

[一、BI、BA、AI 和数据探索](#sec-0) · [二、没有 target 的方法](#sec-1) · [三、回归](#sec-2) · [四、数据准备](#sec-3) · [五、树、集成、神经网络](#sec-4) · [六、选模型和考场](#sec-5)

<a id="sec-0"></a>

## 一、BI、BA、AI 和数据探索

<a id="map-01"></a>

### map-01　用哪种方法

`分类` `难度 ★` `bi-map`

可选：线性回归 / 逻辑回归 / 聚类 / 关联规则

1. 猜每家分店下个月的营业额
2. 猜一位客人会不会取消订单
3. 把会员分成几种，给每种不同优惠
4. 找出常常一起放进购物车的商品
5. 猜一套公寓的月租
6. 猜一封邮件是不是诈骗

<details><summary>答案和解析</summary>

1. 线性回归
2. 逻辑回归
3. 聚类
4. 关联规则
5. 线性回归
6. 逻辑回归

先问有没有要猜的结果。数字 → 线性回归；是或否 → 逻辑回归；没有结果 → 聚类或关联规则。

</details>

<a id="map-02"></a>

### map-02　哪一句说对了预测性分析

`选择` `难度 ★` `bi-map`

- **A.** 它不需要历史资料
- **B.** 它把顾客分成几群，没有目标变量
- **C.** 它用已经知道结果的历史资料训练模型，再去猜新的情况
- **D.** 它直接决定公司应该做什么

<details><summary>答案和解析</summary>

**C**

预测性分析需要 target 已知的旧资料。B 是描述性（聚类），D 是指导性。

</details>

<a id="map-03"></a>

### map-03　描述、预测、指导

`分类` `难度 ★★` `bi-map`

可选：描述性 / 预测性 / 指导性

1. 仪表板显示上季每个地区的退货率
2. 模型算出每张订单迟到的概率
3. 系统按预测的迟到概率，决定派几辆车、走哪条路
4. 把 8,000 位读者分成四群，各说出特点
5. 按过去三年的资料估计下个月的用电量

<details><summary>答案和解析</summary>

1. 描述性
2. 预测性
3. 指导性
4. 描述性
5. 预测性

发生了什么 / 会发生什么 / 应该怎么做。

</details>

<a id="map-04"></a>

### map-04　说出方法和理由

`简答` `4 分` `难度 ★★` `bi-map`

A gym wants to know which members are likely to quit next month, so that it can call them first. Which type of analysis and which method would you suggest? Why? (4 marks)

<details><summary>中文翻译</summary>

健身房想知道哪些会员下个月可能退会，好先打电话给他们。你建议哪一类分析、哪种方法？为什么？

</details>

<details><summary>提示 1：用什么</summary>

模板“用哪种方法”：方法 + target 是什么 + 为什么。

</details>

<details><summary>参考答案</summary>

The gym should use predictive analytics. A suitable method is logistic regression (or a decision tree), because the target is binary: a member quits or stays. The gym has historical data in which the result is already known, so a model can learn from it and give each member a probability of quitting. The gym then calls the members with the highest probabilities first.

</details>

<details><summary>得分点</summary>

- 1 分｜predictive
- 1 分｜逻辑回归（决策树、集成、神经网络也对）
- 1 分｜target 是 quit / stay，两种结果
- 1 分｜用已知结果的历史资料，或说明怎么用概率

</details>

<a id="exp-01"></a>

### exp-01　选图

`选择` `难度 ★` `explore`

想看“18 到 65 岁的客人，年龄集中在哪一段”，用哪种图？

- **A.** 饼图
- **B.** 折线图
- **C.** 直方图
- **D.** 散点图

<details><summary>答案和解析</summary>

**C**

一列数字的分布用直方图。散点图要两列数字；折线图看时间；饼图看几类各占几成。

</details>

<a id="exp-02"></a>

### exp-02　平均数和中位数

`手算` `3 分` `难度 ★` `explore`

五天的客人数：12、15、14、16、63。算平均数和中位数。

<details><summary>提示</summary>

中位数先从小到大排：12、14、15、16、63。

</details>

<details><summary>答案和步骤</summary>

- 平均数：**24**
- 中位数：**15**

平均 = 120 ÷ 5 = 24；排好以后中间是 15。63 把平均数拉高了，中位数更能代表平常的一天。

</details>

<a id="exp-03"></a>

### exp-03　偏度 1.42

`选择` `难度 ★★` `explore`

变量 Donation 的偏度是 1.42。哪个说法对？

- **A.** 左偏，平均数小于中位数
- **B.** 大致对称
- **C.** 高度右偏，少数很大的捐款把平均数拉高
- **D.** 大多数人捐得很多

<details><summary>答案和解析</summary>

**C**

大于 1 是高度偏，正数是右偏：尾巴在右，有少数特别大的值。大多数人其实捐得不多。

</details>

<a id="exp-04"></a>

### exp-04　离群值的界线

`手算` `4 分` `难度 ★★` `explore`

Q1 = 40，Q3 = 64。算 IQR、上限、下限。

<details><summary>提示</summary>

上限 = Q3 + 1.5 × IQR；下限 = Q1 − 1.5 × IQR。

</details>

<details><summary>答案和步骤</summary>

- IQR：**24**
- 上限：**100**
- 下限：**4**

IQR = 64 − 40 = 24；1.5 × 24 = 36；上限 64 + 36 = 100；下限 40 − 36 = 4。

</details>

<a id="exp-05"></a>

### exp-05　相关系数 −0.72

`选择` `难度 ★` `explore`

广告次数和退订率的相关系数是 −0.72。哪一句对？

- **A.** 广告越多，退订率越高
- **B.** 两者没有关系
- **C.** 广告越多，退订率通常越低，但不能只凭这个数说是广告造成的
- **D.** 广告造成退订率下降 72%

<details><summary>答案和解析</summary>

**C**

负号是一个大、另一个小；相关不等于因果，−0.72 也不是百分比。

</details>

<a id="sec-1"></a>

## 二、没有 target 的方法

<a id="aso-01"></a>

### aso-01　三个数算一遍

`手算` `4 分` `难度 ★★` `assoc`

200 张订单：买雨伞的 40 张，买雨靴的 50 张，两样都买的 20 张。规则：雨伞 → 雨靴。算 support、confidence、lift（写成小数）。

<details><summary>提示</summary>

lift = confidence ÷ 雨靴自己的比例。

</details>

<details><summary>答案和步骤</summary>

- support：**0.1**
- confidence：**0.5**
- lift：**2**

support = 20 ÷ 200 = 0.10；confidence = 20 ÷ 40 = 0.50；雨靴本来占 50 ÷ 200 = 0.25；lift = 0.50 ÷ 0.25 = 2。

</details>

<a id="aso-02"></a>

### aso-02　置信度很高的规则

`选择` `难度 ★★` `assoc`

规则“买任何蔬菜 → 买购物袋”的置信度 88%，而全部顾客里本来就有 90% 买购物袋。怎么看？

- **A.** 88% 很高，这条规则很有用
- **B.** lift 约 0.98，买蔬菜的人并没有更常买袋子，没什么用
- **C.** lift 约 1.78，应该把两样放在一起
- **D.** 不知道 support，所以不能判断关系方向

<details><summary>答案和解析</summary>

**B**

lift = 0.88 ÷ 0.90 ≈ 0.98，小于 1。看有没有关系要看 lift，不看 confidence。

</details>

<a id="aso-03"></a>

### aso-03　前项和后项

`选择` `难度 ★` `assoc`

规则 {尿布, 湿巾} → {奶粉}，confidence 60%。哪一句对？

- **A.** 60% 的顾客三样都买
- **B.** 买奶粉的人里，60% 也买尿布和湿巾
- **C.** 同时买尿布和湿巾的人里，60% 也买奶粉
- **D.** 奶粉的销量占 60%

<details><summary>答案和解析</summary>

**C**

confidence 的分母是箭头**左边**（前项）的人。A 说的是 support，B 把方向反过来了。

</details>

<a id="aso-04"></a>

### aso-04　解释一条规则并给建议

`简答` `5 分` `难度 ★★` `assoc`

In a bakery, the rule Bread → Butter has support 50%, confidence 71.4% and lift 1.19. Explain each number and give one suggestion. (5 marks)

<details><summary>中文翻译</summary>

面包店的规则 Bread → Butter：支持度 50%，置信度 71.4%，提升度 1.19。解释每个数，并给一个建议。

</details>

<details><summary>提示 1：用什么</summary>

用模板“解释一条关联规则”。

</details>

<details><summary>参考答案</summary>

Support 50%: half of all transactions contain both bread and butter. Confidence 71.4%: among customers who buy bread, 71.4% also buy butter. Lift 1.19 is greater than 1: customers who buy bread are 1.19 times as likely to buy butter as customers in general. The bakery can put butter next to the bread or sell them as a breakfast bundle.

</details>

<details><summary>得分点</summary>

- 1 分｜support，分母是全部小票
- 1.5 分｜confidence，分母是买面包的人
- 1.5 分｜lift 和 1 比，正向关系
- 1 分｜合理的建议

</details>

<a id="clu-01"></a>

### clu-01　哪一句是错的

`选择` `难度 ★` `cluster`

关于聚类，哪一句**不对**？

- **A.** 没有目标变量
- **B.** 同一群里的人应该彼此相似
- **C.** 可以用误分率判断分得对不对
- **D.** 分群前通常要标准化变量

<details><summary>答案和解析</summary>

**C**

误分率要有正确答案（target）才能算。聚类没有答案，只能看群内像不像、群和群分得开不开、说不说得通。

</details>

<a id="clu-02"></a>

### clu-02　为什么要标准化

`选择` `难度 ★★` `cluster`

用“年收入（元）”和“每月到店次数”做 K-means，没有标准化。会怎样？

- **A.** 收入的数字大很多，距离几乎全由收入决定
- **B.** 次数会变得更重要
- **C.** K 会自动变大
- **D.** 没有影响

<details><summary>答案和解析</summary>

**A**

差 10,000 元和差 10 次，在距离里前者大一千倍。标准化让两个变量的分量差不多。

</details>

<a id="clu-03"></a>

### clu-03　K-means 的次序

`分类` `难度 ★★` `cluster`

可选：第 1 步 / 第 2 步 / 第 3 步 / 第 4 步

1. 重复，直到没有人换群
2. 随便放 K 个中心
3. 把中心移到自己那群人的平均位置
4. 每个人归到最近的中心

<details><summary>答案和解析</summary>

1. 第 4 步
2. 第 1 步
3. 第 3 步
4. 第 2 步

放中心 → 找最近 → 移到平均 → 重复。

</details>

<a id="clu-04"></a>

### clu-04　描述三群用户

`简答` `6 分` `难度 ★★` `cluster`

CoffeeGo divided its app users into three clusters. Describe each cluster and suggest one action for each. MobileShare is the share of orders placed by phone. (6 marks)

<details><summary>中文翻译</summary>

CoffeeGo 把 App 用户分成三群。描述每一群，各给一个做法。MobileShare 是用手机下单的比例。

</details>

> [!NOTE]
> | Cluster | Percent | VisitsPerMonth | SpendPerVisit ($) | MobileShare |
> |---|---|---|---|---|
> | 1 | 33.7% | 14.1 | 30.9 | 0.85 |
> | 2 | 19.9% | 4.7 | 96.1 | 0.24 |
> | 3 | 46.4% | 4.1 | 42.5 | 0.72 |
> | Overall | 100.0% | 7.6 | 49.2 | 0.67 |

<details><summary>提示 1：用什么</summary>

每一群：名字 + 占几成 + 一两项和 Overall 比 + 做法。

</details>

<details><summary>参考答案</summary>

Cluster 1 (33.7%), regular mobile users: they visit 14.1 times a month, about twice the average of 7.6, but spend only $30.9 per visit. Offer a monthly pass or points.
Cluster 2 (19.9%), occasional big spenders: they spend $96.1 per visit, almost twice the average of $49.2, and rarely order by phone (0.24). Offer group sets and table booking.
Cluster 3 (46.4%), light users: the largest group, but both visits (4.1) and spending ($42.5) are below average. Send a second-cup discount to bring them back more often.

</details>

<details><summary>得分点</summary>

- 2 分｜第 1 群：特点和整体比 + 做法
- 2 分｜第 2 群
- 2 分｜第 3 群

</details>

<a id="sec-2"></a>

## 三、回归

<a id="lin-01"></a>

### lin-01　模型显著看哪里

`选择` `难度 ★` `linear`

判断**整个**线性回归模型是否显著，看？

- **A.** 每个变量的 p 值都小于 0.05
- **B.** F 检验的 p 值小于 0.05
- **C.** R² 大于 0.5
- **D.** 截距的 p 值

<details><summary>答案和解析</summary>

**B**

F 检验问“是不是所有系数都是 0”。R² 说解释了多少，不是显著性；个别变量不显著，模型照样可以显著。

</details>

<a id="lin-02"></a>

### lin-02　0/1 变量的系数

`选择` `难度 ★★` `linear`

目标是月薪（元），变量 HasLicence（有执照 = 1）的系数是 2,400，p = 0.003。哪一句对？

- **A.** 执照每多一张，月薪多 2,400 元
- **B.** 有执照的人月薪是 2,400 元
- **C.** 其他条件不变，有执照的人平均比没有执照的人每月多 2,400 元
- **D.** 这个变量不显著

<details><summary>答案和解析</summary>

**C**

0/1 变量说的是 1 那组比 0 那组。0.003 < 0.05，显著。

</details>

<a id="lin-03"></a>

### lin-03　p = 0.0493

`选择` `难度 ★★` `linear`

变量 Parking 的 p 值是 0.0493，用 0.05 的标准。结论是？

- **A.** 显著，因为 0.0493 小于 0.05
- **B.** 不显著，因为很接近 0.05
- **C.** 不显著，因为不是 <.0001
- **D.** 不能判断，要看 R²

<details><summary>答案和解析</summary>

**A**

小于就是小于。标准先定好，不因为“很接近”就改。

</details>

<a id="lin-04"></a>

### lin-04　模型显著吗，解释了多少

`简答` `5 分` `难度 ★★` `linear`

A linear regression predicts the monthly sales of 180 restaurants. The output shows F Value = 108.83, Pr > F < .0001 and R-Square = 0.7577. Is the model statistically significant? Interpret the R-square. (5 marks)

<details><summary>中文翻译</summary>

线性回归猜 180 家餐厅的月销售额。输出：F = 108.83，p < .0001，R² = 0.7577。模型显著吗？解释 R²。

</details>

<details><summary>参考答案</summary>

Yes. The F value is 108.83 and its p-value is below .0001, which is smaller than 0.05. We reject the hypothesis that all coefficients are zero, so the model is statistically significant. The R-square is 0.7577: the input variables together explain about 75.8% of the variation in monthly sales.

</details>

<details><summary>得分点</summary>

- 1 分｜结论：显著
- 2 分｜F 值和 p 值，和 0.05 比
- 1 分｜拒绝“全部系数为 0”
- 1 分｜R²：解释了变化的 75.8%

</details>

<a id="lin-05"></a>

### lin-05　哪些变量显著，各是什么意思

`简答` `6 分` `难度 ★★` `linear`

Sales are measured in thousand dollars. Which variables are significant? Interpret Seats, Delivery (1 = offers delivery) and WalkMinutes (minutes from the metro). (6 marks)

<details><summary>中文翻译</summary>

销售额单位是千元。哪些变量显著？解释 Seats、Delivery（1 = 有外卖）、WalkMinutes（离地铁步行几分钟）。

</details>

> [!NOTE]
> | Variable | Estimate | Pr > \|t\| |
> |---|---|---|
> | Intercept | 57.26 | 0.0639 |
> | Seats | 2.063 | <.0001 |
> | AdSpend | 4.047 | <.0001 |
> | Rating | 6.836 | 0.3424 |
> | Delivery | 35.42 | <.0001 |
> | WalkMinutes | −2.342 | <.0001 |

<details><summary>提示 1：用什么</summary>

三个字眼：holding other variables constant / on average / compared with。

</details>

<details><summary>参考答案</summary>

Seats, AdSpend, Delivery and WalkMinutes are significant, because their p-values are below 0.05. Rating is not significant (0.3424 > 0.05).
Holding other variables constant: one more seat increases monthly sales by $2,063 on average; restaurants with delivery sell $35,420 more than those without; one more minute from the metro reduces monthly sales by $2,342 on average.

</details>

<details><summary>得分点</summary>

- 1.5 分｜四个显著的变量，和 0.05 比
- 0.5 分｜Rating 不显著
- 1 分｜holding other variables constant
- 1 分｜Seats，方向和单位
- 1 分｜Delivery：有的比没有的
- 1 分｜WalkMinutes：负数是减少

</details>

<a id="log-01"></a>

### log-01　概率变 odds

`手算` `3 分` `难度 ★` `logistic`

p = 0.8 时，odds 是多少？p = 0.5 呢？

<details><summary>答案和步骤</summary>

- p=0.8 的 odds：**4**
- p=0.5 的 odds：**1**

0.8 ÷ 0.2 = 4（四比一）；0.5 ÷ 0.5 = 1。

</details>

<a id="log-02"></a>

### log-02　OR = 0.75

`选择` `难度 ★` `logistic`

变量 Discount 的 odds ratio 是 0.75，目标是“取消订单”。哪一句对？

- **A.** 有折扣，取消的概率是 75%
- **B.** 有折扣，取消的 odds 多 75%
- **C.** 其他条件不变，有折扣的客人取消的 odds 少 25%
- **D.** Discount 的 Estimate 是正数

<details><summary>答案和解析</summary>

**C**

1 − 0.75 = 25%，减少的是 odds。OR 小于 1 ↔ Estimate 是负数。

</details>

<a id="log-03"></a>

### log-03　正向还是反向

`分类` `难度 ★★` `logistic`

可选：odds 变大 / odds 变小 / 没有显著影响

1. Estimate 0.42，p <.0001
2. OR 0.63，p 0.0020
3. OR 1.08，p 0.0001
4. Estimate −0.018，p 0.0310
5. OR 1.35，p 0.2140

<details><summary>答案和解析</summary>

1. odds 变大
2. odds 变小
3. odds 变大
4. odds 变小
5. 没有显著影响

先看 p。显著的，再看 Estimate 和 0 比，或 OR 和 1 比。

</details>

<a id="log-04"></a>

### log-04　和谁比

`选择` `难度 ★★` `logistic`

Channel 有 Search、Social、TV 三种，参照组是 Search。Social 的 OR = 1.65。哪一句对？

- **A.** Social 的客人离开的 odds 是所有客人的 1.65 倍
- **B.** Social 的客人离开的 odds 是 Search 客人的 1.65 倍
- **C.** Social 的客人离开的 odds 是 TV 客人的 1.65 倍
- **D.** Search 的客人离开的 odds 多 65%

<details><summary>答案和解析</summary>

**B**

类别变量永远和参照组比。

</details>

<a id="log-05"></a>

### log-05　逻辑回归模型显著吗

`简答` `4 分` `难度 ★★` `logistic`

The output of a logistic regression shows: Likelihood Ratio chi-square 426.7, DF 6, Pr > ChiSq < .0001. Is the model significant? Explain. (4 marks)

<details><summary>中文翻译</summary>

逻辑回归输出：Likelihood Ratio 卡方 426.7，自由度 6，p < .0001。模型显著吗？说明。

</details>

<details><summary>参考答案</summary>

Yes. The likelihood ratio chi-square is 426.7 with 6 degrees of freedom, and its p-value is below .0001, smaller than 0.05. We reject the hypothesis that all coefficients are zero. At least one input helps to predict whether a student finishes the course.

</details>

<details><summary>得分点</summary>

- 1 分｜结论
- 2 分｜Likelihood Ratio 的数字和 p，和 0.05 比
- 1 分｜拒绝全部系数为 0，或至少一个有用

</details>

<a id="log-06"></a>

### log-06　解释 odds ratio

`简答` `6 分` `难度 ★★★` `logistic`

LearnUp predicts whether a student finishes a course. The reference plan is Monthly. Interpret the odds ratios of FirstWeekHours, Paid (1 = paid user) and PlanTeam, and say whether Age matters. (6 marks)

<details><summary>中文翻译</summary>

LearnUp 猜学生会不会学完。方案的参照组是 Monthly。解释 FirstWeekHours、Paid（1 = 付费）、PlanTeam 的 OR，并说 Age 有没有影响。

</details>

> [!NOTE]
> | Parameter | Estimate | Pr > ChiSq | Odds Ratio |
> |---|---|---|---|
> | FirstWeekHours | 0.3551 | <.0001 | 1.426 |
> | Age | −0.0011 | 0.8584 | 0.999 |
> | Reminders | 0.0770 | 0.0001 | 1.080 |
> | Paid | 0.6115 | <.0001 | 1.843 |
> | PlanYearly | 0.7143 | <.0001 | 2.043 |
> | PlanTeam | 1.0092 | <.0001 | 2.743 |

<details><summary>参考答案</summary>

Holding other variables constant: one more study hour in the first week increases the odds of finishing by 42.6%; paid users have 1.843 times the odds of free users (84.3% higher); students on the team plan have 2.743 times the odds of students on the monthly plan. Age is not significant (p = 0.8584 > 0.05), so there is no evidence that it matters.

</details>

<details><summary>得分点</summary>

- 1 分｜holding other variables constant
- 1.5 分｜FirstWeekHours：每多一小时，odds 多 42.6%
- 1.5 分｜Paid：和免费用户比
- 1 分｜PlanTeam：和 Monthly 比
- 1 分｜Age 不显著

</details>

<a id="eva-01"></a>

### eva-01　四格算三率

`手算` `5 分` `难度 ★★` `evaluate`

200 位病人，模型猜谁会爽约：TP 30、FN 20、FP 15、TN 135。算 accuracy、sensitivity、specificity（写成小数）。

<details><summary>答案和步骤</summary>

- accuracy：**0.825**
- sensitivity：**0.6**
- specificity：**0.9**

accuracy = (30 + 135) ÷ 200 = 0.825；sensitivity = 30 ÷ 50 = 0.60；specificity = 135 ÷ 150 = 0.90。

</details>

<a id="eva-02"></a>

### eva-02　96% 准确率好不好

`选择` `难度 ★★` `evaluate`

1,000 笔交易里 40 笔是诈骗。模型准确率 96%。哪一句最合适？

- **A.** 96% 很高，直接用
- **B.** 全部猜“不是诈骗”也有 96%，要看 sensitivity 抓到几笔
- **C.** 应该把诈骗的资料删掉
- **D.** 准确率高于 95% 就代表显著

<details><summary>答案和解析</summary>

**B**

基准 = 960 ÷ 1,000 = 96%。模型可能一笔都没抓到。结果很不平均时看 sensitivity。

</details>

<a id="eva-03"></a>

### eva-03　cut-off 从 0.5 降到 0.3

`选择` `难度 ★★` `evaluate`

会发生什么？

- **A.** sensitivity 和 specificity 都升
- **B.** sensitivity 升，specificity 降
- **C.** sensitivity 降，specificity 升
- **D.** 准确率一定升

<details><summary>答案和解析</summary>

**B**

更容易猜“是”，抓到更多，也误报更多。准确率不一定。

</details>

<a id="eva-04"></a>

### eva-04　哪条界线更便宜

`手算` `4 分` `难度 ★★` `evaluate`

漏掉一个（FN）亏 $50，误报一个（FP）亏 $10。cut-off 0.5：FN 80、FP 60。cut-off 0.3：FN 30、FP 200。各要多少钱？

<details><summary>答案和步骤</summary>

- cut-off 0.5：**4600**
- cut-off 0.3：**3500**

80 × 50 + 60 × 10 = 4,000 + 600 = 4,600；30 × 50 + 200 × 10 = 1,500 + 2,000 = 3,500 → 0.3 比较便宜。

</details>

<a id="eva-05"></a>

### eva-05　剧院要不要改界线

`简答` `6 分` `难度 ★★★` `evaluate`

A theatre predicts no-shows for 800 bookings. A missed no-show costs $60 (an empty seat). A false alarm costs $25 (compensation for a double-sold seat). Calculate the accuracy at cut-off 0.5 and the total cost at both cut-offs. Which cut-off do you recommend? (6 marks)

<details><summary>中文翻译</summary>

剧院猜 800 张订单里谁不来。漏掉一个爽约亏 $60（空座位），误报一个亏 $25（一个座位卖了两次，要赔钱）。算 0.5 时的准确率、两条界线的总成本，建议用哪一条？

</details>

> [!NOTE]
> | Cut-off | TP | FN | FP | TN |
> |---|---|---|---|---|
> | 0.5 | 134 | 111 | 91 | 464 |
> | 0.3 | 181 | 64 | 151 | 404 |

<details><summary>参考答案</summary>

Accuracy at 0.5 = (134 + 464) / 800 = 74.8%. The baseline, predicting that everyone comes, is 555 / 800 = 69.4%.
Cost at 0.5 = 111 × 60 + 91 × 25 = 6,660 + 2,275 = $8,935. Cost at 0.3 = 64 × 60 + 151 × 25 = 3,840 + 3,775 = $7,615.
I recommend 0.3. It saves $1,320, because a missed no-show costs more than a false alarm, although the accuracy falls slightly to 73.1%.

</details>

<details><summary>得分点</summary>

- 1.5 分｜准确率 74.8%
- 1.5 分｜0.5 的成本
- 1.5 分｜0.3 的成本
- 1.5 分｜选 0.3，理由：漏掉比误报贵

</details>

<a id="sec-3"></a>

## 四、数据准备

<a id="pre-01"></a>

### pre-01　怎么处理

`分类` `难度 ★` `prepare`

可选：填补 / 过滤或改正 / 转换 / 不用处理

1. 年龄有 4% 没填
2. 体温写成 366 度
3. 消费金额偏度 2.3
4. 身高偏度 0.1，没有缺失
5. 订单数量出现 −3

<details><summary>答案和解析</summary>

1. 填补
2. 过滤或改正
3. 转换
4. 不用处理
5. 过滤或改正

缺 → 填；不可能 → 改正或过滤；高度偏 → 取 log。偏度在 ±0.5 以内大致对称。

</details>

<a id="pre-02"></a>

### pre-02　填补的目的

`选择` `难度 ★★` `prepare`

对回归模型来说，填补缺失值最主要的目的是？

- **A.** 减少偏态
- **B.** 让准确率一定变高
- **C.** 留住有缺失的观测，不让整行被丢掉
- **D.** 把类别变成数字

<details><summary>答案和解析</summary>

**C**

回归会排除有缺失的整行。减少偏态是转换的目的；没有任何做法保证准确率一定变高。

</details>

<a id="pre-03"></a>

### pre-03　哪个模型不怕缺失

`选择` `难度 ★★` `prepare`

- **A.** 线性回归
- **B.** 逻辑回归
- **C.** 神经网络
- **D.** 决策树

<details><summary>答案和解析</summary>

**D**

树可以把“缺失”当成一种情况来分。其他三种都要先填补，否则丢掉整行。

</details>

<a id="pre-04"></a>

### pre-04　取 log 以后

`选择` `难度 ★★` `prepare`

把 Income 取 log 后，验证误分率从 0.181 变成 0.186。应该？

- **A.** 仍然用取 log 的，因为转换总是比较好
- **B.** 用原来的，因为验证集上没有变好
- **C.** 看训练集再决定
- **D.** 把 Income 删掉

<details><summary>答案和解析</summary>

**B**

转换不保证有用。以验证集为准：0.181 < 0.186。

</details>

<a id="pre-05"></a>

### pre-05　三个问题怎么处理

`简答` `5 分` `难度 ★★` `prepare`

Before building a neural network, an analyst finds: (1) 12% of the customers have no value for Age; (2) three customers have a monthly fee of −$20; (3) TotalSpend has a skewness of 2.1. What should be done, and why? (5 marks)

<details><summary>中文翻译</summary>

建神经网络前发现：(1) 12% 的客人没有年龄；(2) 三位客人的月费是 −20 元；(3) TotalSpend 的偏度 2.1。各怎么处理，为什么？

</details>

<details><summary>提示 1：用什么</summary>

模板“数据准备”。

</details>

<details><summary>参考答案</summary>

(1) Impute the missing ages with the mean or median; otherwise the neural network drops these customers, and 12% of the data is lost. (2) A negative fee is impossible, so it is an input error: correct it or filter these records. (3) 2.1 is greater than 1, so TotalSpend is highly right-skewed; apply a log transformation to reduce the influence of a few very large values. We then check on the validation data whether the model improves.

</details>

<details><summary>得分点</summary>

- 2 分｜填补 + 神经网络会丢掉有缺失的行
- 1 分｜不可能的值：改正或过滤
- 2 分｜高度右偏，log；要在验证集上确认

</details>

<a id="sec-4"></a>

## 五、树、集成、神经网络

<a id="tre-01"></a>

### tre-01　沿着树走

`选择` `难度 ★` `tree`

剧院的树：送的票（FreeTicket = 1）且提前超过 16 天 → 叶子 4，77.6% 不来。一张送的票，提前 10 天订，走到哪里？

![剧院爽约的树](img/tree.svg)

- **A.** 叶子 1，猜会来
- **B.** 叶子 2，猜会来
- **C.** 叶子 3（29.3%），猜会来
- **D.** 叶子 4（77.6%），猜不来

<details><summary>答案和解析</summary>

**C**

送票 → 往右；10 ≤ 16 → 往左，叶子 3，29.3% < 50% → 猜会来。

</details>

<a id="tre-02"></a>

### tre-02　算 Gini

`手算` `4 分` `难度 ★★` `tree`

一个节点有 10 个人，8 个买、2 个不买。Gini 是多少？5 个买、5 个不买呢？

<details><summary>提示</summary>

1 − (p₁² + p₂²)

</details>

<details><summary>答案和步骤</summary>

- 8 比 2：**0.32**
- 5 比 5：**0.5**

1 − (0.64 + 0.04) = 0.32；1 − (0.25 + 0.25) = 0.5，最不纯。

</details>

<a id="tre-03"></a>

### tre-03　选哪一刀

`选择` `难度 ★★` `tree`

切之前 entropy = 1。切法 X 之后加权 entropy 0.72；切法 Y 之后 0.55。选？

- **A.** X，因为 0.72 比较大
- **B.** Y，因为 information gain 是 0.45，比 X 的 0.28 大
- **C.** 一样好
- **D.** 要先看测试集

<details><summary>答案和解析</summary>

**B**

信息增益 = 切前 − 切后。1 − 0.55 = 0.45 > 1 − 0.72 = 0.28。切后越纯（越小）越好。

</details>

<a id="tre-04"></a>

### tre-04　几片叶子

`选择` `难度 ★★` `tree`

| 叶子 | 训练 | 验证 |
|---|---|---|
| 3 | 0.210 | 0.232 |
| 5 | 0.188 | 0.205 |
| 7 | 0.171 | 0.205 |
| 12 | 0.140 | 0.226 |

最好的树有几片叶子？

- **A.** 3
- **B.** 5
- **C.** 7
- **D.** 12

<details><summary>答案和解析</summary>

**B**

验证误分率 5 片和 7 片一样最低，选简单的 5 片。12 片训练最低，但验证变差，是过拟合。

</details>

<a id="tre-05"></a>

### tre-05　找最佳大小并解释

`简答` `5 分` `难度 ★★` `tree`

Use the pruning table of the theatre data. What is the optimal number of leaves? What happens when the tree has 40 leaves? (5 marks)

<details><summary>中文翻译</summary>

按剧院的剪枝表，最佳叶子数是多少？40 片时发生了什么？

</details>

> [!NOTE]
> | Leaves | Train | Valid |
> |---|---|---|
> | 2 | 0.2250 | 0.2750 |
> | 3 | 0.1613 | 0.2175 |
> | 6 | 0.1562 | 0.2075 |
> | 8 | 0.1562 | 0.2075 |
> | 10 | 0.1500 | 0.2137 |
> | 40 | 0.1225 | 0.2325 |

<details><summary>参考答案</summary>

The optimal size is 6 leaves. Its validation misclassification rate, 0.2075, is the lowest; 8 leaves give the same rate, so we choose the simpler tree. With 40 leaves the training rate falls to 0.1225, but the validation rate rises to 0.2325. The tree has learned noise in the training data: it is overfitting and will predict new customers less accurately.

</details>

<details><summary>得分点</summary>

- 1 分｜6 片
- 1.5 分｜验证误分率最低 0.2075
- 0.5 分｜和 8 片一样，选简单的
- 2 分｜40 片：训练降、验证升 → overfitting

</details>

<a id="tre-06"></a>

### tre-06　树的优点和缺点

`简答` `4 分` `难度 ★★` `tree`

Give two advantages and two disadvantages of a decision tree. (4 marks)

<details><summary>中文翻译</summary>

写出决策树的两个优点和两个缺点。

</details>

<details><summary>参考答案</summary>

Advantages: the rules are easy to read and explain; it handles missing values and outliers, and needs little data preparation. Disadvantages: it easily overfits when it grows too large; a small change in the data can give a very different tree.

</details>

<details><summary>得分点</summary>

- 2 分｜两个优点，各 1 分
- 2 分｜两个缺点，各 1 分

</details>

<a id="ens-01"></a>

### ens-01　随机森林还是梯度提升

`分类` `难度 ★` `ensemble`

可选：随机森林 / 梯度提升

1. 每棵树各自独立，最后投票
2. 后一棵树专门补前一棵树的错
3. 每次分裂只随机看一部分变量
4. 树是一棵接一棵种出来的
5. 轮数太多容易过拟合

<details><summary>答案和解析</summary>

1. 随机森林
2. 梯度提升
3. 随机森林
4. 梯度提升
5. 梯度提升

森林是“同时、投票”，提升是“接力、补错”。

</details>

<a id="ens-02"></a>

### ens-02　训练误分率 0

`选择` `难度 ★★` `ensemble`

梯度提升：训练 0.000，验证 0.218。随机森林：训练 0.146，验证 0.204。选哪个，为什么？

- **A.** 梯度提升，因为训练集一个都没错
- **B.** 随机森林，因为验证误分率低；梯度提升过拟合了
- **C.** 两个一样好
- **D.** 都不能用，因为训练和验证不一样

<details><summary>答案和解析</summary>

**B**

看验证集。训练 0 而验证 0.218，差距很大，是过拟合的样子。

</details>

<a id="ens-03"></a>

### ens-03　为什么投票会比较准

`选择` `难度 ★★` `ensemble`

- **A.** 因为每棵树都完全一样
- **B.** 因为每棵树错的地方不一样，投票时互相抵消
- **C.** 因为集成不需要训练资料
- **D.** 因为集成最容易解释

<details><summary>答案和解析</summary>

**B**

前提是错得不一样，所以要随机抽人、抽变量。集成的缺点正是难解释。

</details>

<a id="ens-04"></a>

### ens-04　比较两种集成

`简答` `6 分` `难度 ★★` `ensemble`

Explain how a random forest and gradient boosting build their trees. In the theatre data, gradient boosting has a training misclassification rate of 0.0000 and a validation rate of 0.2175; the random forest has 0.1462 and 0.2037. What do these numbers tell you? (6 marks)

<details><summary>中文翻译</summary>

说明随机森林和梯度提升各怎么种树。剧院资料：梯度提升训练 0.0000、验证 0.2175；随机森林 0.1462、0.2037。这些数字说明什么？

</details>

<details><summary>参考答案</summary>

A random forest builds many trees independently. Each tree uses a random sample of customers and random variables, and the forest takes a majority vote. Gradient boosting builds trees one after another; each new tree corrects the errors of the previous ones. Gradient boosting makes no mistake on the training data, but 21.75% on the validation data, so it overfits. The random forest has the lower validation rate, 0.2037, so it predicts new bookings better.

</details>

<details><summary>得分点</summary>

- 1.5 分｜随机森林：独立、随机抽样、投票
- 1.5 分｜梯度提升：一棵接一棵、补错
- 1.5 分｜梯度提升过拟合，引用两个数字
- 1.5 分｜随机森林验证较低，选它

</details>

<a id="nn-01"></a>

### nn-01　算一个神经元

`手算` `3 分` `难度 ★` `neural`

x₁ = 4，x₂ = 1，w₁ = 0.5，w₂ = −1，b = 0.2。z 是多少？

<details><summary>答案和步骤</summary>

- z：**1.2**

4 × 0.5 + 1 × (−1) + 0.2 = 2 − 1 + 0.2 = 1.2

</details>

<a id="nn-02"></a>

### nn-02　数权重

`手算` `3 分` `难度 ★★` `neural`

网络 5-4-1（5 个输入、4 个隐藏神经元、1 个输出）。不算偏置有几个权重？算上偏置呢？

<details><summary>提示</summary>

每两层相乘。偏置：隐藏层和输出层的每个神经元一个。

</details>

<details><summary>答案和步骤</summary>

- 不算偏置：**24**
- 算上偏置：**29**

5 × 4 + 4 × 1 = 24；偏置 4 + 1 = 5；共 29。

</details>

<a id="nn-03"></a>

### nn-03　学习的次序

`分类` `难度 ★` `neural`

可选：第 1 步 / 第 2 步 / 第 3 步 / 第 4 步

1. 误差从右往左传，看每个权重的责任
2. 资料从输入层走到输出层，得到猜测
3. 权重改一点点，再来一轮
4. 把猜测和真正的答案比，算误差

<details><summary>答案和解析</summary>

1. 第 3 步
2. 第 1 步
3. 第 4 步
4. 第 2 步

前向 → 误差 → 反向 → 改权重。

</details>

<a id="nn-04"></a>

### nn-04　第几轮停

`选择` `难度 ★★` `neural`

| 轮 | 训练 | 验证 |
|---|---|---|
| 3 | 0.24 | 0.27 |
| 6 | 0.21 | 0.23 |
| 10 | 0.18 | 0.25 |
| 20 | 0.12 | 0.29 |

停在第几轮？

- **A.** 3
- **B.** 6
- **C.** 10
- **D.** 20

<details><summary>答案和解析</summary>

**B**

验证误差第 6 轮最低。之后训练继续降、验证上升，是过拟合。

</details>

<a id="nn-05"></a>

### nn-05　为什么小网络赢了大网络

`简答` `4 分` `难度 ★★` `neural`

A network with one hidden layer has a validation misclassification rate of 0.214. A deeper network with four hidden layers has a lower training rate but a validation rate of 0.241. Explain why the simpler network wins. (4 marks)

<details><summary>中文翻译</summary>

一层隐藏层的网络，验证误分率 0.214；四层的网络训练更低，但验证是 0.241。解释为什么简单的赢了。

</details>

<details><summary>参考答案</summary>

The deeper network has many more weights, so it can fit the training data very closely, including its noise. This is overfitting: its training error is lower, but its validation error is higher (0.241 against 0.214). The simpler network learns only the general pattern, so it works better on new data.

</details>

<details><summary>得分点</summary>

- 1 分｜参数多，能把训练集的噪音也学进去
- 1 分｜overfitting
- 1 分｜引用验证数字
- 1 分｜简单的学到一般规律，对新资料较准

</details>

<a id="sec-5"></a>

## 六、选模型和考场

<a id="cho-01"></a>

### cho-01　和谁比

`分类` `难度 ★★` `choose`

可选：和 0.05 比 / 和 1 比 / 和整体平均比 / 和其他模型的验证值比

1. F 检验的 p 值
2. odds ratio
3. lift
4. 第 2 群的平均消费
5. 决策树的误分率 0.21
6. Likelihood Ratio 的 p 值

<details><summary>答案和解析</summary>

1. 和 0.05 比
2. 和 1 比
3. 和 1 比
4. 和整体平均比
5. 和其他模型的验证值比
6. 和 0.05 比

每个数字都要有比较的对象，不然没有意思。

</details>

<a id="cho-02"></a>

### cho-02　老板要解释

`选择` `难度 ★★` `choose`

验证误分率：神经网络 0.214，逻辑回归 0.218。总监要向董事会说明“哪些因素影响取消、影响多大”。选？

- **A.** 神经网络，因为最低
- **B.** 逻辑回归：只差 0.004，还能用 odds ratio 说明每个因素
- **C.** 两个都不能用
- **D.** 梯度提升，因为最新

<details><summary>答案和解析</summary>

**B**

差距很小，而神经网络是黑箱。题目问的是解释，就选能解释的。

</details>

<a id="cho-03"></a>

### cho-03　选最好的模型

`简答` `6 分` `难度 ★★★` `choose`

Compare the five models. Which one is the best for predicting no-shows, and which one shows overfitting most clearly? The manager wants a simple rule for the front desk. Which model would you give, and why? (6 marks)

<details><summary>中文翻译</summary>

比较五个模型。猜爽约哪个最好？哪个最明显过拟合？经理想给前台一条简单的规则，你会给哪个模型，为什么？

</details>

> [!NOTE]
> | Model | Train | Valid |
> |---|---|---|
> | Logistic Regression | 0.1850 | 0.2525 |
> | Decision Tree (6 leaves) | 0.1562 | 0.2075 |
> | Random Forest | 0.1462 | 0.2037 |
> | Gradient Boosting | 0.0000 | 0.2175 |
> | Neural Network | 0.2087 | 0.2462 |

<details><summary>参考答案</summary>

The random forest is the best, because its validation misclassification rate is the lowest (0.2037). We use the validation data because the models have already seen the training data. Gradient boosting overfits most clearly: 0.0000 on the training data but 0.2175 on the validation data. For the front desk I would give the decision tree. Its rate is only 0.0038 higher, and its rules are easy to read, for example: free ticket and booked more than 16 days ahead means a likely no-show.

</details>

<details><summary>得分点</summary>

- 2 分｜随机森林，验证最低，说明为什么看验证集
- 2 分｜梯度提升，引用两个数字
- 2 分｜决策树：规则看得懂，只差一点

</details>

