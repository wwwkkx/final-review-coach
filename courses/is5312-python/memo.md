<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# Python 编程与数据分析　背诵卡

粗体是得分词。先看中文讲解弄懂，再合上写英文。

<a id="c-pandas"></a>

## 英文 → Pandas 写法

题目这样问：*Write the pandas code for each phrase. The table is df with columns Branch, Amount, Rating, Age.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **df.shape** | how many rows and columns：几行几列 | 没有括号 |
| **df["Branch"].value_counts()** | the number of orders in each branch：每个分店几单 | 从多到少排好 |
| **df.groupby("Branch")["Amount"].mean()** | average amount by branch：每个分店的平均金额 | 总额换成 sum() |
| **df.isnull().sum()** | missing values in each column：每一列缺几个 |  |
| **df["Rating"].fillna(df["Rating"].mean())** | fill missing ratings with the mean：用平均数填 | 要存回 df["Rating"] |
| **df[df["Age"] != 999]** | remove rows where age is 999：删掉 999 的行 | 要存回 df |
| **df[(df["Branch"] == "Central") & (df["Amount"] > 100)]** | both conditions：两个条件都要 | 各加括号，用 & |
| **df.sort_values("Amount", ascending=False).head(5)** | top 5 by amount：金额前五 |  |

怎么记：看到英文，手先动

<a id="c-numpy"></a>

## 英文 → NumPy 写法

题目这样问：*Write the NumPy code for each phrase. data has one row per city and one column per month.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **data.mean(axis=1)** | the average of each city：每个城市（每行）的平均 | 每个月（每列）用 axis=0 |
| **np.where(avg == avg.max())[0]** | all positions of the highest value：所有并列最高的位置 | argmax 只给第一个 |
| **data[:, 5:8]** | June to August：六到八月 | 一月是第 0 列，右边不含 |
| **data[:, [11, 0, 1]]** | December, January, February：不连续的三列 | 用列表 |
| **(data[:, 5:8] >= 20).all(axis=1)** | every month is at least 20：三个月都达到 | 有一个就行用 any |
| **np.unique(x, return_counts=True)** | how many times each value appears：每个值几次 | 得到两个数组 |

怎么记：axis=0 往下压，axis=1 往右压

<a id="c-class"></a>

## class 的五个得分点

题目这样问：*What must a two-class program contain?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **def __init__(self, …)** | 新建时自动运行，把资料存到 self 上 | 前后各两条下划线 |
| **def __str__(self): return f"…"** | print(对象) 时用 | return，不是 print |
| **self.items = []** | 写在 __init__ 里面的空列表 | 用来装对象 |
| **for r in self.items: total += r.score** | 循环里点出每个对象的分数 | r 是对象，不是数字 |
| **return avg, avg >= 7** | 一次交出两个值 | 外面写 avg, ok = shop.result() |

怎么记：初 · 串 · 装 · 点 · 还

<a id="c-ml"></a>

## sklearn 九步

题目这样问：*List the steps of building a classification model.*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **read_csv** and check **isnull().sum()** | 读进来，看缺失 |  |
| **fillna** with the median | 补缺失 |  |
| **drop** the ID column | 删编号 |  |
| **LabelEncoder** for two values, **get_dummies** for three or more | 文字变数字 |  |
| **X = df.drop(columns=[target])**, **y = df[target]** | 分开资料和结果 |  |
| **train_test_split** | 分训练和测试 | X_train, X_test, y_train, y_test 次序不能乱 |
| **fit** on the training set | 学 | 只用训练的 |
| **predict** on the test set | 猜 |  |
| **confusion_matrix**, **accuracy**, **precision**, **recall**, **F1** | 打分 | 只用测试的 |

怎么记：读 · 补 · 删 · 变 · 分 · 拆 · 学 · 猜 · 评

