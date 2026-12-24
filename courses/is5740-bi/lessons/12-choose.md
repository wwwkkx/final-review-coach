# 选模型，和开卷考场怎么答
<!-- topic: choose | min: 45 -->

## 选模型三步

1. 看**验证集**的指标，不看训练集
2. target 是“是 / 否” → 误分率（或 ASE、AUC）最低 / 最高的；target 是数字 → RMSE 或 ASE 最小的
3. 再问用途：要不要向别人**解释**？要解释 → 逻辑回归或决策树；只要准 → 哪个低选哪个

LearnUp 的五个模型：

| Model | 训练误分率 | 验证误分率 |
|---|---|---|
| **Logistic Regression** | 0.3417 | **0.3167** |
| Decision Tree（2 leaves） | 0.3508 | 0.3292 |
| Random Forest | 0.2183 | 0.3425 |
| Gradient Boosting | 0.0750 | 0.3850 |
| Neural Network | 0.3400 | 0.3358 |

这一次最简单的逻辑回归最好，还能说出每个变量的影响。复杂不等于好。

## 每种方法比什么

| 要判断 | 看什么 | 和谁比 |
|---|---|---|
| 线性回归模型显著吗 | F 检验的 p | 0.05 |
| 逻辑回归模型显著吗 | Likelihood Ratio 的 p | 0.05 |
| 一个变量显著吗 | 那一行的 p | 0.05 |
| 影响往哪边 | Estimate / OR | 0 / 1 |
| 关联规则有用吗 | lift | 1 |
| 一群有什么特点 | 那一群的平均 | Overall |
| 过拟合了吗 | 训练和验证的差 | 差很多就是 |
| 准确率够不够 | accuracy | 全部猜多数的比例 |

## 简答题四步

> 结论 → 引用数字 → 和标准比 → 对生意的意思

例：Is the model significant?

*Yes. The likelihood ratio chi-square is 426.7 with p < .0001. This is below 0.05, so we reject the hypothesis that all coefficients are zero. The inputs together help LearnUp to tell who will finish the course.*

## 没有计算器怎么算

- 0.05、0.0001 只比大小，不用算
- 除法找近的整数：134 ÷ 245，一半是 122.5，多出的 11.5 大约是 5%，写 “about 55%”
- OR → 百分比：1.426 → 多 42.6%；0.60 → 少 40%
- 成本题先列式子，式子也有分

> [!WARNING]
> 开卷时间也不够慢慢翻。答题模板先抄在一张纸上，按“题目这样问”排好，考场上只换数字。
