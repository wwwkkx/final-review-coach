<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# IS5312 Python 编程与数据分析

从第一个变量写到能训练一个分类模型。每题都有完整数据、期望输出和跑得通的答案，练到看见英文题目手就能动。

**我们复习时按这个题型结构练**：2 小时开卷上机，五大题：两个类的面向对象、NumPy 数组、NumPy 读文件、Pandas 清理和统计、sklearn 建模

写代码的题在自己电脑的 Jupyter 里做。练习本和数据都在[完整的项目](https://github.com/wwwkkx/final-review-coach)里：按绿色的 **Code**，再按 **Download ZIP**，解压后打开 `courses/is5312-python/notebooks/`。要装什么，看[使用说明](https://github.com/wwwkkx/final-review-coach/blob/main/docs/使用说明.md)里的“Python 练习本”。

[练习册](exercises.md)（43 题） · [背诵卡](memo.md)（4 张） · [模考 1：短片 · 充电站 · 水库 · 播客 · 还款](mock-1.md) · [模考 2：课外班 · 选手得分 · 噪音 · 包裹 · 二手手机](mock-2.md) · [Jupyter 练习本](notebooks/)

## 复习计划

| 天 | 主题 | 约 | 讲解 | 练习 | 背诵 |
|---|---|---|---|---|---|
| 1 | 变量、f-string、if；列表、字典、循环 | 170 分钟 | [变量、f-string 和 if：先让电脑记住东西](lessons/01-basics.md)<br>[列表、字典和循环：一个一个处理](lessons/02-list-dict.md) | [bas-01](exercises.md#bas-01)、[bas-02](exercises.md#bas-02)、[bas-03](exercises.md#bas-03) 等 7 题 | — |
| 2 | 函数和 class | 200 分钟 | [函数：把一段步骤装进盒子](lessons/03-functions.md)<br>[class：把资料和做法放在一起](lessons/04-class.md) | [fun-01](exercises.md#fun-01)、[fun-02](exercises.md#fun-02)、[fun-03](exercises.md#fun-03) 等 8 题 | [class 的五个得分点](memo.md#c-class) |
| 3 | NumPy：数组和读文件 | 190 分钟 | [NumPy：一整张数字表一次算完](lessons/05-numpy-1.md)<br>[NumPy 读文件：loadtxt、挑月份、分类](lessons/06-numpy-2.md) | [np1-01](exercises.md#np1-01)、[np1-02](exercises.md#np1-02)、[np1-03](exercises.md#np1-03) 等 6 题 | [英文 → NumPy 写法](memo.md#c-numpy)<br>[class 的五个得分点](memo.md#c-class) |
| 4 | Pandas：读、挑、清理 | 160 分钟 | [Pandas（上）：读进来、看一眼、挑出来、清干净](lessons/07-pandas-1.md) | [pd1-01](exercises.md#pd1-01)、[pd1-02](exercises.md#pd1-02)、[pd2-01](exercises.md#pd2-01) 等 6 题 | [英文 → Pandas 写法](memo.md#c-pandas)<br>[英文 → NumPy 写法](memo.md#c-numpy) |
| 5 | Pandas：分组、排序；画图 | 190 分钟 | [Pandas（下）：加新列、分组、排序](lessons/08-pandas-2.md)<br>[画图：先想好横轴竖轴，再照着公式写](lessons/09-plots.md) | [pd3-01](exercises.md#pd3-01)、[pd3-02](exercises.md#pd3-02)、[pd3-03](exercises.md#pd3-03) 等 6 题 | [英文 → Pandas 写法](memo.md#c-pandas) |
| 6 | sklearn：分类和回归 | 210 分钟 | [sklearn 分类：九步走完一遍](lessons/10-classification.md)<br>[线性回归：猜一个数字](lessons/11-regression.md) | [ml-01](exercises.md#ml-01)、[ml-02](exercises.md#ml-02)、[ml-03](exercises.md#ml-03) 等 8 题 | [sklearn 九步](memo.md#c-ml)<br>[英文 → Pandas 写法](memo.md#c-pandas) |
| 7 | 报错表、考场步骤、抄写卡 + 回炉 | 150 分钟 | [报错先看最后一行，考场两小时怎么用](lessons/12-errors.md)<br>[开卷抄写卡：画图、sklearn 和常用骨架](lessons/13-copy-card.md) | [exm-01](exercises.md#exm-01)、[exm-02](exercises.md#exm-02) | [class 的五个得分点](memo.md#c-class)<br>[英文 → NumPy 写法](memo.md#c-numpy)<br>[英文 → Pandas 写法](memo.md#c-pandas)<br>[sklearn 九步](memo.md#c-ml) |
| 8 | 模考 1 + 对照得分点自己批 | 180 分钟 | — | [模考 1：短片 · 充电站 · 水库 · 播客 · 还款](mock-1.md) | [class 的五个得分点](memo.md#c-class) |
| 9 | 只补错题：每个部分各重做一题 | 150 分钟 | — | — | [class 的五个得分点](memo.md#c-class)<br>[英文 → NumPy 写法](memo.md#c-numpy)<br>[英文 → Pandas 写法](memo.md#c-pandas)<br>[sklearn 九步](memo.md#c-ml) |
| 10 | 模考 2 | 170 分钟 | — | [模考 2：课外班 · 选手得分 · 噪音 · 包裹 · 二手手机](mock-2.md) | — |

每天的顺序都一样：先重做上次错的题，再看新讲解，再做题，最后默写学过的背诵卡。
