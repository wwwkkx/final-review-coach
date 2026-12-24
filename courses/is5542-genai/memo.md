<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 商业生成式 AI　背诵卡

粗体是得分词。先看中文讲解弄懂，再合上写英文。

<a id="f-score"></a>

## 怎样拿分

题目这样问：*How do I turn an idea into marks?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Answer **each part in its own paragraph**. | 问几件事，写几段 | 先圈问句 |
| Give a **specific action** and use **names from the case**. | 具体做法 + 题目里的人和系统 | 定义几乎不给分 |
| A test needs an **input** and an **expected result**. | 测试写输入和预期 | 一个该拦，一个该过 |
| End a choice with the **trade-off**: what we **give up**. | 选了以后说放弃了什么 |  |

怎么记：一问一段 · 做法加名词 · 一拦一过

<a id="f-model"></a>

## 选哪个模型

题目这样问：*Which model would you recommend?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Option Q is the **only option that meets every requirement**. | 只有 Q 每一条都过 | 先划掉不及格的 |
| P is more accurate, but it is **above the cost limit**. | 说出别的为什么不行 |  |
| **Total cost** includes staff time for **review and correction**. | 总成本要算复核和改错 |  |
| **Cost per accepted result** = (model fee + review) ÷ accepted results. | 每件合格结果的成本 | 分母只算能用的 |
| We should **test it on our own cases**, not only trust a public leaderboard. | 用自己的案例测 |  |

怎么记：及格线 → 划掉 → 每件合格多少钱

<a id="f-rag"></a>

## 答错了，错在哪

题目这样问：*The assistant gave a wrong answer. What went wrong and how would you fix it?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The log shows it found the **wrong (old) document**, so this is a **retrieval error**. | 找错资料：检索错 | 证据是记录 |
| It found the **right document** but calculated wrongly: a **reasoning error**. | 资料对、算错：推理错 |  |
| Fix retrieval: store **effective dates** and search only the **current version**. | 只找现行版本 |  |
| Fix reasoning: send the calculation to a **tool or fixed code**. | 计算交给工具 |  |
| If no document covers it, **say so and pass it to a person**. | 找不到就说找不到，转给人 |  |

怎么记：先看找到了什么

<a id="f-context"></a>

## 长输入

题目这样问：*Why does the assistant miss or mix up information in long inputs?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Lost in the middle**: it misses facts because of their **position**. | 中间被忽略：和位置有关 |  |
| **Context rot**: old and conflicting results **pile up**. | 越长越乱：旧东西堆着 | 离上限可以还很远 |
| Keep a **short index**, and **fetch only the passage** needed now. | 用到再取 |  |
| The context window is a **limit, not a guarantee**, so test the **effective** length. | 放得下不等于用得好 |  |

怎么记：位置 · 越积越乱 · 用到再取

<a id="f-trust"></a>

## 能不能信

题目这样问：*How can the answers be made more trustworthy?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| **Ground**: answer only from **current documents**, with a source. | 有出处 | 回答之前 |
| **Validate**: check facts and numbers **before sending**. | 验证 | 回答之后 |
| **Log**: save the question, **document version**, tool results and time. | 留记录 | 全程 |
| **Escalate**: pass unclear or **high-risk** cases to a person. | 交给人 |  |
| The company is **responsible** for what its chatbot says. | 机器人说的就是公司说的 |  |

怎么记：之前 · 之后 · 全程 · 没把握

<a id="f-access"></a>

## 谁能做这件事

题目这样问：*An unauthorised person changed a record through the assistant. How would you fix it?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The page checked **who the user is**, not whether the user **may change this record**. | 登录 ≠ 有权限 |  |
| The system saw only the **shared account**. | 后面的系统只看到公共账号 |  |
| At the **API or gateway**, check the **real user** and **this record** on every request. | 在接口按人和这一笔查 |  |
| Test: an unauthorised user is **refused**; an authorised user **succeeds**. | 一拦一过 |  |

怎么记：在做事的那一层查

<a id="f-data"></a>

## 数据会不会出去

题目这样问：*The model is inside the company. Is the data safe?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| List every **exit**: search, plug-ins, email and **outside logs**. | 列出所有出口 | 模型在内 ≠ 数据在内 |
| Look at the **real traffic** to see what is sent. | 看实际送了什么 |  |
| Put a **control at each exit**, for example a gateway that blocks customer data. | 每个出口一道关 |  |
| Send only **metadata** outside, such as time and error code. | 外面只收元数据 | 完整日志留在里面 |

怎么记：列出口 · 看流量 · 加关 · 两边测

<a id="f-agent"></a>

## 智能体怎样才靠得住

题目这样问：*How should the agent handle failures?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| No reply means **not confirmed**. **Check the record** before retrying. | 没回应 = 不知道，先查 | 不能写成功，也不能写失败 |
| A retry uses the **same request ID**, so nothing happens twice. | 同一个编号，不会重复 | 幂等 |
| Save a **checkpoint**: finished steps, processed IDs and results so far. | 检查点 |  |
| **Stop** after a limit on tries, time or cost, and **before** an action that cannot be undone. | 停止条件 |  |
| Count each **customer ID once**, and keep **links to the sources**. | 同一客人数一次，留来源 |  |

怎么记：不知道 · 同编号 · 存进度 · 会停

<a id="f-eval"></a>

## 两个分数怎么比

题目这样问：*Can we compare the two scores?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| The scores **cannot be compared directly**, because the **version, tries or tools** differ. | 条件不同不能直接比 | 每个不同写一句 |
| Test both on the **same representative tasks**, with **expected results** written first. | 同一批自己的真实任务 |  |
| Keep the **instructions, tools, tries, budget and scoring rules** the same. | 固定条件 |  |
| Report failures by **task type and severity**, not only the overall rate. | 按类型和严重程度拆开 |  |
| High on old questions but low on new ones suggests **contamination**. | 题目泄漏 | 用新题再测 |

怎么记：不能直接比 → 怎样重测 → 怎样报告

<a id="f-fair"></a>

## 公不公平

题目这样问：*The model treats one group worse. What should the company do?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Removing the column is not enough: a **proxy variable** can stand in for it. | 代理变量 | 邮编、学校 |
| **Compare results by group**, including **combined groups**. | 分组测，也看交叉的组 |  |
| **Equal opportunity**: qualified people in each group are approved **at a similar rate**. | 机会均等：只看合格的人 |  |
| Not every measure can hold at once, so **choose one and record the trade-off**. | 选一把尺，写下取舍 |  |
| Give the **reason for this case** and a way to **ask a person to review it**. | 理由和申诉 |  |

怎么记：代理 · 分组 · 选尺 · 理由和申诉

<a id="f-value"></a>

## 值不值得、怎样上线

题目这样问：*How would you show that the tool is worth using?*

| 要写的英文 | 中文意思 | 讲解 |
|---|---|---|
| Compare it **with today's method** on the **same work**. | 和现在的做法比 |  |
| Measure **time (including checking)** and **errors**. | 时间算上复核，也看错误 | “感觉快了”不算 |
| Launch in steps: **old cases**, shadow run, **small pilot**, then wider. | 分步上线 |  |
| Set a **pass mark** for each step and a way to **go back**. | 每步有标准，能退回 |  |

怎么记：和现在比 · 分四步

