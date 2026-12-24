<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 2：FreshBox 半成品餐盒

题型和模考 1 一样，换一家公司。模考 1 丢分的模板，这次先抄在手边。

- 时间：120 分钟
- 满分：100 分
- 规则：开卷，只看纸质资料，不用计算器和任何电子设备。简答用英文写在纸上。公司和数据都是编的。

<a id="m2-m1"></a>

### m2-m1　Part I Q1

`选择` `2 分` `难度 ★★` `bi-map`

FreshBox delivers meal kits. It wants to predict how many dollars each customer will spend next month. Which method fits best?

<details><summary>中文翻译</summary>

FreshBox 送半成品餐盒，想猜每位客人下个月花多少钱。用哪种方法？

</details>

- **A.** Linear regression
- **B.** Logistic regression
- **C.** Clustering
- **D.** Association rules

<details><summary>答案和解析</summary>

**A**

target 是数字 → 线性回归。

</details>

<a id="m2-m2"></a>

### m2-m2　Part I Q2

`选择` `2 分` `难度 ★★` `explore`

Which chart is best for comparing the medians and the outliers of delivery time in four cities?

<details><summary>中文翻译</summary>

想比较四个城市送货时间的中位数和离群值，用哪种图？

</details>

- **A.** Pie chart
- **B.** Line chart
- **C.** Scatter plot
- **D.** Box plot

<details><summary>答案和解析</summary>

**D**

箱线图直接画出中位数、中间一半和离群点。

</details>

<a id="m2-m3"></a>

### m2-m3　Part I Q3

`选择` `2 分` `难度 ★★` `assoc`

Out of 500 orders, 200 contain soup, 100 contain garlic bread, and 30 contain both. Which statement is correct?

<details><summary>中文翻译</summary>

500 张订单，200 张有汤，100 张有蒜蓉包，30 张两样都有。哪一句对？

</details>

- **A.** The lift is 1.5, so soup buyers prefer garlic bread.
- **B.** The lift is 0.75, so soup buyers are less likely than average to buy garlic bread.
- **C.** The confidence of Soup → Bread is 30%.
- **D.** The support is 15%.

<details><summary>答案和解析</summary>

**B**

confidence = 30 ÷ 200 = 15%；蒜蓉包本来 20%；lift = 0.75。support = 6%。

</details>

<a id="m2-m4"></a>

### m2-m4　Part I Q4

`选择` `2 分` `难度 ★★` `bi-map`

Which task is prescriptive analytics?

<details><summary>中文翻译</summary>

哪一项是指导性分析？

</details>

- **A.** A dashboard of last month's late deliveries
- **B.** A model that gives each customer a probability of leaving
- **C.** A system that decides which coupon to send to each customer to maximise profit
- **D.** A report that groups customers into three segments

<details><summary>答案和解析</summary>

**C**

直接回答“应该怎么做”。A、D 描述性，B 预测性。

</details>

<a id="m2-m5"></a>

### m2-m5　Part I Q5

`选择` `2 分` `难度 ★★` `linear`

In a linear regression the variable Weekend (1 = weekend order) has an estimate of −14.2 and a p-value of 0.041. Which interpretation is correct?

<details><summary>中文翻译</summary>

线性回归里 Weekend（1 = 周末订单）的系数是 −14.2，p = 0.041。怎么解释？

</details>

- **A.** Weekend is not significant because the estimate is negative.
- **B.** Each extra weekend reduces the order value by 14.2%.
- **C.** Holding other variables constant, weekend orders are on average $14.2 lower than weekday orders.
- **D.** Weekend orders are worth −$14.2.

<details><summary>答案和解析</summary>

**C**

0.041 < 0.05 显著；0/1 变量是两组相比；单位是元，不是百分比。

</details>

<a id="m2-m6"></a>

### m2-m6　Part I Q6

`选择` `2 分` `难度 ★★` `logistic`

Which statement about odds ratios is NOT correct?

<details><summary>中文翻译</summary>

关于 odds ratio，哪一句**不对**？

</details>

- **A.** An odds ratio of 1 means no effect.
- **B.** A negative estimate gives an odds ratio below 1.
- **C.** An odds ratio can be negative.
- **D.** An odds ratio of 1.5 means the odds are 50% higher.

<details><summary>答案和解析</summary>

**C**

OR 是 e 的次方，永远大于 0。

</details>

<a id="m2-m7"></a>

### m2-m7　Part I Q7

`选择` `2 分` `难度 ★★` `tree`

The validation misclassification rates of trees with 4, 6, 9 and 14 leaves are 0.198, 0.181, 0.181 and 0.195. Which tree should be chosen?

<details><summary>中文翻译</summary>

4、6、9、14 片叶子的验证误分率是 0.198、0.181、0.181、0.195。选哪棵？

</details>

- **A.** 4 leaves
- **B.** 6 leaves
- **C.** 9 leaves
- **D.** 14 leaves

<details><summary>答案和解析</summary>

**B**

0.181 最低，6 片和 9 片一样，选简单的。

</details>

<a id="m2-m8"></a>

### m2-m8　Part I Q8

`选择` `2 分` `难度 ★★` `evaluate`

Only 5% of customers complain. A model that predicts "no complaint" for everyone has an accuracy of 95%. What is its sensitivity for complaints?

<details><summary>中文翻译</summary>

只有 5% 的客人投诉。全部猜“不投诉”的模型准确率 95%。它对投诉的灵敏度是？

</details>

- **A.** 0%
- **B.** 5%
- **C.** 50%
- **D.** 95%

<details><summary>答案和解析</summary>

**A**

真的投诉的人一个都没抓到，TP = 0。

</details>

<a id="m2-m9"></a>

### m2-m9　Part I Q9

`选择` `2 分` `难度 ★★` `prepare`

Which pair is matched correctly?

<details><summary>中文翻译</summary>

哪一对配得对？

</details>

- **A.** Imputation – reduces skewness
- **B.** Log transformation – reduces the influence of very large values
- **C.** Standardization – fills missing values
- **D.** Filtering – increases the number of observations

<details><summary>答案和解析</summary>

**B**

填补留住观测；标准化统一尺度；过滤会减少观测。

</details>

<a id="m2-m10"></a>

### m2-m10　Part I Q10

`选择` `2 分` `难度 ★★` `neural`

Which statement about neural networks is correct?

<details><summary>中文翻译</summary>

关于神经网络，哪一句对？

</details>

- **A.** More hidden layers always give a lower validation error.
- **B.** Each weight can be read like an odds ratio.
- **C.** They handle missing values without any preparation.
- **D.** The error is passed backward to adjust the weights.

<details><summary>答案和解析</summary>

**D**

反向传播。层数多可能过拟合；权重说不清意思；缺失要先填。

</details>

<a id="m2-q1"></a>

### m2-q1　Part II Q1 描述三群客人

`简答` `6 分` `难度 ★★★` `cluster`

FreshBox divided 1,500 customers into three clusters. PromoShare is the share of boxes bought with a coupon. Describe each cluster. (6 marks)

<details><summary>中文翻译</summary>

FreshBox 把 1,500 位客人分成三群。PromoShare 是用优惠券买的比例。描述每一群。

</details>

> [!NOTE]
> | Cluster | Percent | BoxesPerMonth | PeoplePerBox | PromoShare | Age |
> |---|---|---|---|---|---|
> | 1 | 42.0% | 1.4 | 1.8 | 0.55 | 29.4 |
> | 2 | 30.1% | 2.2 | 2.1 | 0.08 | 56.9 |
> | 3 | 27.9% | 3.6 | 4.2 | 0.15 | 34.1 |
> | Overall | 100.0% | 2.3 | 2.5 | 0.30 | 39.0 |

<details><summary>参考答案</summary>

Cluster 1 (42.0%), young deal hunters: 29.4 years old, they buy only 1.4 boxes a month (average 2.3), and 55% of the boxes use a coupon (average 30%).
Cluster 2 (30.1%), older loyal couples: 56.9 years old (average 39.0), about two people per box, and almost no coupons (8%).
Cluster 3 (27.9%), busy families: the most boxes, 3.6 a month, for 4.2 people (average 2.5), with few coupons.

</details>

<details><summary>得分点</summary>

- 2 分｜第 1 群：名字 + 和整体比
- 2 分｜第 2 群
- 2 分｜第 3 群

</details>

<a id="m2-q2"></a>

### m2-q2　Part II Q2 钱花在哪一群

`简答` `5 分` `难度 ★★★` `cluster`

The marketing manager wants to send a 40% coupon to all customers. Use the clusters to explain why this is not a good idea, and suggest a better plan. (5 marks)

<details><summary>中文翻译</summary>

市场经理想给所有客人发 6 折券。用分群结果说明为什么不好，并给一个更好的办法。

</details>

<details><summary>参考答案</summary>

Clusters 2 and 3 already buy without coupons (8% and 15%), so a coupon for everyone would only reduce the income from loyal customers. Cluster 1 reacts to coupons (55%) but buys few boxes. A better plan: give Cluster 1 a coupon only when they buy a second box in the month; give Cluster 3 a large family box or free delivery; offer Cluster 2 a fixed weekly plan with simple, healthy recipes.

</details>

<details><summary>得分点</summary>

- 2 分｜第 2、3 群不用券也买，引用数字
- 1 分｜第 1 群靠券但买得少
- 2 分｜按群给不同做法

</details>

<a id="m2-q3"></a>

### m2-q3　Part III Q3 模型显著吗

`简答` `5 分` `难度 ★★★` `linear`

A linear regression predicts the monthly spending ($) of 320 customers: F Value 138.63, Pr > F < .0001, R-Square 0.7266. Is the model statistically significant? Interpret the R-square. (5 marks)

<details><summary>中文翻译</summary>

线性回归猜 320 位客人的月消费：F = 138.63，p < .0001，R² = 0.7266。模型显著吗？解释 R²。

</details>

<details><summary>参考答案</summary>

Yes. The F value is 138.63 with a p-value below .0001, which is smaller than 0.05, so we reject the hypothesis that all coefficients are zero. The R-square of 0.7266 means the inputs explain about 72.7% of the variation in monthly spending.

</details>

<details><summary>得分点</summary>

- 1 分｜显著
- 2 分｜F 和 p，和 0.05 比
- 1 分｜拒绝全部系数为 0
- 1 分｜R² 的意思

</details>

<a id="m2-q4"></a>

### m2-q4　Part III Q4 解释系数

`简答` `6 分` `难度 ★★★` `linear`

Income is in thousand dollars per month. Which variables are not significant? Interpret HouseholdSize, Income and LateDeliveries. (6 marks)

<details><summary>中文翻译</summary>

Income 单位是每月千元。哪些变量不显著？解释 HouseholdSize、Income、LateDeliveries。

</details>

> [!NOTE]
> | Variable | Estimate | t Value | Pr > \|t\| |
> |---|---|---|---|
> | Intercept | 45.3 | 0.96 | 0.3360 |
> | HouseholdSize | 165.1 | 26.17 | <.0001 |
> | Income | 5.156 | 7.08 | <.0001 |
> | RecipesTried | 20.9 | 7.61 | <.0001 |
> | Vegetarian | −10.21 | −0.47 | 0.6354 |
> | LateDeliveries | −45.3 | −5.34 | <.0001 |
> | CookingYears | 2.369 | 2.39 | 0.0172 |

<details><summary>参考答案</summary>

Only Vegetarian is not significant (p = 0.6354 > 0.05). CookingYears is significant, because 0.0172 < 0.05.
Holding other variables constant: one more person in the household increases monthly spending by $165.1 on average; $1,000 more monthly income increases it by $5.16; each late delivery reduces it by $45.3.

</details>

<details><summary>得分点</summary>

- 2 分｜只有 Vegetarian 不显著，CookingYears 显著
- 1 分｜holding other variables constant
- 1 分｜HouseholdSize
- 1 分｜Income，单位是千元
- 1 分｜LateDeliveries，减少

</details>

<a id="m2-q5"></a>

### m2-q5　Part IV Q5 退订模型显著吗

`简答` `4 分` `难度 ★★★` `logistic`

A logistic regression on 3,600 customers predicts Leave (1 = cancels the subscription): Likelihood Ratio chi-square 493.2, DF 7, Pr > ChiSq < .0001. Is the model significant? What does the model give for each customer? (4 marks)

<details><summary>中文翻译</summary>

用 3,600 位客人做逻辑回归，猜 Leave（1 = 退订）。Likelihood Ratio 卡方 493.2，自由度 7，p < .0001。模型显著吗？它给每位客人算出什么？

</details>

<details><summary>参考答案</summary>

Yes. The likelihood ratio chi-square is 493.2 with DF 7 and p < .0001, below 0.05, so we reject that all coefficients are zero. For each customer the model gives a probability of leaving between 0 and 1. With a cut-off such as 0.5, the probability becomes a prediction of leave or stay.

</details>

<details><summary>得分点</summary>

- 2.5 分｜显著：LR、p、0.05、拒绝全部为 0
- 1.5 分｜给出 0 到 1 的概率，用 cut-off 变成是或否

</details>

<a id="m2-q6"></a>

### m2-q6　Part IV Q6 解释 odds ratio

`简答` `6 分` `难度 ★★★` `logistic`

Interpret the odds ratios of MonthsActive, SkippedWeeks and Referred (1 = invited by a friend). (6 marks)

<details><summary>中文翻译</summary>

解释 MonthsActive（用了几个月）、SkippedWeeks（跳过几周）、Referred（1 = 朋友介绍）的 OR。

</details>

> [!NOTE]
> | Parameter | Estimate | Pr > ChiSq | Odds Ratio |
> |---|---|---|---|
> | MonthsActive | −0.0468 | <.0001 | 0.954 |
> | SkippedWeeks | 0.4104 | <.0001 | 1.507 |
> | AppRating | −0.2154 | <.0001 | 0.806 |
> | Referred | −0.5577 | <.0001 | 0.573 |
> | SupportCalls | 0.2767 | <.0001 | 1.319 |
> | ChannelSocial | 0.4978 | <.0001 | 1.645 |
> | ChannelTV | 0.0764 | 0.4722 | 1.079 |

<details><summary>参考答案</summary>

All three are significant (p < .0001). Holding other variables constant: each extra month with FreshBox lowers the odds of leaving by 4.6%; each skipped week increases the odds by 50.7%; customers invited by a friend have 42.7% lower odds of leaving than other customers.

</details>

<details><summary>得分点</summary>

- 1 分｜显著，holding other variables constant
- 1.5 分｜MonthsActive −4.6%
- 1.5 分｜SkippedWeeks +50.7%
- 2 分｜Referred：和不是朋友介绍的比，−42.7%

</details>

<a id="m2-q7"></a>

### m2-q7　Part IV Q7 渠道的影响

`简答` `5 分` `难度 ★★★` `logistic`

Channel is where the customer first saw FreshBox: Search (reference), Social or TV. The Type 3 test of Channel shows Wald 36.6, DF 2, p < .0001. Using the table in Q6, explain the effect of Channel. (5 marks)

<details><summary>中文翻译</summary>

Channel 是客人第一次从哪里看到 FreshBox：Search（参照组）、Social、TV。Type 3 检验 p < .0001。用 Q6 的表说明渠道的影响。

</details>

<details><summary>参考答案</summary>

Channel as a whole is significant (Wald 36.6, p < .0001). Compared with customers from search, customers from social media have 1.645 times the odds of leaving, which is 64.5% higher. TV customers are not significantly different from search customers, because p = 0.4722 > 0.05. FreshBox should check whether its social media advertisements attract people who only want the first coupon.

</details>

<details><summary>得分点</summary>

- 1 分｜整体显著
- 2 分｜Social 和 Search 比，1.645 倍
- 2 分｜TV 和 Search 没有显著差别

</details>

<a id="m2-q8"></a>

### m2-q8　Part IV Q8 三个月的计划

`简答` `5 分` `难度 ★★★` `logistic`

Based on the results, propose two actions to reduce the number of customers who leave. Support each action with a number. (5 marks)

<details><summary>中文翻译</summary>

按结果提出两个减少退订的做法，每个都要引用一个数字。

</details>

<details><summary>参考答案</summary>

First, watch skipped weeks: each skipped week raises the odds of leaving by 50.7%, so contact customers after the second skipped week and offer an easier menu or a pause. Second, build a friend-referral programme: referred customers have 42.7% lower odds of leaving, so give both friends a free dish. (Solving support problems quickly is also reasonable: each call raises the odds by 31.9%.)

</details>

<details><summary>得分点</summary>

- 2.5 分｜第一个做法 + 数字
- 2.5 分｜第二个做法 + 数字

</details>

<a id="m2-q9"></a>

### m2-q9　Part V Q9 沿树分类

`简答` `5 分` `难度 ★★★` `tree`

Classify (a) a customer who skipped 1 week, has been active for 10 months and made 3 support calls; (b) a customer who skipped 4 weeks and has been active for 35 months. (5 marks)

<details><summary>中文翻译</summary>

分类：(a) 跳过 1 周、用了 10 个月、打过 3 次客服；(b) 跳过 4 周、用了 35 个月。

</details>

> [!NOTE]
> | Leaf | Rule | Customers | Left |
> |---|---|---|---|
> | 1 | SkippedWeeks ≤ 2, MonthsActive ≤ 19, SupportCalls ≤ 1 | 619 | 32.5% |
> | 2 | SkippedWeeks ≤ 2, MonthsActive ≤ 19, SupportCalls ≥ 2 | 128 | 51.6% |
> | 3 | SkippedWeeks ≤ 2, MonthsActive > 19 | 702 | 20.1% |
> | 4 | SkippedWeeks ≥ 3, MonthsActive ≤ 32 | 307 | 56.0% |
> | 5 | SkippedWeeks ≥ 3, MonthsActive > 32 | 44 | 20.5% |

<details><summary>参考答案</summary>

(a) 1 skipped week, 10 ≤ 19 months and 3 ≥ 2 calls lead to Leaf 2. 51.6% left, just above 50%, so we predict that the customer will leave, but this is close to a coin toss. (b) 4 ≥ 3 skipped weeks and 35 > 32 months lead to Leaf 5. Only 20.5% left, so we predict that the customer will stay. This leaf has only 44 customers, so the figure is less reliable.

</details>

<details><summary>得分点</summary>

- 1.5 分｜(a) 叶子 2
- 1 分｜51.6% > 50% → 离开
- 1.5 分｜(b) 叶子 5
- 1 分｜20.5% → 留下

</details>

<a id="m2-q10"></a>

### m2-q10　Part V Q10 最佳大小，和要不要简单一点

`简答` `5 分` `难度 ★★★` `tree`

(a) Which tree has the best validation result? (b) The call centre wants a rule that fits on one page. Would you accept the tree with 4 leaves? (5 marks)

<details><summary>中文翻译</summary>

(a) 哪棵树的验证结果最好？(b) 客服中心要一页纸写得下的规则，你能接受 4 片叶子的树吗？

</details>

> [!NOTE]
> | Leaves | Train misc. | Valid misc. |
> |---|---|---|
> | 2 | 0.3211 | 0.3306 |
> | 4 | 0.3067 | 0.3122 |
> | 8 | 0.2944 | 0.3300 |
> | 15 | 0.2844 | 0.3056 |
> | 20 | 0.2817 | 0.3033 |
> | 30 | 0.2711 | 0.3244 |

<details><summary>参考答案</summary>

(a) The tree with 20 leaves: its validation misclassification rate is the lowest (0.3033). With 30 leaves the training rate falls to 0.2711 but the validation rate rises to 0.3244, which is overfitting. (b) Yes. The 4-leaf tree has a validation rate of 0.3122, only 0.0089 higher, and four rules are easy for the staff to use.

</details>

<details><summary>得分点</summary>

- 2 分｜20 片，验证最低
- 1 分｜30 片过拟合
- 2 分｜接受 4 片：只差一点，规则好用

</details>

<a id="m2-q11"></a>

### m2-q11　Part V Q11 森林为什么稳

`简答` `5 分` `难度 ★★★` `ensemble`

Explain why a random forest is usually more stable than a single tree, and what the manager loses by using it. (5 marks)

<details><summary>中文翻译</summary>

说明随机森林为什么通常比一棵树稳，以及经理用它会失去什么。

</details>

<details><summary>参考答案</summary>

A single tree can change a lot when the data change a little. A random forest builds many trees on different random samples and random variables, so the trees make different mistakes; the majority vote cancels many of them, which reduces overfitting. The manager loses interpretability: hundreds of trees cannot be shown as a few simple rules, and training takes longer.

</details>

<details><summary>得分点</summary>

- 1 分｜单棵树不稳
- 2 分｜随机抽样，错得不一样，投票抵消
- 2 分｜难解释（或较慢）

</details>

<a id="m2-q12"></a>

### m2-q12　Part V Q12 神经网络怎么学

`简答` `5 分` `难度 ★★★` `neural`

Describe in three steps how a neural network learns. In the table, at which iteration should it stop? (5 marks)

<details><summary>中文翻译</summary>

用三步说明神经网络怎么学。按表应该停在第几轮？

</details>

> [!NOTE]
> | Iteration | Train misc. | Valid misc. |
> |---|---|---|
> | 1 | 0.296 | 0.287 |
> | 3 | 0.274 | 0.279 |
> | 5 | 0.275 | 0.277 |
> | 8 | 0.264 | 0.279 |
> | 20 | 0.228 | 0.305 |
> | 30 | 0.214 | 0.311 |

<details><summary>参考答案</summary>

(1) The data go forward through the layers and give a prediction. (2) The prediction is compared with the real answer to get the error. (3) The error is passed backward, and each weight is adjusted a little. These steps repeat. Training should stop at iteration 5, where the validation rate is the lowest (0.277). Later the training rate falls but the validation rate rises, which is overfitting.

</details>

<details><summary>得分点</summary>

- 3 分｜前向、误差、反向改权重，各 1 分
- 1 分｜第 5 轮，验证最低
- 1 分｜之后过拟合

</details>

<a id="m2-q13"></a>

### m2-q13　Part V Q13 选模型

`简答` `5 分` `难度 ★★★` `choose`

Which model is the best, and which one overfits most? (5 marks)

<details><summary>中文翻译</summary>

哪个模型最好？哪个过拟合最严重？

</details>

> [!NOTE]
> | Model | Train misc. | Valid misc. | Valid ASE |
> |---|---|---|---|
> | Logistic Regression | 0.2844 | 0.2761 | 0.1893 |
> | Decision Tree | 0.2817 | 0.3033 | 0.2044 |
> | Random Forest | 0.2350 | 0.2956 | 0.1994 |
> | Gradient Boosting | 0.1583 | 0.3172 | 0.2233 |
> | Neural Network | 0.2883 | 0.2778 | 0.1903 |

<details><summary>参考答案</summary>

Logistic regression is the best: it has the lowest validation misclassification rate (0.2761) and the lowest validation ASE (0.1893). We use the validation data because the models have already seen the training data. It is also easy to explain with odds ratios. Gradient boosting overfits most: 0.1583 on the training data but 0.3172, the worst, on the validation data. A more complex model is not always better.

</details>

<details><summary>得分点</summary>

- 2 分｜逻辑回归，验证最低
- 1 分｜为什么看验证集
- 2 分｜梯度提升，引用两个数字

</details>

<a id="m2-q14"></a>

### m2-q14　Part V Q14 混淆矩阵和成本

`简答` `7 分` `难度 ★★★` `evaluate`

On 1,800 validation customers, losing a customer we did not warn about costs $120. Sending a coupon to a customer who would stay costs $15. (a) Calculate the accuracy, sensitivity and specificity at cut-off 0.5. (b) Calculate the total cost at both cut-offs and recommend one. (7 marks)

<details><summary>中文翻译</summary>

1,800 位验证客人。没提前发现而流失一位亏 $120；给本来会留下的客人发券亏 $15。(a) 算 0.5 的准确率、灵敏度、特异度；(b) 算两条界线的总成本，建议哪条。

</details>

> [!NOTE]
> | Cut-off | TP | FN | FP | TN |
> |---|---|---|---|---|
> | 0.5 | 200 | 388 | 109 | 1,103 |
> | 0.3 | 416 | 172 | 502 | 710 |

<details><summary>参考答案</summary>

(a) Accuracy = (200 + 1,103) / 1,800 = 72.4%. Sensitivity = 200 / 588 = 34.0%. Specificity = 1,103 / 1,212 = 91.0%.
(b) Cost at 0.5 = 388 × 120 + 109 × 15 = 46,560 + 1,635 = $48,195. Cost at 0.3 = 172 × 120 + 502 × 15 = 20,640 + 7,530 = $28,170. I recommend 0.3: the accuracy falls to 62.6%, but we catch 416 of the 588 customers who leave, and the cost is $20,025 lower.

</details>

<details><summary>得分点</summary>

- 3 分｜三个率
- 2 分｜两个成本
- 2 分｜选 0.3：漏掉比误报贵，准确率不是唯一标准

</details>

<a id="m2-q15"></a>

### m2-q15　Part V Q15 先看资料

`简答` `6 分` `难度 ★★★` `explore`

MonthlySpend has a mean of $780, a median of $690 and a skewness of 0.8. Q1 = $450 and Q3 = $950. One customer spent $2,100. (a) Describe the distribution. (b) Is $2,100 an outlier? Show the calculation. (c) Should this customer be deleted? (6 marks)

<details><summary>中文翻译</summary>

月消费：平均 780，中位数 690，偏度 0.8；Q1 = 450，Q3 = 950。一位客人花了 2,100。(a) 描述分布；(b) 2,100 是离群值吗？写出算式；(c) 应该删掉吗？

</details>

<details><summary>参考答案</summary>

(a) The mean is higher than the median and the skewness is 0.8, between 0.5 and 1, so the variable is moderately right-skewed: a few customers spend much more than the others. (b) IQR = 950 − 450 = 500. The upper limit is 950 + 1.5 × 500 = 1,700. 2,100 is above 1,700, so it is an outlier. (c) Not automatically. First check whether it is an input error. If it is real, it may be a valuable customer, so keep it and consider a transformation.

</details>

<details><summary>得分点</summary>

- 2 分｜中度右偏，平均 > 中位数
- 2 分｜IQR 500，上限 1,700，是离群值
- 2 分｜先查是不是错误；真实的就留下

</details>

