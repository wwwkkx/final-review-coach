# sklearn 分类：九步走完一遍
<!-- topic: ml-classify | min: 90 -->

## 要解决什么问题

健身房想提前知道哪些会员会退会。手上有 240 位旧会员的资料，最后一列 `Cancelled` 是结果。让电脑从旧资料里找规律，再去猜新会员：这叫**分类**（classification）。

- **X**：用来猜的资料（年龄、每月来几次、投诉几次……）
- **y**：要猜的结果（Yes / No）

## 第 1–2 步：读进来，补缺失

```python
import pandas as pd
df = pd.read_csv("../data/gym_members.csv")
print(df.shape, df["Age"].isnull().sum())
df["Age"] = df["Age"].fillna(df["Age"].median())
```

```text
(240, 9) 9
```

## 第 3 步：删掉没用的编号

`MemberID` 每人一个，猜不出规律，留着只会捣乱。

```python
df = df.drop(columns=["MemberID"])
```

## 第 4 步：文字变数字

模型只认数字。

- 只有两种（Yes / No）→ `LabelEncoder`，按字母顺序变成 0 和 1：No = 0，Yes = 1
- 三种以上又没有大小（Basic / Plus / Premium）→ `get_dummies`，每种变成一列 0/1

```python
from sklearn.preprocessing import LabelEncoder
le = LabelEncoder()
df["Cancelled"] = le.fit_transform(df["Cancelled"])
df["Gender"] = le.fit_transform(df["Gender"])
df = pd.get_dummies(df, columns=["Plan"], dtype=int)
print(df.head(3).T)
```

```text
                    0      1      2
Age              36.0   41.0   47.0
Gender            0.0    0.0    1.0
VisitsPerMonth    9.0    5.0   13.0
Fee             299.0  699.0  299.0
Complaints        3.0    3.0    0.0
MonthsJoined      8.0   31.0   18.0
Cancelled         1.0    1.0    0.0
Plan_Basic        1.0    0.0    1.0
Plan_Plus         0.0    0.0    0.0
Plan_Premium      0.0    1.0    0.0
```

为什么方案不能写成 0、1、2？那样模型会以为 Premium 是 Plus 的两倍。

## 第 5–6 步：分开 X 和 y，再分训练和测试

```python
from sklearn.model_selection import train_test_split
X = df.drop(columns=["Cancelled"])
y = df["Cancelled"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)
print(X_train.shape, X_test.shape)
```

```text
(168, 9) (72, 9)
```

像考试一样：用 70% 的资料学，用没见过的 30% 考它。`random_state` 固定抽签结果，老师给几就写几。**四个变量的次序不能乱**。

## 第 7 步：学、猜

```python
from sklearn.tree import DecisionTreeClassifier
dt = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=0)
dt.fit(X_train, y_train)            # 学
dt_pred = dt.predict(X_test)        # 猜
print(dt_pred[:10])
```

```text
[1 0 0 0 1 0 0 0 0 0]
```

`max_depth=3` 是最多问三层问题。不限制的话，树会把旧资料死记下来，遇到新人反而猜不准，这叫**过拟合**（overfitting）。

## 第 8 步：打分

```python
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
print(confusion_matrix(y_test, dt_pred))
print(f"Accuracy:  {accuracy_score(y_test, dt_pred):.4f}")
print(f"Precision: {precision_score(y_test, dt_pred):.4f}")
print(f"Recall:    {recall_score(y_test, dt_pred):.4f}")
print(f"F1:        {f1_score(y_test, dt_pred):.4f}")
```

```text
[[36  5]
 [18 13]]
Accuracy:  0.6806
Precision: 0.7222
Recall:    0.4194
F1:        0.5306
```

混淆矩阵：行是真实，列是猜的，次序都是 0、1。

| | 猜不退 | 猜会退 |
|---|---|---|
| **真的不退** | 左上：对 | 右上：误报 |
| **真的退了** | 左下：漏掉 | 右下：抓到 |

- **precision** 精确率：猜会退的人里，真的退了几成（看右边一列）
- **recall** 召回率：真的退了的人里，抓到几成（看下面一行）

## 第 9 步：换一个模型比一比

```python
from sklearn.linear_model import LogisticRegression
lr = LogisticRegression(max_iter=5000)
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
print(f"Tree {accuracy_score(y_test, dt_pred):.4f}  Logistic {accuracy_score(y_test, lr_pred):.4f}")
```

```text
Tree 0.6806  Logistic 0.7361
```

## 画树和 ROC

```python
import matplotlib.pyplot as plt
from sklearn.tree import plot_tree
plt.figure(figsize=(13, 6))
plot_tree(dt, feature_names=list(X.columns), class_names=["No", "Yes"], filled=True, fontsize=8)
plt.show()
```

![决策树](../img/py-tree.svg)

```python
from sklearn.metrics import roc_curve, roc_auc_score
for name, m in [("Tree", dt), ("Logistic", lr)]:
    p = m.predict_proba(X_test)[:, 1]          # 第 2 列：会退的概率
    fpr, tpr, _ = roc_curve(y_test, p)
    plt.plot(fpr, tpr, label=f"{name} (AUC={roc_auc_score(y_test, p):.3f})")
plt.plot([0, 1], [0, 1], "--", color="grey")
plt.xlabel("False positive rate")
plt.ylabel("True positive rate")
plt.legend()
plt.show()
```

![ROC 曲线](../img/py-roc.svg)

线越贴近左上角越好；对角虚线等于乱猜。

> [!IMPORTANT]
> 九步口诀：读 → 补 → 删编号 → 变数字 → 分 X y → 分训练测试 → 学和猜 → 打分 → 比较。`fit` 只用训练的那一份，打分只用测试的那一份。
