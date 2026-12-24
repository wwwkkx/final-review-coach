<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 1：短片 · 充电站 · 水库 · 播客 · 还款

建议时间：Q1 20 分钟、Q2 15、Q3 20、Q4 25、Q5 25，剩 15 分钟重跑和检查。

- 时间：120 分钟
- 满分：100 分
- 规则：开卷，只看纸质的抄写卡；不上网、不用 AI；自己新建 notebook。数据在 data 文件夹，全部是随机造的。

<a id="m1-1"></a>

### m1-1　Q1 两个类：短片和观众评价

`写代码` `20 分` `难度 ★★★` `oop`

Define two classes.

**ViewerNote**: attributes `viewer`, `stars` (1 to 5) and `note`. `__str__` returns text such as `Mia gave 4 stars: Warm story`.

**ShortFilm**: attributes `title`, `minutes` and a list of ViewerNote objects that starts empty. Methods:

- `add_note(note)` adds one ViewerNote object
- `summary()` returns a tuple of three values: the average stars, the number of notes with **2 stars or fewer**, and whether the film is selected. A film is selected when the average is **at least 3.5** and **no more than 1** note has 2 stars or fewer. With no notes, return `(0, 0, False)`.

Create the film *Night Ferry* (14 minutes) with the notes: Mia 4 "Warm story"; Noah 5 "Beautiful light"; Omar 2 "Too slow"; Pia 3 "Nice music"; Quin 4 "Good ending". Print the title with minutes, the average (2 decimals), the number of low ratings, the result, and then every note.

<details><summary>中文翻译</summary>

写两个类。ViewerNote：观众、星数（1–5）、留言，`__str__` 照样子。ShortFilm：片名、分钟、空的评价列表；`add_note` 加一个评价对象；`summary()` 返回三个值：平均星数、**2 星或以下**的条数、是否入选。入选条件：平均**至少 3.5**，而且低分**不超过 1 条**。没有评价时返回 (0, 0, False)。照给的资料建片、加五条评价，打印片名和分钟、平均（2 位小数）、低分条数、结果，再打印每一条评价。

</details>

<details><summary>提示 1：用什么</summary>

at least → `>=`；no more than 1 → `<= 1`。返回三个值，外面用三个名字接。

</details>

<details><summary>期望输出</summary>

```text
Night Ferry (14 min)
Average stars: 3.60
Low ratings: 1
Selected: True
Mia gave 4 stars: Warm story
Noah gave 5 stars: Beautiful light
Omar gave 2 stars: Too slow
Pia gave 3 stars: Nice music
Quin gave 4 stars: Good ending
```

</details>

<details><summary>参考答案</summary>

```python
class ViewerNote:
    def __init__(self, viewer, stars, note):
        self.viewer = viewer
        self.stars = stars
        self.note = note

    def __str__(self):
        return f"{self.viewer} gave {self.stars} stars: {self.note}"


class ShortFilm:
    def __init__(self, title, minutes):
        self.title = title
        self.minutes = minutes
        self.notes = []

    def add_note(self, note):
        self.notes.append(note)

    def summary(self):
        if len(self.notes) == 0:
            return 0, 0, False
        total, low = 0, 0
        for n in self.notes:
            total += n.stars
            if n.stars <= 2:
                low += 1
        avg = total / len(self.notes)
        return avg, low, avg >= 3.5 and low <= 1


film = ShortFilm("Night Ferry", 14)
film.add_note(ViewerNote("Mia", 4, "Warm story"))
film.add_note(ViewerNote("Noah", 5, "Beautiful light"))
film.add_note(ViewerNote("Omar", 2, "Too slow"))
film.add_note(ViewerNote("Pia", 3, "Nice music"))
film.add_note(ViewerNote("Quin", 4, "Good ending"))
avg, low, selected = film.summary()
print(f"{film.title} ({film.minutes} min)")
print(f"Average stars: {avg:.2f}")
print(f"Low ratings: {low}")
print(f"Selected: {selected}")
for n in film.notes:
    print(n)
```

</details>

<details><summary>得分点</summary>

- 5 分｜ViewerNote：__init__、__str__ 用 return
- 4 分｜ShortFilm：__init__ 里有空列表，add_note 装对象
- 6 分｜summary：平均、低分计数、没有评价、三个值的元组
- 2 分｜条件的边界：>= 3.5、<= 1
- 3 分｜建对象、拆元组、格式

</details>

<a id="m1-2"></a>

### m1-2　Q2 五台充电站八天的用量

`写代码` `15 分` `难度 ★★★` `numpy-basic`

Rows are 5 charging stations, columns are 8 days (number of cars).
```
cars = np.array([[14, 18, 12, 20, 16, 22, 25, 17],
                 [9, 11, 10, 8, 12, 15, 14, 9],
                 [20, 22, 19, 25, 24, 28, 30, 24],
                 [14, 20, 15, 17, 13, 23, 26, 16],
                 [6, 5, 8, 7, 6, 9, 10, 5]])
```
(a) Print the average of each **station** (2 decimals). (b) Print **all** stations whose average is at least 18. (c) Print the total cars of each day and the busiest day. (d) Create an array that is 1 when a station has 20 cars or more and 0 otherwise, and print how many busy days each station has. (e) Use `np.unique` on Station 4's row divided by 10 (integer division) to print how many days fall in each tens group.

<details><summary>中文翻译</summary>

5 行是充电站，8 列是天。(a) 每个**站**的平均（2 位小数）；(b) 平均达到 18 的所有站；(c) 每天的总车数和最忙的一天；(d) 做一个 0/1 数组（20 辆或以上是 1），打印每个站有几天忙；(e) 把第 4 站那一行整除 10，用 `np.unique` 打印每个十位数各有几天。

</details>

<details><summary>提示 1：用什么</summary>

(a)(d) 每一行 → axis=1；(c) 每一列 → axis=0；(e) `cars[3] // 10`。

</details>

<details><summary>期望输出</summary>

```text
Average: [18. 11. 24. 18.  7.]
Station 1: 18.00
Station 3: 24.00
Station 4: 18.00
Total per day: [ 63  76  64  77  71  97 105  71]
Busiest: Day 7
Busy days: [3 0 7 3 0]
10s: 5 days
20s: 3 days
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
cars = np.array([[14, 18, 12, 20, 16, 22, 25, 17],
                 [9, 11, 10, 8, 12, 15, 14, 9],
                 [20, 22, 19, 25, 24, 28, 30, 24],
                 [14, 20, 15, 17, 13, 23, 26, 16],
                 [6, 5, 8, 7, 6, 9, 10, 5]])
avg = cars.mean(axis=1)
print("Average:", avg.round(2))
for i in np.where(avg >= 18)[0]:
    print(f"Station {i + 1}: {avg[i]:.2f}")
day = cars.sum(axis=0)
print("Total per day:", day)
print("Busiest: Day", day.argmax() + 1)
busy = np.where(cars >= 20, 1, 0)
print("Busy days:", busy.sum(axis=1))
values, counts = np.unique(cars[3] // 10, return_counts=True)
for v, c in zip(values, counts):
    print(f"{v}0s: {c} days")
```

</details>

<details><summary>得分点</summary>

- 3 分｜(a) axis=1
- 3 分｜(b) 条件挑位置，站号加 1
- 3 分｜(c) axis=0，最忙的一天
- 3 分｜(d) 0/1 数组，再按行加
- 3 分｜(e) 整除和 unique

</details>

<a id="m1-3"></a>

### m1-3　Q3 水库水位

`写代码` `20 分` `难度 ★★★` `numpy-file`

`mock1_reservoir.txt` holds the water level (% full) of 5 reservoirs in 12 months. The first row is a header and the first column is the name.

(a) Load the names and the numbers; print the shape. (b) Print the reservoirs whose level is **at least 80 in every month** from July to September. (c) For each reservoir, print whether it is `rising` (the average of July–December is higher than the average of January–June), `falling` (lower) or `same`. (d) Print the yearly average (2 decimals) and a level: High (75 or above), Normal (50 to below 75), Low (below 50). (e) Print the reservoir with the largest difference between its highest and its lowest month.

<details><summary>中文翻译</summary>

文件里是 5 个水库 12 个月的水位（百分之几满）。(a) 读进来，打印形状；(b) 7–9 月**每个月都达到 80** 的水库；(c) 每个水库：下半年平均高于上半年写 rising，低于写 falling，相等写 same；(d) 年平均（2 位小数）和级别：75 或以上 High，50 到不足 75 Normal，不足 50 Low；(e) 最高月和最低月相差最大的水库。

</details>

<details><summary>提示 1：用什么</summary>

7–9 月是第 6、7、8 列 → `[:, 6:9]`。相差：`data.max(axis=1) - data.min(axis=1)`。

</details>

<details><summary>期望输出</summary>

```text
(5, 12)
Full in summer: Pine Maple
Pine rising
Cedar rising
Maple falling
Willow same
Birch rising
Pine: 75.00 High
Cedar: 55.00 Normal
Maple: 79.17 High
Willow: 50.00 Normal
Birch: 46.50 Low
Largest gap: Birch 54.0
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
path = "../data/mock1_reservoir.txt"
names = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
data = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 13))
print(data.shape)
print("Full in summer:", *names[(data[:, 6:9] >= 80).all(axis=1)])
for n, row in zip(names, data):
    a, b = row[:6].mean(), row[6:].mean()
    if b > a:
        print(n, "rising")
    elif b < a:
        print(n, "falling")
    else:
        print(n, "same")
for n, avg in zip(names, data.mean(axis=1)):
    if avg >= 75:
        level = "High"
    elif avg >= 50:
        level = "Normal"
    else:
        level = "Low"
    print(f"{n}: {avg:.2f} {level}")
gap = data.max(axis=1) - data.min(axis=1)
print("Largest gap:", names[gap.argmax()], gap.max())
```

</details>

<details><summary>得分点</summary>

- 4 分｜两次 loadtxt 和形状
- 4 分｜(b) 三个月都达到
- 4 分｜(c) 三种情况
- 4 分｜(d) 平均和边界
- 4 分｜(e) 最高减最低

</details>

<a id="m1-4a"></a>

### m1-4a　Q4(a–c) 播客：读进来，清干净

`写代码` `10 分` `难度 ★★` `pandas-clean`

`mock1_podcast.csv` has podcast episodes: EpisodeID, Topic, Country, Minutes, Plays, Rating, Host (Solo, Duo or Panel). (a) Read the file; print the shape and the number of missing values in each column. (b) `Minutes` equal to -1 is invalid: print how many rows there are, remove them and print the new shape. (c) Fill the missing `Rating` with the mean rating (rounded to 1 decimal) and print the number of missing values left.

<details><summary>中文翻译</summary>

播客节目表：编号、主题、国家、分钟、播放次数、评分、主持形式。(a) 读文件，打印形状和每一列的缺失数；(b) 分钟是 -1 的不合理：打印有几行，删掉，再打印形状；(c) 评分缺失用平均数（1 位小数）填，打印剩几个缺失。

</details>

<details><summary>期望输出</summary>

```text
(360, 7)
EpisodeID     0
Topic         0
Country       0
Minutes       0
Plays         0
Rating       27
Host          0
dtype: int64
Invalid: 7
(353, 7)
Missing left: 0
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/mock1_podcast.csv")
print(df.shape)
print(df.isnull().sum())
print("Invalid:", (df["Minutes"] == -1).sum())
df = df[df["Minutes"] != -1]
print(df.shape)
df["Rating"] = df["Rating"].fillna(round(df["Rating"].mean(), 1))
print("Missing left:", df["Rating"].isnull().sum())
```

</details>

<details><summary>得分点</summary>

- 3 分｜读文件、形状、每列缺失
- 4 分｜数、删、存回
- 3 分｜平均数四舍五入再填，存回

</details>

<a id="m1-4b"></a>

### m1-4b　Q4(d–g) 播客：算和画

`写代码` `15 分` `难度 ★★★` `pandas-group`

Use the cleaned table. (d) Add `PlaysPerMin = Plays / Minutes` (2 decimals) and print the 3 episodes with the highest value (EpisodeID, Topic, PlaysPerMin). (e) Print the total plays of the top 3 countries, high to low. (f) Print how many episodes are hosted by a Panel **and** have a rating of 4.5 or above. (g) Draw a bar chart of the average minutes of each topic, with a title and axis labels.

<details><summary>中文翻译</summary>

用清理过的表。(d) 加一列 每分钟播放次数（2 位小数），打印最高的 3 集（三栏）；(e) 总播放次数前 3 的国家，从高到低；(f) 主持形式是 Panel **而且**评分 4.5 或以上的集数；(g) 每个主题平均分钟的柱状图，有标题和轴名。

</details>

<details><summary>期望输出</summary>

```text
     EpisodeID Topic  PlaysPerMin
254        255  Tech      1727.86
125        126  Tech      1713.29
201        202  Tech      1308.54
Country
Brazil    347540
Japan     345349
Korea     318288
Name: Plays, dtype: int64
Good panels: 16
```

![图](img/out-m1-4b.svg)

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("../data/mock1_podcast.csv")
df = df[df["Minutes"] != -1]
df["Rating"] = df["Rating"].fillna(round(df["Rating"].mean(), 1))

df["PlaysPerMin"] = (df["Plays"] / df["Minutes"]).round(2)
print(df.sort_values("PlaysPerMin", ascending=False)[["EpisodeID", "Topic", "PlaysPerMin"]].head(3))
print(df.groupby("Country")["Plays"].sum().sort_values(ascending=False).head(3))
print("Good panels:", len(df[(df["Host"] == "Panel") & (df["Rating"] >= 4.5)]))
g = df.groupby("Topic")["Minutes"].mean()
plt.bar(g.index, g.values)
plt.title("Average length by topic")
plt.xlabel("Topic")
plt.ylabel("Average minutes")
plt.show()
```

</details>

<details><summary>得分点</summary>

- 4 分｜(d) 新列、排序、三栏
- 4 分｜(e) 分组求和、排序、前 3
- 3 分｜(f) 两个条件
- 4 分｜(g) 分组平均、柱状图、标题和轴名

</details>

<a id="m1-5"></a>

### m1-5　Q5 还款会不会迟

`写代码` `20 分` `难度 ★★★` `ml-classify`

`mock1_loan.csv`: predict `Late` (Yes / No). (1) Fill missing `Income` with the median and drop `ClientID`. (2) LabelEncoder for `Late` and `Housing`; one-hot encode `Education`. (3) `test_size=0.2`, `random_state=42`. (4) Decision tree with `criterion="entropy"`, `max_depth=3`, `random_state=1`: print the confusion matrix, accuracy, precision, recall and F1 (4 decimals). (5) Logistic regression with `max_iter=5000`: print the same four scores and say which model has the higher F1.

<details><summary>中文翻译</summary>

猜客户会不会迟还款（Late）。(1) 收入缺失用中位数填，删编号；(2) Late、Housing 用 LabelEncoder，Education 独热编码；(3) 20% 测试，random_state=42；(4) 决策树照参数，打印混淆矩阵和四个分数（4 位小数）；(5) 逻辑回归，打印同样四个分数，说哪个 F1 高。

</details>

<details><summary>期望输出</summary>

```text
[[25  1]
 [17  9]]
Decision tree
  Accuracy 0.6538  Precision 0.9000  Recall 0.3462  F1 0.5000
Logistic regression
  Accuracy 0.7692  Precision 0.7917  Recall 0.7308  F1 0.7600
Higher F1: Logistic regression
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

df = pd.read_csv("../data/mock1_loan.csv")
df["Income"] = df["Income"].fillna(df["Income"].median())
df = df.drop(columns=["ClientID"])
le = LabelEncoder()
for c in ["Late", "Housing"]:
    df[c] = le.fit_transform(df[c])
df = pd.get_dummies(df, columns=["Education"], dtype=int)
X, y = df.drop(columns=["Late"]), df["Late"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

def show(name, pred):
    print(name)
    print(f"  Accuracy {accuracy_score(y_test, pred):.4f}  Precision {precision_score(y_test, pred):.4f}"
          f"  Recall {recall_score(y_test, pred):.4f}  F1 {f1_score(y_test, pred):.4f}")
    return f1_score(y_test, pred)

dt = DecisionTreeClassifier(criterion="entropy", max_depth=3, random_state=1)
dt.fit(X_train, y_train)
dt_pred = dt.predict(X_test)
print(confusion_matrix(y_test, dt_pred))
a = show("Decision tree", dt_pred)
lr = LogisticRegression(max_iter=5000)
lr.fit(X_train, y_train)
b = show("Logistic regression", lr.predict(X_test))
print("Higher F1:", "Decision tree" if a > b else "Logistic regression")
```

</details>

<details><summary>得分点</summary>

- 4 分｜补缺失、删编号
- 4 分｜两种编码
- 3 分｜X、y 和拆分参数
- 5 分｜决策树和四个分数
- 4 分｜逻辑回归和比较

</details>

