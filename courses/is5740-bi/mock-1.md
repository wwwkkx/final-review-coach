<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 1：HotelHop 订房网站

选择题 20 分钟以内；简答每分约 1 分钟；最后 10 分钟检查有没有漏题。

- 时间：120 分钟
- 满分：100 分
- 规则：开卷，只看纸质资料，不用计算器和任何电子设备。简答用英文写在纸上。公司和数据都是编的。

<a id="m1-m1"></a>

### m1-m1　Part I Q1

`选择` `2 分` `难度 ★★` `bi-map`

HotelHop, an online hotel booking site, wants to know which two services guests often add to the same booking, so that it can sell them as a package. Which method fits best?

<details><summary>中文翻译</summary>

订房网站 HotelHop 想知道客人常在同一张订单里加哪两种服务，好打包卖。用哪种方法？

</details>

- **A.** Linear regression
- **B.** Logistic regression
- **C.** Association rules
- **D.** Decision tree

<details><summary>答案和解析</summary>

**C**

找一起出现的东西，没有 target → 关联规则。

</details>

<a id="m1-m2"></a>

### m1-m2　Part I Q2

`选择` `2 分` `难度 ★★` `explore`

Which chart shows how the number of bookings changed over the past 24 months?

<details><summary>中文翻译</summary>

哪种图能看出过去 24 个月订单数的变化？

</details>

- **A.** Pie chart
- **B.** Line chart
- **C.** Histogram
- **D.** Scatter plot

<details><summary>答案和解析</summary>

**B**

随时间变化 → 折线图。

</details>

<a id="m1-m3"></a>

### m1-m3　Part I Q3

`选择` `2 分` `难度 ★★` `assoc`

Out of 200 bookings, 80 include breakfast, 50 include an airport transfer, and 30 include both. What is the lift of Breakfast → Transfer?

<details><summary>中文翻译</summary>

200 张订单，80 张有早餐，50 张有机场接送，30 张两样都有。Breakfast → Transfer 的 lift？

</details>

- **A.** 0.15
- **B.** 0.375
- **C.** 0.6
- **D.** 1.5

<details><summary>答案和解析</summary>

**D**

confidence = 30 ÷ 80 = 0.375；接送本来占 50 ÷ 200 = 0.25；0.375 ÷ 0.25 = 1.5。A 是 support，B 是 confidence。

</details>

<a id="m1-m4"></a>

### m1-m4　Part I Q4

`选择` `2 分` `难度 ★★` `explore`

The variable SpendOnExtras has a mean of 310, a median of 120 and a skewness of 1.9. Which statement is correct?

<details><summary>中文翻译</summary>

变量 SpendOnExtras 平均 310，中位数 120，偏度 1.9。哪一句对？

</details>

- **A.** The variable is roughly symmetric.
- **B.** The variable is highly right-skewed; a few guests spend much more than the others.
- **C.** Most guests spend more than 310.
- **D.** The median should be larger than the mean.

<details><summary>答案和解析</summary>

**B**

平均 > 中位数，偏度 > 1 → 高度右偏。大多数人花得比平均少。

</details>

<a id="m1-m5"></a>

### m1-m5　Part I Q5

`选择` `2 分` `难度 ★★` `cluster`

Which statement about K-means clustering is NOT correct?

<details><summary>中文翻译</summary>

关于 K-means，哪一句**不对**？

</details>

- **A.** The number of clusters is chosen by the analyst.
- **B.** Variables should be standardized when their scales differ.
- **C.** It needs a target variable to train the clusters.
- **D.** Each observation is assigned to the nearest centre.

<details><summary>答案和解析</summary>

**C**

聚类没有 target。

</details>

<a id="m1-m6"></a>

### m1-m6　Part I Q6

`选择` `2 分` `难度 ★★` `logistic`

In a logistic regression for cancellation, the odds ratio of Returning (1 = returning guest) is 0.60 (p < .0001). Which interpretation is correct?

<details><summary>中文翻译</summary>

猜取消的逻辑回归里，Returning（1 = 回头客）的 OR 是 0.60。怎么解释？

</details>

- **A.** 60% of returning guests cancel.
- **B.** Returning guests have 60% lower odds of cancelling than new guests.
- **C.** Holding other variables constant, returning guests have 40% lower odds of cancelling than new guests.
- **D.** Returning is not significant because 0.60 is below 1.

<details><summary>答案和解析</summary>

**C**

1 − 0.60 = 40%，少的是 odds。显著不显著看 p，不看 OR 大小。

</details>

<a id="m1-m7"></a>

### m1-m7　Part I Q7

`选择` `2 分` `难度 ★★` `prepare`

15% of the records have no value for Income. What happens if a regression is run without any treatment?

<details><summary>中文翻译</summary>

15% 的记录没有收入。直接跑回归会怎样？

</details>

- **A.** The missing values are treated as 0.
- **B.** The records with missing values are excluded from the model.
- **C.** The regression fills them with the median automatically.
- **D.** Nothing changes, because regression ignores the Income column.

<details><summary>答案和解析</summary>

**B**

整行会被排除，资料变少，也可能有偏差。

</details>

<a id="m1-m8"></a>

### m1-m8　Part I Q8

`选择` `2 分` `难度 ★★` `tree`

Before a split, the entropy is 0.90. After Split X the weighted entropy is 0.60; after Split Y it is 0.75. Which split should the tree choose?

<details><summary>中文翻译</summary>

切之前熵 0.90。切法 X 之后 0.60，切法 Y 之后 0.75。选哪个？

</details>

- **A.** Split X, because its information gain is 0.30
- **B.** Split Y, because its entropy is higher
- **C.** Split Y, because its information gain is 0.15
- **D.** Neither, because the entropy is not 0

<details><summary>答案和解析</summary>

**A**

0.90 − 0.60 = 0.30 > 0.90 − 0.75 = 0.15。

</details>

<a id="m1-m9"></a>

### m1-m9　Part I Q9

`选择` `2 分` `难度 ★★` `ensemble`

Which statement describes a random forest?

<details><summary>中文翻译</summary>

哪一句说的是随机森林？

</details>

- **A.** Each tree corrects the errors of the previous tree.
- **B.** It uses only one tree with many leaves.
- **C.** Many trees are built on random samples, and the majority vote decides.
- **D.** It has no risk of slow training.

<details><summary>答案和解析</summary>

**C**

A 是梯度提升。森林是各自种、一起投票。

</details>

<a id="m1-m10"></a>

### m1-m10　Part I Q10

`选择` `2 分` `难度 ★★` `neural`

A neural network has 6 inputs, one hidden layer with 3 neurons and 1 output. How many weights does it have, not counting the biases?

<details><summary>中文翻译</summary>

6 个输入、一层 3 个隐藏神经元、1 个输出。不算偏置有几个权重？

</details>

- **A.** 10
- **B.** 18
- **C.** 21
- **D.** 25

<details><summary>答案和解析</summary>

**C**

6 × 3 + 3 × 1 = 21；算上偏置才是 25。

</details>

<a id="m1-q1"></a>

### m1-q1　Part II Q1 描述三群客人

`简答` `6 分` `难度 ★★★` `cluster`

HotelHop divided 2,000 guests into three clusters. Describe each cluster. (6 marks)

<details><summary>中文翻译</summary>

HotelHop 把 2,000 位客人分成三群。描述每一群。

</details>

> [!NOTE]
> | Cluster | Percent | StaysPerYear | NightsPerStay | PricePerNight ($) | DaysBookedAhead |
> |---|---|---|---|---|---|
> | 1 | 35.9% | 9.0 | 1.6 | 985 | 6.0 |
> | 2 | 29.8% | 2.0 | 6.6 | 718 | 58.4 |
> | 3 | 34.2% | 2.5 | 2.1 | 430 | 23.6 |
> | Overall | 100.0% | 4.7 | 3.3 | 715 | 27.7 |

<details><summary>参考答案</summary>

Cluster 1 (35.9%), frequent business travellers: 9.0 stays a year (average 4.7), short stays of 1.6 nights, the highest price ($985) and booked only 6 days ahead.
Cluster 2 (29.8%), holiday planners: they stay 6.6 nights, twice the average of 3.3, and book 58.4 days ahead (average 27.7), but only twice a year.
Cluster 3 (34.2%), budget short-break guests: the lowest price, $430 against $715 overall, with few and short stays.

</details>

<details><summary>得分点</summary>

- 2 分｜第 1 群：名字 + 两项和整体比
- 2 分｜第 2 群
- 2 分｜第 3 群

</details>

<a id="m1-q2"></a>

### m1-q2　Part II Q2 给每群一个做法

`简答` `5 分` `难度 ★★★` `cluster`

HotelHop has a budget for two campaigns: a "late check-in and express invoice" service and an early-bird family package. Which cluster should each campaign target? Give reasons from the table, and suggest one offer for the remaining cluster. (5 marks)

<details><summary>中文翻译</summary>

有两个活动：“深夜入住 + 快速开发票”和“早订家庭套餐”。各给哪一群？用表里的数字说明，并给剩下那一群一个优惠。

</details>

<details><summary>参考答案</summary>

The express service fits Cluster 1: these guests stay often (9.0 a year), for 1.6 nights, and book 6 days ahead, which looks like business travel. The early-bird package fits Cluster 2: they book 58.4 days ahead and stay 6.6 nights. For Cluster 3, who pay only $430 a night, offer weekend discounts or a cheaper room upgrade.

</details>

<details><summary>得分点</summary>

- 2 分｜快速服务 → 第 1 群，引用数字
- 2 分｜早订套餐 → 第 2 群，引用数字
- 1 分｜第 3 群的优惠对得上低价

</details>

<a id="m1-q3"></a>

### m1-q3　Part III Q3 模型显著吗

`简答` `5 分` `难度 ★★★` `linear`

A linear regression predicts the annual spending ($) of 400 guests: F Value 95.47, Pr > F < .0001, R-Square 0.5931. Is the model statistically significant? Interpret the R-square. (5 marks)

<details><summary>中文翻译</summary>

线性回归猜 400 位客人的年消费：F = 95.47，p < .0001，R² = 0.5931。模型显著吗？解释 R²。

</details>

<details><summary>参考答案</summary>

Yes. The F value is 95.47 with a p-value below .0001, which is smaller than 0.05. We reject the hypothesis that all coefficients are zero, so the model is significant. The R-square of 0.5931 means the inputs explain about 59.3% of the variation in annual spending; the other 40.7% comes from factors outside the model.

</details>

<details><summary>得分点</summary>

- 1 分｜显著
- 2 分｜F 和 p，和 0.05 比
- 1 分｜拒绝全部系数为 0
- 1 分｜R² 的意思

</details>

<a id="m1-q4"></a>

### m1-q4　Part III Q4 解释系数

`简答` `6 分` `难度 ★★★` `linear`

Which variables are significant? Interpret StaysPerYear, Member (1 = member) and ReviewScore (1 to 5). (6 marks)

<details><summary>中文翻译</summary>

哪些变量显著？解释 StaysPerYear、Member（1 = 会员）、ReviewScore（1 到 5 分）。

</details>

> [!NOTE]
> | Variable | Estimate | t Value | Pr > \|t\| |
> |---|---|---|---|
> | Intercept | 1119 | 1.24 | 0.2153 |
> | StaysPerYear | 1037 | 21.80 | <.0001 |
> | Age | −1.976 | −0.22 | 0.8226 |
> | Member | 1563 | 8.36 | <.0001 |
> | AppUser | −160.1 | −0.86 | 0.3906 |
> | ReviewScore | 717.9 | 3.81 | 0.0002 |
> | DistanceFromHome | 0.3987 | 2.45 | 0.0149 |

<details><summary>参考答案</summary>

StaysPerYear, Member, ReviewScore and DistanceFromHome are significant (p < 0.05). Age (0.8226) and AppUser (0.3906) are not.
Holding other variables constant: one more stay a year increases annual spending by $1,037 on average; members spend $1,563 more than non-members; one more point in the review score increases annual spending by $717.9 on average.

</details>

<details><summary>得分点</summary>

- 2 分｜四个显著（含 0.0149），两个不显著，不列截距
- 1 分｜holding other variables constant
- 1 分｜StaysPerYear
- 1 分｜Member：会员比非会员
- 1 分｜ReviewScore

</details>

<a id="m1-q5"></a>

### m1-q5　Part IV Q5 取消模型显著吗

`简答` `4 分` `难度 ★★★` `logistic`

HotelHop builds a logistic regression on 4,000 bookings; the target is Cancel (1 = cancelled). Likelihood Ratio chi-square 731.9, DF 7, Pr > ChiSq < .0001. Is the model significant? Why is linear regression not suitable here? (4 marks)

<details><summary>中文翻译</summary>

用 4,000 张订单做逻辑回归，目标是 Cancel（1 = 取消）。Likelihood Ratio 卡方 731.9，自由度 7，p < .0001。模型显著吗？为什么不用线性回归？

</details>

<details><summary>参考答案</summary>

Yes. The likelihood ratio chi-square is 731.9 (DF 7) and p < .0001 < 0.05, so we reject that all coefficients are zero. Linear regression is not suitable because the target has only two values; it could predict values below 0 or above 1, while logistic regression gives a probability between 0 and 1.

</details>

<details><summary>得分点</summary>

- 2 分｜显著：LR、p、0.05
- 2 分｜target 只有两种，概率要在 0 和 1 之间

</details>

<a id="m1-q6"></a>

### m1-q6　Part IV Q6 解释 odds ratio

`简答` `6 分` `难度 ★★★` `logistic`

Interpret the odds ratios of LeadDays (days between booking and arrival), PastCancels (number of past cancellations) and SpecialRequests. Is Nights significant? (6 marks)

<details><summary>中文翻译</summary>

解释 LeadDays（提前几天订）、PastCancels（以前取消过几次）、SpecialRequests（特别要求几项）的 OR。Nights 显著吗？

</details>

> [!NOTE]
> | Parameter | Estimate | Pr > ChiSq | Odds Ratio |
> |---|---|---|---|
> | LeadDays | 0.0144 | <.0001 | 1.014 |
> | Nights | 0.0207 | 0.4875 | 1.021 |
> | PastCancels | 0.9954 | <.0001 | 2.706 |
> | SpecialRequests | −0.4121 | <.0001 | 0.662 |
> | PayOnline | −0.9914 | <.0001 | 0.371 |
> | PayDeposit | −1.7799 | <.0001 | 0.169 |
> | Returning | −0.5103 | <.0001 | 0.600 |

<details><summary>参考答案</summary>

Holding other variables constant: each extra day between booking and arrival increases the odds of cancelling by 1.4%; each past cancellation multiplies the odds by 2.706, an increase of 170.6%; each special request lowers the odds by 33.8%. Nights is not significant (p = 0.4875 > 0.05).

</details>

<details><summary>得分点</summary>

- 1 分｜holding other variables constant，说的是 odds
- 1.5 分｜LeadDays +1.4%
- 1.5 分｜PastCancels 2.706 倍
- 1 分｜SpecialRequests −33.8%
- 1 分｜Nights 不显著

</details>

<a id="m1-q7"></a>

### m1-q7　Part IV Q7 付款方式的影响

`简答` `5 分` `难度 ★★★` `logistic`

Payment has three types: PayAtHotel (reference), PayOnline (OR 0.371) and PayDeposit (OR 0.169). The Type 3 test of Payment shows Wald 232.9, DF 2, p < .0001. Explain the effect of Payment and give one suggestion. (5 marks)

<details><summary>中文翻译</summary>

付款方式有三种：到店付（参照组）、网上付（OR 0.371）、付订金（OR 0.169）。Type 3 检验 p < .0001。说明付款方式的影响，并给一个建议。

</details>

<details><summary>参考答案</summary>

Payment as a whole is significant (Wald 232.9, p < .0001). Compared with guests who pay at the hotel, guests who pay online have 62.9% lower odds of cancelling, and guests who pay a deposit have 83.1% lower odds. HotelHop should encourage deposits, for example with a small discount for guests who pay one, especially for bookings made far ahead.

</details>

<details><summary>得分点</summary>

- 1 分｜整体显著
- 1.5 分｜PayOnline 和参照组比，−62.9%
- 1.5 分｜PayDeposit −83.1%
- 1 分｜建议对得上结果

</details>

<a id="m1-q8"></a>

### m1-q8　Part IV Q8 用结果做事

`简答` `4 分` `难度 ★★★` `logistic`

The hotel partner has 100 staff minutes a day for reminder calls. Based on the odds ratios above, which bookings should be called first? Give two features and explain. (4 marks)

<details><summary>中文翻译</summary>

酒店每天只有 100 分钟打确认电话。按上面的 OR，先打给哪些订单？说两个特点并解释。

</details>

<details><summary>参考答案</summary>

Call bookings of guests who have cancelled before, because each past cancellation multiplies the odds by 2.706. Also call bookings made far ahead that will be paid at the hotel: the odds rise by 1.4% per day, and without a deposit there is little to lose by cancelling.

</details>

<details><summary>得分点</summary>

- 2 分｜第一个特点 + 引用数字
- 2 分｜第二个特点 + 引用数字

</details>

<a id="m1-q9"></a>

### m1-q9　Part V Q9 沿树分类

`简答` `5 分` `难度 ★★★` `tree`

The decision tree for cancellation has these leaves. Classify (a) a guest with 2 past cancellations, no deposit, booked 80 days ahead; (b) a guest with no past cancellation, booked 30 days ahead. Explain. (5 marks)

<details><summary>中文翻译</summary>

决策树有这些叶子。分类：(a) 以前取消过 2 次、没付订金、提前 80 天；(b) 没取消过、提前 30 天。说明理由。

</details>

> [!NOTE]
> | Leaf | Rule | Bookings | Cancelled |
> |---|---|---|---|
> | 1 | PastCancels = 0, LeadDays ≤ 106 | 1,332 | 17.0% |
> | 2 | PastCancels = 0, LeadDays > 106 | 96 | 45.8% |
> | 3 | PastCancels ≥ 1, no deposit, LeadDays ≤ 57 | 326 | 39.3% |
> | 4 | PastCancels ≥ 1, no deposit, LeadDays > 57 | 130 | 63.8% |
> | 5 | PastCancels ≥ 1, deposit | 116 | 15.5% |

<details><summary>参考答案</summary>

(a) Past cancellations ≥ 1, no deposit and 80 > 57 days lead to Leaf 4, where 63.8% cancelled. This is above 50%, so we predict that the guest will cancel. (b) No past cancellation and 30 ≤ 106 days lead to Leaf 1, where only 17.0% cancelled, so we predict that the guest will come.

</details>

<details><summary>得分点</summary>

- 1.5 分｜(a) 路和叶子 4
- 1 分｜63.8% > 50% → 取消
- 1.5 分｜(b) 叶子 1
- 1 分｜17.0% < 50% → 不取消

</details>

<a id="m1-q10"></a>

### m1-q10　Part V Q10 最佳大小

`简答` `5 分` `难度 ★★★` `tree`

What is the optimal tree size? Is the tree with 30 leaves better? (5 marks)

<details><summary>中文翻译</summary>

最佳的树有多大？30 片的树是不是更好？

</details>

> [!NOTE]
> | Leaves | Train misc. | Valid misc. |
> |---|---|---|
> | 5 | 0.2315 | 0.2405 |
> | 10 | 0.2270 | 0.2455 |
> | 15 | 0.2150 | 0.2360 |
> | 20 | 0.2135 | 0.2340 |
> | 30 | 0.2070 | 0.2400 |

<details><summary>参考答案</summary>

The optimal size is 20 leaves, because its validation misclassification rate (0.2340) is the lowest. The tree with 30 leaves is not better: its training rate falls to 0.2070, but its validation rate rises to 0.2400. It has started to learn noise in the training data, which is overfitting.

</details>

<details><summary>得分点</summary>

- 2 分｜20 片，验证最低 0.2340
- 2 分｜30 片：训练降、验证升
- 1 分｜overfitting

</details>

<a id="m1-q11"></a>

### m1-q11　Part V Q11 梯度提升怎么了

`简答` `5 分` `难度 ★★★` `ensemble`

Gradient boosting: training 0.1115, validation 0.2540. Random forest: training 0.1775, validation 0.2365. Explain how the two methods differ and what the numbers show. (5 marks)

<details><summary>中文翻译</summary>

梯度提升：训练 0.1115，验证 0.2540。随机森林：训练 0.1775，验证 0.2365。说明两种方法的不同和数字的意思。

</details>

<details><summary>参考答案</summary>

Random forest builds trees independently on random samples and takes a vote. Gradient boosting builds trees one after another, and each tree corrects earlier errors. Gradient boosting has the lowest training rate but a much higher validation rate (0.2540), so it overfits. The random forest is better on new data (0.2365).

</details>

<details><summary>得分点</summary>

- 2 分｜两种方法怎么种树
- 2 分｜梯度提升过拟合，引用数字
- 1 分｜随机森林验证较低

</details>

<a id="m1-q12"></a>

### m1-q12　Part V Q12 停在第几轮

`简答` `5 分` `难度 ★★★` `neural`

At which iteration should the training of the neural network stop? Explain what happens later, and give one weakness of neural networks. (5 marks)

<details><summary>中文翻译</summary>

神经网络应该停在第几轮？说明之后发生了什么，并写一个神经网络的缺点。

</details>

> [!NOTE]
> | Iteration | Train misc. | Valid misc. |
> |---|---|---|
> | 1 | 0.218 | 0.230 |
> | 3 | 0.213 | 0.222 |
> | 5 | 0.210 | 0.223 |
> | 8 | 0.205 | 0.226 |
> | 20 | 0.189 | 0.240 |
> | 30 | 0.174 | 0.249 |

<details><summary>参考答案</summary>

Training should stop at iteration 3, where the validation misclassification rate is the lowest (0.222). After that the training rate keeps falling to 0.174, but the validation rate rises to 0.249: the network is overfitting. A weakness is that a neural network is a black box, so we cannot explain how each input affects the prediction.

</details>

<details><summary>得分点</summary>

- 2 分｜第 3 轮，验证最低
- 2 分｜训练降、验证升 → overfitting
- 1 分｜一个缺点

</details>

<a id="m1-q13"></a>

### m1-q13　Part V Q13 选模型

`简答` `6 分` `难度 ★★★` `choose`

Which model is the best for predicting cancellations? The director wants to explain to hotel partners why some bookings are risky. Which model would you use then? (6 marks)

<details><summary>中文翻译</summary>

猜取消哪个模型最好？总监要向合作酒店解释为什么有些订单风险高，那时用哪个？

</details>

> [!NOTE]
> | Model | Train misc. | Valid misc. |
> |---|---|---|
> | Logistic Regression | 0.2140 | 0.2180 |
> | Decision Tree | 0.2135 | 0.2340 |
> | Random Forest | 0.1775 | 0.2365 |
> | Gradient Boosting | 0.1115 | 0.2540 |
> | Neural Network | 0.2135 | 0.2140 |

<details><summary>参考答案</summary>

The neural network is the best for prediction, because its validation misclassification rate is the lowest (0.2140). We compare validation rates because the models have already seen the training data. To explain the risk I would use logistic regression: its rate is only 0.0040 higher, and the odds ratios show how much each factor changes the odds, for example past cancellations (2.706 times).

</details>

<details><summary>得分点</summary>

- 2 分｜神经网络，验证最低 0.2140
- 1 分｜为什么看验证集
- 2 分｜逻辑回归：能解释，odds ratio
- 1 分｜差距很小，引用数字

</details>

<a id="m1-q14"></a>

### m1-q14　Part V Q14 混淆矩阵和成本

`简答` `7 分` `难度 ★★★` `evaluate`

On 2,000 validation bookings, a missed cancellation costs $300 (an empty room) and a false alarm costs $80. (a) Calculate the accuracy and the sensitivity at cut-off 0.5 and compare the accuracy with the baseline. (b) Calculate the total cost at both cut-offs and recommend one. (7 marks)

<details><summary>中文翻译</summary>

2,000 张验证订单。漏掉一个取消亏 $300（空房），误报一个亏 $80。(a) 算 0.5 的准确率和灵敏度，并和基准比；(b) 算两条界线的总成本，建议用哪条。

</details>

> [!NOTE]
> | Cut-off | TP | FN | FP | TN |
> |---|---|---|---|---|
> | 0.5 | 155 | 343 | 93 | 1,409 |
> | 0.3 | 297 | 201 | 359 | 1,143 |

<details><summary>参考答案</summary>

(a) Accuracy = (155 + 1,409) / 2,000 = 78.2%. The baseline, predicting no cancellation for everyone, is 1,502 / 2,000 = 75.1%, so the model is only 3.1 points better. Sensitivity = 155 / 498 = about 31%: it misses most cancellations.
(b) Cost at 0.5 = 343 × 300 + 93 × 80 = 102,900 + 7,440 = $110,340. Cost at 0.3 = 201 × 300 + 359 × 80 = 60,300 + 28,720 = $89,020. I recommend 0.3, because a missed cancellation costs much more than a false alarm.

</details>

<details><summary>得分点</summary>

- 1.5 分｜准确率 78.2%
- 1 分｜基准 75.1%
- 1.5 分｜灵敏度约 31%
- 2 分｜两个成本
- 1 分｜选 0.3 和理由

</details>

<a id="m1-q15"></a>

### m1-q15　Part V Q15 资料有问题

`简答` `6 分` `难度 ★★★` `prepare`

In the raw data, (1) 9% of the bookings have no ReviewScore; (2) some bookings have −1 nights; (3) LeadDays has a skewness of 1.6. The team also plans to compare models on the training data to save time. Comment on each point. (6 marks)

<details><summary>中文翻译</summary>

原始资料：(1) 9% 的订单没有 ReviewScore；(2) 有些订单的晚数是 −1；(3) LeadDays 偏度 1.6。团队还打算用训练集比较模型，省时间。逐点说明。

</details>

<details><summary>参考答案</summary>

(1) Impute the missing scores with the mean or median, because regression and neural networks drop records with missing values. (2) −1 nights is impossible: correct or filter these records. (3) 1.6 > 1, so LeadDays is highly right-skewed; a log transformation can reduce the skew, but we must check on the validation data that it helps. Comparing on the training data is wrong: complex models can fit it almost perfectly, so an overfitted model would win. Use the validation data.

</details>

<details><summary>得分点</summary>

- 1.5 分｜填补和原因
- 1 分｜不可能的值
- 1.5 分｜高度右偏、log、要验证
- 2 分｜不能用训练集比，原因是过拟合

</details>

