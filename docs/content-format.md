# 题库格式

所有内容都在 `courses/<课>/` 里，是普通文字文件。改完运行：

```
python tools/build.py          # 检查，并重新生成网页数据和 exercises.md 等
python tools/build.py --check  # 只检查
```

只要 Python 3，不用装别的。

## 一门课有什么

```
courses/is5413-database/
  lessons/01-xxx.md      讲解（自己写）
  img/                   图
  src/course.json        课名、知识点、每天的计划、模考说明（自己写）
  src/*.q.txt            练习（自己写）；mock-1.q.txt 是模考
  src/memo.txt           背诵卡（自己写）
  src/databases.sql      练习用的数据库（只有数据库课有）
  README.md exercises.md memo.md mock-1.md …   生成的，不要直接改
```

## 讲解

```
# 标题
<!-- topic: rag, context | min: 40 -->

正文用 Markdown。
```

`topic` 是知识点代号，要先写在 `course.json` 的 `topics` 里。四种提示框：`> [!TIP]` 大白话，`> [!IMPORTANT]` 考试这样写，`> [!WARNING]` 容易错，`> [!NOTE]` 背景。

## 练习

每道题用一行 `@@` 开头：题号、题型、知识点、难度 1 到 3、分值。

```
@@ cm-01 | mc | choose-model | 1
T: 短标题
第二行开始是题目正文（中文题写这里）
EN: 英文题目
ZH: 中文翻译
INFO: 题目要用的表格或背景
H1: 提示 1，说用什么
H2: 提示 2，给骨架
A. 选项
*B. 正确的选项前面加 *
C. 选项
WHY: 为什么对，每个错的错在哪
```

| 题型 | 代号 | 特别的字段 |
|---|---|---|
| 选择 | `mc` | `A.` 到 `F.`，正确的加 `*`；要有 `WHY:` |
| 分类 | `sort` | `CATS: 甲; 乙`；`ITEMS:` 下面每行 `内容 => 甲` |
| 手算 | `num` | `KEY: 名字=数字 ±误差; …`；`WHY:` 写步骤 |
| 简答 | `sa` | `ANS:` 参考答案；`PTS:` 每行 `分数 \| 得分点`，加起来等于分值 |
| 手写 SQL | `sql` | `DB: 数据库名`；`ANS:` 里放一个 ```` ```sql ```` 代码块，生成时会真的跑一遍 |
| 写代码 | `code` | `ANS:` 里放 ```` ```python ```` 代码块；先运行 `python tools/run_python.py` 得到期望输出 |
| 画图 | `draw` | `ANS:` 放参考图；`PTS:` 得分点 |

## 背诵卡

```
## f-rag 标题 ｜ 一句怎么记
? 题目会这样问
- The log shows it found the **wrong document**. ｜ 中文意思 ｜ 讲解
```

每行一个得分点，粗体是一定要写的词。

## 图

`tools/figures/` 里的 Python 文件画出大部分的图：`python tools/make_figures.py is5542-genai`。也可以直接放自己的 SVG 或 PNG 到 `img/`。

## 加一门新课

1. 复制一门课的 `src/course.json`，改成新的课名、知识点和计划。想在“计划”最上面提醒一件事（例如要先装什么），写在 `note` 里，可以不写。
2. 每个知识点至少写一篇讲解、一道题。
3. 运行 `python tools/build.py`，它会列出缺了什么。

**只放自己写的内容。** 不要放学校的试卷、课件、录音、教科书原文，也不要放翻译或稍微改几个字的版本。
