# 逻辑回归：猜“是或否”，读懂 odds ratio
<!-- topic: logistic | min: 70 -->

## 从概率到 odds

网课平台 **LearnUp** 想猜学生会不会学完一门课。结果只有 1 和 0，直接用线性回归会猜出 1.3、−0.2 这种没有意义的数。**逻辑回归**（logistic regression）猜的是**概率**，永远在 0 和 1 之间。

它里面用的是 **odds**（胜算）：发生的概率 ÷ 不发生的概率。

| 概率 p | odds = p ÷ (1 − p) | 读作 |
|---|---|---|
| 0.5 | 1 | 一比一 |
| 0.75 | 3 | 三比一 |
| 0.2 | 0.25 | 一比四 |

## 输出

2,400 位学生。Likelihood Ratio Chi-Square **426.7**，DF 6，Pr > ChiSq **<.0001** → 模型显著。

| Parameter | Estimate | Pr > ChiSq | Odds Ratio |
|---|---|---|---|
| FirstWeekHours | 0.3551 | <.0001 | 1.426 |
| Age | −0.0011 | 0.8584 | 0.999 |
| Reminders | 0.0770 | 0.0001 | 1.080 |
| Paid | 0.6115 | <.0001 | 1.843 |
| PlanYearly | 0.7143 | <.0001 | 2.043 |
| PlanTeam | 1.0092 | <.0001 | 2.743 |

（参照组：按月付费 Monthly。Type 3 Plan：DF 2，Wald 82.3，p <.0001 → Plan 这个变量整体显著。）

## Odds ratio：乘几倍

**Odds ratio**（OR，胜算比）= e 的 Estimate 次方。

| OR | 意思 | 变几成 |
|---|---|---|
| 大于 1 | odds 变大 | (OR − 1) × 100% |
| 等于 1 | 没影响 | 0 |
| 小于 1 | odds 变小 | (1 − OR) × 100% |

- **FirstWeekHours 1.426**：其他条件不变，第一周每多学一小时，学完的 **odds** 变成 1.426 倍，也就是多 42.6%。
- **Paid 1.843**：其他条件不变，付费学生学完的 odds 是免费学生的 1.843 倍。
- **PlanTeam 2.743**：其他条件不变，团队方案学完的 odds 是**按月方案**的 2.743 倍。
- **Age** 不显著，不解释。

> [!WARNING]
> 三个最常丢分的地方：
> 1. 说成“概率多 42.6%”。应该是 **odds**。
> 2. Estimate 和 **0** 比，OR 和 **1** 比。Estimate 是负的 ↔ OR 小于 1。OR 不会是负数。
> 3. 类别变量没说和谁比。

> [!IMPORTANT]
> 模型是否显著，看 **Likelihood Ratio** 那一行的 p 值，不是看某一个变量。
