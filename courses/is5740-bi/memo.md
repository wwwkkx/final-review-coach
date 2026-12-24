<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 管理支持与商业智能　背诵卡

粗体是得分词。先看中文讲解弄懂，再合上写英文。

<a id="t-method"></a>

## 用哪种方法

题目这样问：*Which analytical method should the company use? Why?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The company should use **logistic regression**, because the **target is binary** (leave or not). | 用逻辑回归，因为目标是“是 / 否” | 数字 → linear regression |
| This is **predictive analytics**, because it uses historical data **with a known target**. | 这是预测性分析：旧资料里已经有答案 |  |
| **Clustering** and **association rules** have **no target**, so they are descriptive. | 聚类、关联规则没有 target，是描述性 |  |

怎么记：有没有 target

<a id="t-assoc"></a>

## 解释一条关联规则

题目这样问：*Interpret the support, confidence and lift of the rule A → B.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Support** 50%: half of **all transactions** contain both A and B. | 支持度：全部小票里两样都有 | 分母是全部 |
| **Confidence** 71.4%: **among customers who buy A**, 71.4% also buy B. | 置信度：买 A 的人里几成也买 B | 分母是买 A 的 |
| **Lift** 1.19 is **greater than 1**, so buying A makes buying B **more likely**. | lift 大于 1，正向关系 | 小于 1 就写 less likely |
| The store can **place them together** or sell a **bundle**. | 放一起或做套餐 |  |

怎么记：三个数 + 一个建议

<a id="t-cluster"></a>

## 描述一群

题目这样问：*Describe each cluster and suggest an action.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Cluster 1 (33.7%)** can be called "**regular mobile users**". | 先写第几群、占几成、起名字 |  |
| They visit 14.1 times a month, **far above the overall average** of 7.6. | 比整体平均高 | 一定要和 Overall 比 |
| They spend $30.9 per visit, **below the average** of $49.2. | 比平均低 |  |
| The company can offer them a **monthly pass** to keep them. | 针对这群人的做法 | 做法要对得上特点 |

怎么记：名字 · 比平均 · 做法

<a id="t-linear"></a>

## 线性回归三问

题目这样问：*Is the model significant? Interpret R-square and the significant variables.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The **F value** is 108.83 with **p < .0001**, which is **below 0.05**. We reject that **all coefficients are zero**, so the model is **significant**. | F 检验 p 小于 0.05，模型显著 | 四件事写齐 |
| **R-square** is 0.7577: the inputs **explain 75.8% of the variation** in sales. | 解释了变化的 75.8% |  |
| **Holding other variables constant**, one more seat **increases** monthly sales by 2.063 thousand dollars **on average**. | 其他不变，每多一个座位，平均多…… | 单位要写 |
| Restaurants **with** delivery sell 35.42 thousand dollars more **than those without**. | 0/1 变量：有的比没有的 |  |
| Rating is **not significant** (p = 0.3424 **> 0.05**). | 不显著，不用解释系数 |  |

怎么记：F · R² · 系数

<a id="t-logit"></a>

## 逻辑回归三问

题目这样问：*Is the logistic model significant? Interpret the odds ratios.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The **likelihood ratio** chi-square is 426.7 with **p < .0001 < 0.05**, so the model is **significant**. | 看 Likelihood Ratio 那一行 |  |
| Holding other variables constant, one more hour in the first week **increases the odds** of finishing **by 42.6%** (OR = 1.426). | odds 多 42.6% | 是 odds，不是 probability |
| An odds ratio of 0.60 means the odds are **40% lower**. | 小于 1：1 − OR |  |
| **Compared with** the monthly plan, the team plan has **2.743 times the odds** of finishing. | 类别变量要说和谁比 |  |

怎么记：LR · p · odds

<a id="t-confusion"></a>

## 混淆矩阵和成本

题目这样问：*Evaluate the model with the confusion matrix. Should the cut-off change?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Accuracy** = (TP + TN) / total; the **baseline** is predicting the **majority class** for everyone. | 准确率要和“全部猜多数”比 |  |
| **Sensitivity** = TP / (TP + FN): the share of **actual events** that we catch. | 真的发生的，抓到几成 |  |
| **Specificity** = TN / (TN + FP). | 没发生的，猜对几成 |  |
| Total cost = FN × cost of a **miss** + FP × cost of a **false alarm**. | 漏掉的代价 + 误报的代价 |  |
| Because a miss costs more, **lower the cut-off** to catch more events. | 漏掉比较贵就降低 cut-off | sensitivity 升，specificity 降 |

怎么记：四格 · 三率 · 基准 · 成本

<a id="t-prepare"></a>

## 数据准备

题目这样问：*How should the missing values, outliers and skewness be handled?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Regression and neural networks **drop observations with missing values**, so we **impute** them with the mean or median. | 回归和神经网络会丢掉有缺失的行，所以要填 |  |
| A negative fee is **impossible**, so we **correct or filter** it. | 不可能的值：改正或过滤 |  |
| The variable is **highly skewed** (skewness 1.85 > 1), so we apply a **log transformation**. | 高度偏，取 log |  |
| This **does not guarantee** a better model; we compare them on the **validation data**. | 不保证变好，要在验证集上比 |  |

怎么记：填补留人，转换治歪

<a id="t-tree"></a>

## 决策树：走一遍、选大小

题目这样问：*Classify a customer with the tree. What is the optimal tree size?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The customer **follows the path** … and reaches **Leaf 4**, where 77.6% are no-shows. | 写出走的路和叶子的比例 |  |
| This is **above 50%**, so we predict **no-show**. | 超过一半就猜“是” |  |
| The best size is **6 leaves**, because the **validation** misclassification rate is the **lowest** (0.2075). | 看验证集最低 | 一样时选叶子少的 |
| With more leaves the **training error keeps falling** but the **validation error rises**: this is **overfitting**. | 训练降、验证升 = 过拟合 |  |

怎么记：路 · 比例 · 过一半

<a id="t-ensemble"></a>

## 随机森林和梯度提升

题目这样问：*Compare random forest with gradient boosting.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Random forest** builds many trees **independently** on random samples and random variables, then **votes**. | 各种各的，投票 |  |
| **Gradient boosting** builds trees **one after another**; each tree **corrects the errors** of the previous ones. | 接力，补前面的错 |  |
| Its training error is 0 but its validation error is 0.2175, so it **overfits**. | 训练几乎没错、验证差很多 |  |
| Ensembles are accurate but **hard to interpret**. | 准，但难解释 |  |

怎么记：同时投票，接力补错

<a id="t-neural"></a>

## 神经网络

题目这样问：*How does a neural network learn? When should training stop?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Data go **forward** through the layers to give a prediction; the **error** is sent **backward** to adjust the **weights**. | 前向得到猜测，误差往回传，改权重 | backpropagation |
| Stop at iteration 5, where the **validation error is lowest**. | 验证误差最低就停 | early stopping |
| After that the training error falls but the validation error rises: **overfitting**. | 之后是过拟合 |  |
| It is a **black box**: we cannot explain how each input affects the result. | 黑箱 | 要解释就用逻辑回归或决策树 |

怎么记：前向 · 误差 · 往回改

<a id="t-choose"></a>

## 选最好的模型

题目这样问：*Which model is the best? Which one is best for explaining to managers?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| We compare the **validation** misclassification rates, because the training data were **already seen** by the models. | 看验证集，因为训练集模型都见过 |  |
| **Random forest** is the best: its validation rate is the **lowest** (0.2037). | 最低的最好 |  |
| To **explain** the effect of each input, use **logistic regression** (odds ratios) or a **decision tree** (rules). | 要解释就选这两种 |  |

怎么记：验证最低 + 要不要解释

