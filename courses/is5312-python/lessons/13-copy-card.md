# 开卷抄写卡：画图、sklearn 和常用骨架
<!-- topic: exam-skill | min: 20 -->

开卷上机时照着抄，只改标了 `# 改` 的地方。变量名固定不变，整段抄才不会错。

## A　画图

```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df = pd.read_csv("../data/cafe_orders.csv")          # 改：文件名

g = df["Product"].value_counts()                     # 改：列名；或 df.groupby("A")["B"].mean()
plt.figure(figsize=(8, 4))
plt.bar(g.index, g.values)                           # 折线换成 plt.plot(g.index, g.values, marker="o")
plt.title("Title here")                              # 改
plt.xlabel("X name")                                 # 改
plt.ylabel("Y name")                                 # 改
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.hist(df["CustomerAge"], bins=10, edgecolor="white")      # 直方图：放原始的一列数字
plt.scatter(df["Quantity"], df["UnitPrice"])                 # 散点图：两列数字
plt.pie(g.values, labels=g.index, autopct="%1.1f%%")         # 饼图
plt.close("all")
```

## B　sklearn 分类

```python
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score,
                             confusion_matrix, mean_squared_error, r2_score, roc_curve, roc_auc_score)

df = pd.read_csv("../data/gym_members.csv")                  # 改
df["Age"] = df["Age"].fillna(df["Age"].median())             # 改：有缺失的列
df = df.drop(columns=["MemberID"])                           # 改：编号
le = LabelEncoder()
df["Cancelled"] = le.fit_transform(df["Cancelled"])          # 改：只有两种的列
df["Gender"] = le.fit_transform(df["Gender"])
df = pd.get_dummies(df, columns=["Plan"], dtype=int)         # 改：三种以上的列

X = df.drop(columns=["Cancelled"])                           # 改：结果那一列
y = df["Cancelled"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)   # 改：照题目

dt = DecisionTreeClassifier(criterion="gini", max_depth=3, random_state=0)                 # 改：照题目
dt.fit(X_train, y_train)
dt_pred = dt.predict(X_test)
print(confusion_matrix(y_test, dt_pred))
print(f"Accuracy:  {accuracy_score(y_test, dt_pred):.4f}")
print(f"Precision: {precision_score(y_test, dt_pred):.4f}")
print(f"Recall:    {recall_score(y_test, dt_pred):.4f}")
print(f"F1:        {f1_score(y_test, dt_pred):.4f}")

lr = LogisticRegression(max_iter=5000)
lr.fit(X_train, y_train)
lr_pred = lr.predict(X_test)
```

```text
[[35  6]
 [12 19]]
Accuracy:  0.7500
Precision: 0.7600
Recall:    0.6129
F1:        0.6786
```

线性回归：把模型换成 `reg = LinearRegression()`，打分换成 `mean_squared_error(y_test, reg_pred)` 和 `r2_score(y_test, reg_pred)`；多类别的列用 `get_dummies(…, drop_first=True, dtype=int)`。

## C　两个类的骨架

```python
class Item:                                   # 改：小的那个
    def __init__(self, name, score):
        self.name = name
        self.score = score

    def __str__(self):
        return f"{self.name}: {self.score}"


class Box:                                    # 改：装很多个小的
    def __init__(self, title):
        self.title = title
        self.items = []

    def add(self, item):
        self.items.append(item)

    def result(self):
        if not self.items:
            return 0, False
        avg = sum(i.score for i in self.items) / len(self.items)
        return avg, avg >= 7                  # 改：条件
```

## D　NumPy

```python
path = "../data/mall_visitors.txt"
names = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
data = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 13))

avg = data.mean(axis=1)                       # 每一行；每一列用 axis=0
best = np.where(avg == avg.max())[0]          # 所有并列第一的位置
ok = names[(data[:, 5:8] >= 200).all(axis=1)] # 6–8 月都达到
winter = data[:, [11, 0, 1]].sum(axis=1)      # 不连续的月份
values, counts = np.unique(np.array([3, 5, 3]), return_counts=True)
```

## E　Pandas 清理

```python
df = pd.read_csv("../data/cafe_orders.csv")
df.isnull().sum()                                            # 缺几个
df = df[df["CustomerAge"] != 999]                            # 删乱填的行
df["Rating"] = df["Rating"].fillna(df["Rating"].mean())      # 填
df = df.dropna(subset=["Rating"])                            # 或者删
df = df.drop_duplicates()
df["Amount"] = df["Quantity"] * df["UnitPrice"]
df["Level"] = df["Amount"].apply(lambda a: "High" if a >= 100 else "Low")
df.groupby("Branch")["Amount"].sum().sort_values(ascending=False).head(3)
df[(df["Branch"] == "Central") & (df["Quantity"] > 2)]
Q1, Q3 = df["Amount"].quantile(0.25), df["Amount"].quantile(0.75)
IQR = Q3 - Q1
outliers = df[(df["Amount"] < Q1 - 1.5 * IQR) | (df["Amount"] > Q3 + 1.5 * IQR)]
```
