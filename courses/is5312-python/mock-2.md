<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 2：课外班 · 选手得分 · 噪音 · 包裹 · 二手手机

Q5 换成线性回归。模考 1 错过的那一类，这次先圈出来再做。

- 时间：120 分钟
- 满分：100 分
- 规则：开卷，只看纸质的抄写卡；不上网、不用 AI；自己新建 notebook。数据在 data 文件夹，全部是随机造的。

<a id="m2-1"></a>

### m2-1　Q1 两个类：课外班和出勤

`写代码` `20 分` `难度 ★★★` `oop`

Define two classes.

**Session**: attributes `date`, `present` (number of students who came) and `capacity`. Method `rate()` returns `present / capacity`. `__str__` returns text such as `2026-10-03: 18/20 (90%)`.

**Workshop**: attributes `name`, `teacher` and an empty list of sessions. Methods: `add_session(session)`; `report()` returns a tuple: the average rate, the date of the session with the highest rate (the first one if there is a tie), and whether the workshop continues. It continues when the average rate is **above 0.7** and **every** session has at least 10 students. With no session, return `(0, None, False)`.

Create the workshop *Robot Lab* by teacher Rita with the sessions: 2026-10-03 18/20; 2026-10-10 12/20; 2026-10-17 20/25; 2026-10-24 9/10. Print the average rate as a percentage with 1 decimal, the best date, whether it continues, and every session.

<details><summary>中文翻译</summary>

写两个类。Session：日期、到场人数、名额；`rate()` 返回到场率；`__str__` 照样子（百分比不带小数）。Workshop：名字、老师、空列表；`add_session`；`report()` 返回三个值：平均到场率、到场率最高的日期（并列取第一个）、是否继续开。继续的条件：平均**高于 0.7**，而且**每一次**都至少有 10 人。没有课时返回 (0, None, False)。照资料建好，打印平均（百分比 1 位小数）、最好的日期、是否继续、每一次课。

</details>

<details><summary>提示 1：用什么</summary>

找最高：先把第一个当最好，循环里遇到**更高**的才换。每一次都至少 10 人：先 `all_ok = True`，遇到不够的改成 False。

</details>

<details><summary>期望输出</summary>

```text
Robot Lab by Rita
Average rate: 80.0%
Best session: 2026-10-03
Continue: False
2026-10-03: 18/20 (90%)
2026-10-10: 12/20 (60%)
2026-10-17: 20/25 (80%)
2026-10-24: 9/10 (90%)
```

</details>

<details><summary>参考答案</summary>

```python
class Session:
    def __init__(self, date, present, capacity):
        self.date = date
        self.present = present
        self.capacity = capacity

    def rate(self):
        return self.present / self.capacity

    def __str__(self):
        return f"{self.date}: {self.present}/{self.capacity} ({self.rate():.0%})"


class Workshop:
    def __init__(self, name, teacher):
        self.name = name
        self.teacher = teacher
        self.sessions = []

    def add_session(self, session):
        self.sessions.append(session)

    def report(self):
        if len(self.sessions) == 0:
            return 0, None, False
        total = 0
        best = self.sessions[0]
        all_ok = True
        for s in self.sessions:
            total += s.rate()
            if s.rate() > best.rate():
                best = s
            if s.present < 10:
                all_ok = False
        avg = total / len(self.sessions)
        return avg, best.date, avg > 0.7 and all_ok


w = Workshop("Robot Lab", "Rita")
w.add_session(Session("2026-10-03", 18, 20))
w.add_session(Session("2026-10-10", 12, 20))
w.add_session(Session("2026-10-17", 20, 25))
w.add_session(Session("2026-10-24", 9, 10))
avg, best, go_on = w.report()
print(f"{w.name} by {w.teacher}")
print(f"Average rate: {avg:.1%}")
print(f"Best session: {best}")
print(f"Continue: {go_on}")
for s in w.sessions:
    print(s)
```

</details>

<details><summary>得分点</summary>

- 5 分｜Session：__init__、rate()、__str__（方法要加括号）
- 4 分｜Workshop：空列表、add_session
- 6 分｜report：平均、最高的日期、每一次都够人、没有课的情况
- 2 分｜条件：> 0.7 和至少 10 人，返回元组
- 3 分｜建对象、拆元组、格式

</details>

<a id="m2-2"></a>

### m2-2　Q2 六位选手四轮得分

`写代码` `15 分` `难度 ★★★` `numpy-basic`

Rows are 6 players, columns are 4 rounds.
```
pts = np.array([[82, 75, 90, 88],
                [70, 91, 66, 73],
                [82, 84, 90, 79],
                [95, 60, 58, 81],
                [91, 91, 77, 88],
                [64, 70, 85, 59]])
```
(a) Print the average of each round (2 decimals) and **all** rounds with the lowest average. (b) For each player, print the number of the round(s) with the best score, including ties. (c) Replace every score below 65 with 65, keep the others, and print the new array. (d) Print the players who scored 80 or above in **at least 3** rounds.

<details><summary>中文翻译</summary>

6 行是选手，4 列是轮次。(a) 每轮的平均（2 位小数），和平均最低的**所有**轮次；(b) 每位选手得分最高的是第几轮，**并列都要写**；(c) 低于 65 的改成 65，其余不变，打印新数组；(d) **至少 3 轮**达到 80 的选手。

</details>

<details><summary>提示 1：用什么</summary>

(b) 每一行各自 `np.where(row == row.max())[0] + 1`；(c) `np.where(pts < 65, 65, pts)`；(d) `(pts >= 80).sum(axis=1) >= 3`。

</details>

<details><summary>期望输出</summary>

```text
Round averages: [80.67 78.5  77.67 78.  ]
Lowest: Round 3
Player 1: Round 3
Player 2: Round 2
Player 3: Round 3
Player 4: Round 1
Player 5: Round 1 2
Player 6: Round 3
[[82 75 90 88]
 [70 91 66 73]
 [82 84 90 79]
 [95 65 65 81]
 [91 91 77 88]
 [65 70 85 65]]
Steady players: 1 3 5
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
pts = np.array([[82, 75, 90, 88],
                [70, 91, 66, 73],
                [82, 84, 90, 79],
                [95, 60, 58, 81],
                [91, 91, 77, 88],
                [64, 70, 85, 59]])
avg = pts.mean(axis=0)
print("Round averages:", avg.round(2))
print("Lowest: Round", *(np.where(avg == avg.min())[0] + 1))
for i, row in enumerate(pts, start=1):
    print(f"Player {i}: Round", *(np.where(row == row.max())[0] + 1))
print(np.where(pts < 65, 65, pts))
print("Steady players:", *(np.where((pts >= 80).sum(axis=1) >= 3)[0] + 1))
```

</details>

<details><summary>得分点</summary>

- 4 分｜(a) axis=0，会处理并列
- 4 分｜(b) 每行最高，并列都写
- 3 分｜(c) 三个位置的 np.where
- 4 分｜(d) 每行数 True，再比 3

</details>

<a id="m2-3"></a>

### m2-3　Q3 噪音

`写代码` `20 分` `难度 ★★★` `numpy-file`

`mock2_noise.txt` holds the monthly noise level (dB) of 6 places. (a) Load the data; print the shape. (b) Print the places whose level is **below 60 in all** of December, January and February. (c) Print each place where the **maximum** month is at least 15 dB higher than the **minimum** month. (d) Print the yearly average (1 decimal) with a level: Quiet (below 55), Moderate (55 to 70, both included), Loud (above 70). (e) Print how many months, over all places, are above 75 dB.

<details><summary>中文翻译</summary>

6 个地方每月的噪音（分贝）。(a) 读进来，打印形状；(b) 12、1、2 月**都低于 60** 的地方；(c) 最高的月比最低的月高出至少 15 分贝的地方；(d) 年平均（1 位小数）和级别：低于 55 Quiet，55 到 70（两头都包括）Moderate，高于 70 Loud；(e) 所有地方加起来，有几个月高于 75。

</details>

<details><summary>提示 1：用什么</summary>

12、1、2 月不连续：`data[:, [11, 0, 1]]`。(e) 整张表的条件直接 `.sum()`。

</details>

<details><summary>期望输出</summary>

```text
(6, 12)
Quiet winter: School Park Hospital
Big change: School
School: 57.9 Moderate
Market: 74.2 Loud
Park: 50.9 Quiet
Harbour: 68.8 Moderate
Hospital: 50.3 Quiet
Station: 79.6 Loud
Months above 75: 15
```

</details>

<details><summary>参考答案</summary>

```python
import numpy as np
path = "../data/mock2_noise.txt"
names = np.loadtxt(path, delimiter=",", skiprows=1, usecols=0, dtype=str)
data = np.loadtxt(path, delimiter=",", skiprows=1, usecols=range(1, 13))
print(data.shape)
print("Quiet winter:", *names[(data[:, [11, 0, 1]] < 60).all(axis=1)])
print("Big change:", *names[data.max(axis=1) - data.min(axis=1) >= 15])
for n, avg in zip(names, data.mean(axis=1)):
    if avg < 55:
        level = "Quiet"
    elif avg <= 70:
        level = "Moderate"
    else:
        level = "Loud"
    print(f"{n}: {avg:.1f} {level}")
print("Months above 75:", (data > 75).sum())
```

</details>

<details><summary>得分点</summary>

- 4 分｜两次 loadtxt 和形状
- 4 分｜(b) 不连续的三列，全部低于 60
- 4 分｜(c) 最高减最低
- 5 分｜(d) 平均和边界
- 3 分｜(e) 整张表计数

</details>

<a id="m2-4a"></a>

### m2-4a　Q4(a–c) 包裹：读进来，清干净

`写代码` `10 分` `难度 ★★` `pandas-clean`

`mock2_parcels.csv`: ParcelID, Zone, Vehicle, DistanceKm, Minutes, WeightKg, Score (1 to 10). (a) Read the file; print the first 3 rows and the number of missing scores. (b) `WeightKg` equal to 0 is invalid: print the number, remove the rows. (c) Remove the rows with a missing `Score`; print the final shape.

<details><summary>中文翻译</summary>

包裹表：编号、地区、车型、公里、分钟、重量、评分。(a) 读文件，打印前 3 行和评分缺几个；(b) 重量是 0 的不合理，打印有几行并删掉；(c) 删掉评分缺失的行，打印最后的形状。

</details>

<details><summary>期望输出</summary>

```text
   ParcelID     Zone Vehicle  DistanceKm  Minutes  WeightKg  Score
0      5001     East    Bike         3.1       17       3.6    9.0
1      5002     West     Van         5.6       26       4.9    6.0
2      5003  Islands     Van         4.1       26       3.3    6.0
Missing scores: 21
Zero weight: 5
(314, 7)
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
df = pd.read_csv("../data/mock2_parcels.csv")
print(df.head(3))
print("Missing scores:", df["Score"].isnull().sum())
print("Zero weight:", (df["WeightKg"] == 0).sum())
df = df[df["WeightKg"] != 0]
df = df.dropna(subset=["Score"])
print(df.shape)
```

</details>

<details><summary>得分点</summary>

- 3 分｜读文件、前 3 行、缺失
- 4 分｜数、删、存回
- 3 分｜dropna 指定那一列，存回

</details>

<a id="m2-4b"></a>

### m2-4b　Q4(d–g) 包裹：算和画

`写代码` `15 分` `难度 ★★★` `pandas-group`

Use the cleaned table. (d) Add `Speed` in km per hour (`DistanceKm / Minutes * 60`, 1 decimal) and print the average speed of each vehicle. (e) Add `Class`: Light (below 2 kg), Medium (2 to below 6 kg), Heavy (6 kg or above); print the number of parcels in each class. (f) Print the zone with the most parcels delivered by Bike, and how many. (g) Draw a scatter plot of distance (x) against minutes (y) with a title and axis labels.

<details><summary>中文翻译</summary>

用清理过的表。(d) 加一列时速（公里 ÷ 分钟 × 60，1 位小数），打印每种车的平均时速；(e) 加一列轻重：2 公斤以下 Light，2 到不足 6 Medium，6 或以上 Heavy，打印每种几件；(f) 用 Bike 送得最多的地区和件数；(g) 公里（横）和分钟（竖）的散点图。

</details>

<details><summary>期望输出</summary>

```text
Vehicle
Bike     12.28
Drone    24.84
Van      14.66
Name: Speed, dtype: float64
Class
Medium    183
Light      97
Heavy      34
Name: count, dtype: int64
North 41
```

![图](img/out-m2-4b.svg)

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
import matplotlib.pyplot as plt
df = pd.read_csv("../data/mock2_parcels.csv")
df = df[df["WeightKg"] != 0].dropna(subset=["Score"])

df["Speed"] = (df["DistanceKm"] / df["Minutes"] * 60).round(1)
print(df.groupby("Vehicle")["Speed"].mean().round(2))

def weight_class(w):
    if w < 2:
        return "Light"
    elif w < 6:
        return "Medium"
    return "Heavy"

df["Class"] = df["WeightKg"].apply(weight_class)
print(df["Class"].value_counts())
g = df[df["Vehicle"] == "Bike"]["Zone"].value_counts()
print(g.idxmax(), g.max())
plt.scatter(df["DistanceKm"], df["Minutes"], alpha=0.4)
plt.title("Distance and delivery time")
plt.xlabel("Distance (km)")
plt.ylabel("Minutes")
plt.show()
```

</details>

<details><summary>得分点</summary>

- 4 分｜(d) 时速和分组平均
- 4 分｜(e) 函数边界、apply、计数
- 3 分｜(f) 先挑 Bike 再数地区
- 4 分｜(g) 散点图、标题、轴名

</details>

<a id="m2-5"></a>

### m2-5　Q5 二手手机卖多少钱

`写代码` `20 分` `难度 ★★★` `ml-regress`

`mock2_phones.csv`: predict `Price`. (1) Print the number of missing values in the table; drop `PhoneID`. (2) One-hot encode `Colour` with `drop_first=True`. (3) `test_size=0.25`, `random_state=10`. (4) Fit a linear regression; print MSE, RMSE (2 decimals) and R² (4 decimals). (5) Print each feature with its coefficient (2 decimals), and say in one sentence what the coefficient of `AgeMonths` means.

<details><summary>中文翻译</summary>

猜二手手机价钱。(1) 打印整张表的缺失数，删编号；(2) 颜色独热编码，drop_first=True；(3) 25% 测试，random_state=10；(4) 线性回归，打印 MSE、RMSE（2 位）、R²（4 位）；(5) 打印每个特征和它的系数（2 位小数），用一句话说 `AgeMonths` 的系数是什么意思。

</details>

<details><summary>期望输出</summary>

```text
Missing: 0
MSE:  34852.67
RMSE: 186.69
R2:   0.9628
RAM: 94.69
Storage: 3.05
AgeMonths: -46.28
Battery: 17.07
Colour_Blue: 12.19
Colour_White: 64.16
```

</details>

<details><summary>参考答案</summary>

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("../data/mock2_phones.csv")
print("Missing:", df.isnull().sum().sum())
df = df.drop(columns=["PhoneID"])
df = pd.get_dummies(df, columns=["Colour"], drop_first=True, dtype=int)
X, y = df.drop(columns=["Price"]), df["Price"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=10)
reg = LinearRegression()
reg.fit(X_train, y_train)
reg_pred = reg.predict(X_test)
mse = mean_squared_error(y_test, reg_pred)
print(f"MSE:  {mse:.2f}")
print(f"RMSE: {mse ** 0.5:.2f}")
print(f"R2:   {r2_score(y_test, reg_pred):.4f}")
for name, c in zip(X.columns, reg.coef_):
    print(f"{name}: {c:.2f}")
# With the other features fixed, one more month of age lowers the predicted price by about this amount.
```

</details>

<details><summary>得分点</summary>

- 3 分｜缺失、删编号
- 3 分｜独热编码 drop_first
- 4 分｜X、y 和拆分参数
- 6 分｜fit、predict、三个分数
- 4 分｜打印系数；解释：其他不变，每旧一个月，预测价少这么多

</details>

