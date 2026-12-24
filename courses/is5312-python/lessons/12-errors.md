# 报错先看最后一行，考场两小时怎么用
<!-- topic: basics, exam-skill | min: 35 -->

## 报错表

| 最后一行写着 | 多半是 | 怎么改 |
|---|---|---|
| `NameError: name 'df' is not defined` | 前面的格子没跑，或名字打错 | 从上往下重跑 |
| `SyntaxError: '(' was never closed` | 少了一个括号 | 看上一行 |
| `IndentationError` | 缩进没对齐 | 一律 4 个空格 |
| `KeyError: 'Raitng'` | 列名打错 | `print(df.columns)` 复制 |
| `FileNotFoundError` | 数据不在这个文件夹 | 看左边文件列表，改路径 |
| `TypeError: can only concatenate str` | 文字和数字直接相加 | 用 f-string |
| `ValueError: could not convert string to float` | 文字列没变成数字就去 fit | 回第 4 步编码 |
| `ValueError: Input X contains NaN` | 还有缺失值 | 回第 2 步补 |
| `The truth value of a Series is ambiguous` | 挑行时用了 and / or | 换成 `&` `\|`，各加括号 |
| `<bound method …>` 被打印出来 | 忘了方法后面的 `()` | 补上 |

```python
name = "Amy"
age = 20
print(name + age)      # 会报错
```

```text
TypeError: can only concatenate str (not "int") to str
```

## 考场顺序（以两小时为例）

1. **0–5 分钟**：建文件夹，把题目和数据放进去；新建 notebook，第一格写好 import。
2. **每题先圈三样**：要用哪个文件、要打印几行、有没有写格式（几位小数、要不要并列）。
3. **先会的，后不会的**。卡住 5 分钟就跳过，先写上注释说明思路。
4. **每做完一问就运行、存档**（Ctrl + S）。
5. **最后 10 分钟**：Restart Kernel and Run All Cells。从头到尾能跑通才算完。

> [!TIP]
> 开卷考试时，画图和 sklearn 后半段照抄自己的卡片，不用现想；时间留给 class、NumPy 和 Pandas。

## 交卷前检查

- 小数位数和题目一样吗？
- “最高”有没有可能并列？
- “大于”还是“大于等于”？
- 删行、填缺失之后，存回 df 了吗？
- 标题、横轴、竖轴写了吗？
