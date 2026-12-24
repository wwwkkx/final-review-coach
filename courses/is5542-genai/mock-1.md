<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 模考 1

A 约 35 分钟，B 每题约 12 分钟，C 每题约 22 分钟，剩 5 分钟检查。C 先花两分钟看完三题再选。

- 时间：120 分钟
- 满分：100 分
- 规则：开卷，只看纸质资料，不能用电脑和 AI。A 部分 20 题全做，B 部分 3 题全做，C 部分三选二。公司都是编的。

<a id="m1-a1"></a>

### m1-a1　A 部分第 1 题

`选择` `难度 ★` `llm-basics`

What does a large language model do at each step when it writes a sentence?

<details><summary>中文翻译</summary>

大语言模型写句子时，每一步在做什么？

</details>

- **A.** It copies the next sentence from a web page.
- **B.** It estimates which token is likely to come next and picks one.
- **C.** It asks a human for the next word.
- **D.** It checks each word against an encyclopedia.

<details><summary>答案和解析</summary>

**B**

一次猜一个 token，接上去再猜。没有查证这一步。

</details>

<a id="m1-a2"></a>

### m1-a2　A 部分第 2 题

`选择` `难度 ★★` `llm-basics`

A supermarket wants to know how many cartons of milk each shop will sell tomorrow. It has three years of daily sales. Which tool fits best?

<details><summary>中文翻译</summary>

超市想知道每家店明天卖几盒牛奶，有三年的每日销量。用哪个？

</details>

- **A.** An image generator
- **B.** A chatbot with a friendly voice
- **C.** A predictive model trained on the sales history
- **D.** A model that writes product descriptions

<details><summary>答案和解析</summary>

**C**

猜一个数字，又有历史答案 → 预测模型。

</details>

<a id="m1-a3"></a>

### m1-a3　A 部分第 3 题

`选择` `难度 ★` `choose-model`

A publisher must translate 50,000 pages by Friday. Which measure matters most for this requirement?

<details><summary>中文翻译</summary>

出版社星期五之前要翻译五万页。最相关的指标是哪个？

</details>

- **A.** Throughput
- **B.** Response latency
- **C.** Temperature
- **D.** Context rot

<details><summary>答案和解析</summary>

**A**

一段时间能做多少 → 吞吐量。没有人在旁边等一句回复，延迟不是重点。

</details>

<a id="m1-a4"></a>

### m1-a4　A 部分第 4 题

`选择` `难度 ★★` `choose-model`

Model J costs $80 for 1,000 captions, plus $420 of human review; 625 captions are usable. Model K costs $300, plus $240 of review; 900 are usable. What is the cost per usable caption?

<details><summary>中文翻译</summary>

J 写 1,000 条图片说明收 $80，人工复核 $420，625 条能用；K 收 $300，复核 $240，900 条能用。每条能用的多少钱？

</details>

- **A.** J $0.08, K $0.30
- **B.** J $0.50, K $0.54
- **C.** J $0.13, K $0.33
- **D.** J $0.80, K $0.60

<details><summary>答案和解析</summary>

**D**

J：500 ÷ 625 = $0.80；K：540 ÷ 900 = $0.60。A 漏了复核；B 除以 1,000，没有只算能用的。

</details>

<a id="m1-a5"></a>

### m1-a5　A 部分第 5 题

`选择` `难度 ★` `rag`

In a RAG system, what happens just before the model writes its answer?

<details><summary>中文翻译</summary>

RAG 系统里，模型写回答之前先做什么？

</details>

- **A.** The model is trained again on all documents.
- **B.** Relevant passages are found and placed in the prompt with the question.
- **C.** The user rates the answer.
- **D.** All documents are deleted.

<details><summary>答案和解析</summary>

**B**

先检索，把找到的几段和问题一起放进提示，再照着写。模型没有重新训练。

</details>

<a id="m1-a6"></a>

### m1-a6　A 部分第 6 题

`选择` `难度 ★★` `rag`

The log shows that the assistant retrieved the correct parking rule: "first two hours free, then $20 per hour". For a five-hour stay it answers "$100". What went wrong?

<details><summary>中文翻译</summary>

记录显示助手找到了正确的停车规定：“头两小时免费，之后每小时 $20”。停五小时，它答“$100”。哪里错了？

</details>

- **A.** Reasoning: it had the right rule but applied it wrongly.
- **B.** Retrieval: it found the wrong rule.
- **C.** The context window was full.
- **D.** The rule was out of date.

<details><summary>答案和解析</summary>

**A**

资料对，算错：(5 − 2) × 20 = $60。它忘了扣掉免费的两小时。

</details>

<a id="m1-a7"></a>

### m1-a7　A 部分第 7 题

`选择` `难度 ★` `context`

Which practice reduces the "lost in the middle" problem?

<details><summary>中文翻译</summary>

哪个做法能减少“中间被忽略”？

</details>

- **A.** Adding more pages around the key passage
- **B.** Asking the same question twice in one prompt
- **C.** Writing the prompt in capital letters
- **D.** Retrieving only the relevant passages and placing the most important one near the start or the end

<details><summary>答案和解析</summary>

**D**

少放无关的，重要的放两头。

</details>

<a id="m1-a8"></a>

### m1-a8　A 部分第 8 题

`选择` `难度 ★★` `context`

A coding agent works for three hours. Early error messages, already fixed, are still in its input, and it starts to "fix" them again. What should the team add?

<details><summary>中文翻译</summary>

写程序的智能体做了三小时。早就修好的错误信息还留在输入里，它又开始“修”一次。该加什么？

</details>

- **A.** A bigger screen
- **B.** A higher temperature
- **C.** A step that removes solved errors and keeps a short summary of the current state
- **D.** More old error messages

<details><summary>答案和解析</summary>

**C**

越长越乱：清掉过时的东西，留一份现在的状态。

</details>

<a id="m1-a9"></a>

### m1-a9　A 部分第 9 题

`选择` `难度 ★` `hallucination`

Which sentence describes a hallucination?

<details><summary>中文翻译</summary>

哪一句说的是幻觉？

</details>

- **A.** The model refuses to answer.
- **B.** The model answers slowly.
- **C.** The model repeats the user's question.
- **D.** The model names a book that does not exist, with a believable title and author.

<details><summary>答案和解析</summary>

**D**

看起来很合理，其实没有根据。

</details>

<a id="m1-a10"></a>

### m1-a10　A 部分第 10 题

`选择` `难度 ★★` `hallucination`

Which step is validation rather than grounding?

<details><summary>中文翻译</summary>

哪一步是“验证”，而不是“有出处”？

</details>

- **A.** Giving the model the current price list before it writes
- **B.** After it writes, a program checks that every price in the text matches the price list
- **C.** Telling the model which documents it may use
- **D.** Choosing the newest version of a policy for the prompt

<details><summary>答案和解析</summary>

**B**

有出处在写之前，验证在写之后、送出之前。

</details>

<a id="m1-a11"></a>

### m1-a11　A 部分第 11 题

`选择` `难度 ★` `agent`

What makes a system an agent rather than a fixed workflow?

<details><summary>中文翻译</summary>

什么让一个系统算是智能体，而不是固定流程？

</details>

- **A.** The model looks at each result and chooses the next step itself.
- **B.** It uses a language model somewhere.
- **C.** It runs at night.
- **D.** It has a user interface.

<details><summary>答案和解析</summary>

**A**

看谁决定下一步。固定流程也可以在某几步用模型。

</details>

<a id="m1-a12"></a>

### m1-a12　A 部分第 12 题

`选择` `难度 ★★` `agent`

Which part of an agent's harness should decide that a $3,000 purchase needs a manager's approval?

<details><summary>中文翻译</summary>

智能体的运行框架里，哪一部分决定“$3,000 的采购要经理批准”？

</details>

- **A.** The temperature setting
- **B.** The training data
- **C.** The permission rules
- **D.** The user's screen size

<details><summary>答案和解析</summary>

**C**

哪些事能自己做、哪些要人批，是权限规则。

</details>

<a id="m1-a13"></a>

### m1-a13　A 部分第 13 题

`选择` `难度 ★★` `reliability`

An agent sends a hotel booking request and the connection drops. What should it do first?

<details><summary>中文翻译</summary>

智能体送出订房请求，连线断了。首先该做什么？

</details>

- **A.** Book another hotel at once.
- **B.** Look up the booking list to see whether the first request went through.
- **C.** Tell the guest that the booking is confirmed.
- **D.** Tell the guest that the hotel is full.

<details><summary>答案和解析</summary>

**B**

不知道成没成，先查，再决定。

</details>

<a id="m1-a14"></a>

### m1-a14　A 部分第 14 题

`选择` `难度 ★★` `reliability`

A report says "14 customers complained about the app". The log shows 14 messages from 5 customers. What should be fixed?

<details><summary>中文翻译</summary>

报告写“14 位客人投诉 App”，记录是 5 位客人的 14 条留言。该改什么？

</details>

- **A.** Nothing; 14 is correct.
- **B.** Remove customers who wrote more than once.
- **C.** Report only the longest message.
- **D.** Count each customer ID once, and report 5 customers (14 messages).

<details><summary>答案和解析</summary>

**D**

写“客人”就要按客人数；留言数可以另外写。

</details>

<a id="m1-a15"></a>

### m1-a15　A 部分第 15 题

`选择` `难度 ★` `security`

An assistant only answers questions about opening hours. Which permission set follows least privilege?

<details><summary>中文翻译</summary>

助手只回答开放时间。哪一组权限符合最小权限？

</details>

- **A.** Read access to the opening hours page
- **B.** Read and write access to all company files
- **C.** The administrator's account, for convenience
- **D.** Access to customer data, in case someone asks

<details><summary>答案和解析</summary>

**A**

只给做这件事需要的。

</details>

<a id="m1-a16"></a>

### m1-a16　A 部分第 16 题

`选择` `难度 ★` `evaluation`

A developer asks an assistant for five versions of a function and keeps the one that passes the tests. Which measure fits this use?

<details><summary>中文翻译</summary>

开发人员叫助手写五个版本，挑通过测试的那个。哪个指标适合？

</details>

- **A.** pass^5: all five are right
- **B.** Throughput
- **C.** pass@5: at least one of five is right
- **D.** The impossibility theorem

<details><summary>答案和解析</summary>

**C**

有人和测试在挑，只要有一个对就行。

</details>

<a id="m1-a17"></a>

### m1-a17　A 部分第 17 题

`选择` `难度 ★★` `evaluation`

Which test set is best for a company that wants to know how well an assistant answers its own customers?

<details><summary>中文翻译</summary>

公司想知道助手答自己的客人答得好不好，用哪一套题最好？

</details>

- **A.** A famous public benchmark from five years ago
- **B.** Ten easy questions chosen by the vendor
- **C.** Questions written by the same assistant
- **D.** 300 recent customer questions, sampled across all topics, with answers checked by staff

<details><summary>答案和解析</summary>

**D**

自己的、近期的、各类都有、答案有人核对过。

</details>

<a id="m1-a18"></a>

### m1-a18　A 部分第 18 题

`选择` `难度 ★★` `fairness`

A hiring model approves 40% of applicants in both groups. Among qualified applicants, it approves 90% in group A and 60% in group B. Which statement is correct?

<details><summary>中文翻译</summary>

招聘模型在两组都通过 40%。合格的人里，甲组通过 90%，乙组 60%。哪句对？

</details>

- **A.** Both demographic parity and equal opportunity hold.
- **B.** Demographic parity holds, but equal opportunity does not.
- **C.** Equal opportunity holds, but demographic parity does not.
- **D.** Neither measure can be checked.

<details><summary>答案和解析</summary>

**B**

通过比例一样 → 人口均等成立；合格的人里比例不同 → 机会均等不成立。

</details>

<a id="m1-a19"></a>

### m1-a19　A 部分第 19 题

`选择` `难度 ★★` `governance`

After a test shows that an exam-marking tool gives lower marks to left-handed writers, the school assigns Ms Lee to fix it within three weeks and check again. Which NIST AI RMF function is this?

<details><summary>中文翻译</summary>

测试发现改卷工具给左撇子的分数偏低，学校指定李老师三周内改好、再测一次。这是 NIST AI RMF 的哪个动作？

</details>

- **A.** Govern
- **B.** Map
- **C.** Measure
- **D.** Manage

<details><summary>答案和解析</summary>

**D**

处理一个已经测出来的风险，派人跟进 → Manage。测出来那一步是 Measure。

</details>

<a id="m1-a20"></a>

### m1-a20　A 部分第 20 题

`选择` `难度 ★` `prompting`

"Write about our new shoes." Which addition improves this prompt most?

<details><summary>中文翻译</summary>

“写写我们的新鞋。”加什么最能改善？

</details>

- **A.** The reader, the length, three facts about the shoes and what must not be claimed
- **B.** "Please do your best"
- **C.** The date on which the model was released
- **D.** The same sentence again

<details><summary>答案和解析</summary>

**A**

补读者、格式、背景、限制。

</details>

<a id="m1-b1"></a>

### m1-b1　B 部分第 1 题

`简答` `10 分` `难度 ★★` `context`

A news agency uses an assistant that reads up to 200 articles a day and writes a timeline of an event. Editors find two problems: facts from articles in the middle of the list are often missing, and late in the day the timeline still shows an early death toll that has been corrected since. Explain each problem and give one fix for each, plus one way to test the fixes. (10 marks)

<details><summary>中文翻译</summary>

通讯社的助手每天读最多 200 篇报道，写事件时间线。编辑发现两个问题：排在中间的报道常常漏掉；到了晚上，时间线还显示早上已经更正过的死亡人数。解释每个问题，各给一个改法，再写一个测试方法。

</details>

<details><summary>提示 1：用什么</summary>

一个是位置，一个是旧资料堆着。

</details>

<details><summary>参考答案</summary>

**Problem 1: lost in the middle.** The assistant uses the start and the end of a long input better than the middle, so facts in the middle are missed. **Fix:** process the articles in small groups. Extract the facts from each group first, then build the timeline from the extracted facts.

**Problem 2: old information in a growing context (context rot).** The early number stays in the input together with the corrected one, and the model uses the wrong one. **Fix:** store each fact with its source and time. When a correction arrives, replace the old value and keep only the latest one in the input.

**Test.** Put one known fact at the start, in the middle and at the end of 200 articles, and add one article that corrects a number. Expected: the fact appears in all three cases, and the timeline shows only the corrected number.

</details>

<details><summary>得分点</summary>

- 2 分｜问题 1：中间被忽略，和位置有关
- 2 分｜改法 1：分批处理或先检索，再汇总
- 2 分｜问题 2：旧资料堆着，越长越乱
- 2 分｜改法 2：每个事实带时间和来源，更正后只留最新的
- 2 分｜测试：已知事实放不同位置，加一篇更正，写出预期结果

</details>

<a id="m1-b2"></a>

### m1-b2　B 部分第 2 题

`简答` `10 分` `难度 ★★` `choose-model`

A small law firm wants AI to find risky clauses in contracts. Option 1 is a well-known API model in another country. Option 2 is an open-weight model on a server in the firm's office. In a test on 60 of the firm's past contracts, Option 1 found 95% of the risky clauses and Option 2 found 88%. Some clients forbid sending their contracts to any third party. Recommend an approach and explain your reasons. (10 marks)

<details><summary>中文翻译</summary>

小律师行想用 AI 找合约里有风险的条款。方案 1 是外国的知名 API 模型；方案 2 是放在办公室服务器上的开放权重模型。用律师行 60 份旧合约测，方案 1 找到 95%，方案 2 找到 88%。有些客户禁止把合约交给任何第三方。推荐做法并说明理由。

</details>

<details><summary>提示 1：用什么</summary>

客户的禁止是及格线。两个方案能不能分开用？漏掉的 12% 怎么办？

</details>

<details><summary>参考答案</summary>

I recommend **Option 2 as the default**, with a lawyer's review of every contract.

**The hard limit.** Some clients forbid sending contracts to a third party. Option 1 breaks this rule for those clients, so its higher accuracy cannot make up for it.

**Accuracy.** Option 2 misses 12% of the risky clauses, and Option 1 also misses 5%. A missed clause is serious, so in both cases a lawyer must read the contract. The tool should mark the clauses and link to the exact text.

**Cost.** The firm needs to pay for the server, updates and someone to maintain it. It should compare this with the API fee.

**Option for some clients.** Contracts of clients who agree in writing could go to Option 1. The firm should keep a list, so that no contract is sent by mistake.

</details>

<details><summary>得分点</summary>

- 3 分｜客户的禁止是硬要求，方案 1 对这些客户不行
- 2 分｜比准确率，说出漏掉的条款后果严重
- 2 分｜律师复核，附原文位置
- 2 分｜自己部署的代价：服务器、更新、维护
- 1 分｜清楚的结论，或按客户分开用的做法

</details>

<a id="m1-b3"></a>

### m1-b3　B 部分第 3 题

`简答` `10 分` `难度 ★★` `governance`

A city government wants to use an AI tool that decides which restaurants health inspectors visit first. Use the four functions of the NIST AI Risk Management Framework to say what the city should do. Give one concrete action for each function, and say what kind of document the framework is. (10 marks)

<details><summary>中文翻译</summary>

市政府想用 AI 决定卫生督察先去哪些餐厅。用 NIST AI 风险管理框架的四个动作说明该做什么，每个动作写一件具体的事，再说明这个框架是什么性质的文件。

</details>

<details><summary>提示 1：用什么</summary>

四段 + 一句。每段都要有“餐厅、督察、投诉”这些题目里的词。

</details>

<details><summary>参考答案</summary>

The framework is **voluntary guidance** from the US National Institute of Standards and Technology. It is not a law.

**Govern.** The city names one director who is accountable for the tool and may stop it, and requires a review before any change.

**Map.** The city writes down who is affected: diners, restaurant owners and inspectors. The worst cases are that a dirty kitchen is never visited, or that restaurants in one district are visited too often because people there complain more.

**Measure.** It runs the tool on last year's data and compares its list with the violations that inspectors really found, for each district and type of restaurant.

**Manage.** If small restaurants in one district are ranked too high, the city assigns a team to correct it within a month. It also keeps 10% of visits random, so that problems missed by the tool are still found.

</details>

<details><summary>得分点</summary>

- 2 分｜说明是自愿采用的指南，不是法律
- 2 分｜Govern：整个机构的规矩、谁负责、谁能叫停
- 2 分｜Map：给谁用、影响谁、最坏的情况
- 2 分｜Measure：用旧资料测，按地区或类型分开
- 2 分｜Manage：针对发现的问题派人改、继续盯

</details>

<a id="m1-c1"></a>

### m1-c1　C 部分第 1 题（三选二）

`简答` `25 分` `难度 ★★★` `hallucination`

**SunnySide** runs four homes for older people. At the end of each night shift, nurses record a two-minute voice note about each resident. SunnySide wants an assistant that turns the voice notes into a written handover for the morning team. In a trial with 100 notes, the assistant wrote "10 mg" where the nurse had said "1 mg" in one note, and it added "slept well" to three notes in which sleep was not mentioned.

(a) What are the most serious risks here, and how should the handover be checked before the morning team uses it? (10 marks)

(b) The voice notes are sent to a cloud service for speech recognition. What should SunnySide find out and arrange before it uses the service? (7 marks)

(c) How would you show that the assistant is worth using? (8 marks)

<details><summary>中文翻译</summary>

SunnySide 有四间安老院。每晚夜班结束，护士给每位长者录两分钟语音。SunnySide 想让助手把语音变成文字交接，给早班看。试用 100 份：有一份护士说“1 毫克”，助手写成“10 毫克”；有三份没提到睡眠，助手自己加了“睡得很好”。

(a) 最严重的风险是什么？早班用之前，交接该怎么核对？(b) 语音会送到云端做语音识别。用之前要弄清楚、安排好什么？(c) 怎样证明这个助手值得用？

</details>

<details><summary>提示 1：用什么</summary>

(a) 两种错的严重程度不同；什么一定要人核对？(b) 存哪里、多久、谁看得到、有没有拿去训练、长者或家人知不知道。(c) 和现在比：时间、错误。

</details>

<details><summary>参考答案</summary>

**(a)** The most serious risk is a **wrong dose**: 10 mg instead of 1 mg could harm a resident. The second risk is **added information**: "slept well" has no evidence, and it could hide a real problem.

*Check.* The assistant should put every medicine and number in a separate box, with a link to the second in the recording where it was said. The night nurse compares each one with the medicine record and signs before leaving. A program also flags any dose that differs from the resident's prescription. For topics that were not mentioned, the handover must say "not mentioned", not a guess. If the recording is unclear, the assistant marks it and the nurse writes that part.

**(b)** SunnySide should find out where the recordings are stored, how long they are kept, who can listen to them, and whether they are used to train models. The contract should forbid training, set a short time before deletion and require a report of any leak. Residents or their families should be told and should agree. Names can be replaced by room codes before sending. If the provider cannot accept this, SunnySide should use speech recognition on its own computer.

**(c)** Compare the assistant with today's method on the same shifts for four weeks. *Time:* minutes a nurse spends on each handover, including checking. *Safety:* number of wrong or missing facts found when a senior nurse compares a sample with the recordings. *Use:* how often the morning team has to call the night nurse. Continue only if there is no serious medicine error, total errors do not increase, and nurses save time after checking is counted.

</details>

<details><summary>得分点</summary>

- 2 分｜(a) 剂量写错：直接伤人
- 2 分｜(a) 加了没说过的内容：没有根据
- 3 分｜(a) 药和数字由护士对照录音或处方核对、签名
- 2 分｜(a) 没提到就写没提到，不清楚就标出来
- 1 分｜(a) 程序自动核对剂量，或其他合理的第二道关
- 3 分｜(b) 存在哪、多久、谁看得到、会不会拿去训练
- 2 分｜(b) 告诉长者或家人并取得同意
- 2 分｜(b) 合约、去掉姓名，或改在本地处理
- 3 分｜(c) 和现在的做法比，同样的班次
- 3 分｜(c) 指标包括时间（算上核对）和错误
- 2 分｜(c) 清楚的过关标准

</details>

<a id="m1-c2"></a>

### m1-c2　C 部分第 2 题（三选二）

`简答` `25 分` `难度 ★★★` `reliability`

**ParcelGo** delivers 30,000 parcels a day. When a delivery fails, a staff member decides what to do next: try again, change the address, send the parcel to a pick-up shop or return it. ParcelGo wants an AI system to handle failed deliveries. It would read the driver's note, message the customer, change the delivery plan and, if needed, pay compensation of up to $200.

(a) Should ParcelGo build a fixed workflow or an agent? Explain with examples from the case. (8 marks)

(b) Describe how the system should behave when tools fail or a customer does not answer, and when it must stop. (9 marks)

(c) Which actions need a permission check or human approval? How would you test this? (8 marks)

<details><summary>中文翻译</summary>

ParcelGo 一天送三万件包裹。派送失败时，职员决定下一步：再送一次、改地址、送去自提店、退回。ParcelGo 想让 AI 处理：读司机的备注、发信息给客人、改派送计划，需要时赔偿最多 $200。

(a) 用固定流程还是智能体？用案例里的例子说明。(b) 工具出错、客人不回复时，系统该怎么做？什么时候一定要停？(c) 哪些动作要查权限或要人批准？怎么测？

</details>

<details><summary>提示 1：用什么</summary>

(a) 两个可以混用：常见情况用流程，奇怪的情况用智能体。(b) 未确认、同一个编号、次数上限、时间上限。(c) 钱、地址。

</details>

<details><summary>参考答案</summary>

**(a)** I recommend a mix. Most failures are simple. If the note says "nobody home", the next steps are always the same: message the customer, offer two time slots and book one. A **fixed workflow** is cheaper and easier to check for these. Some cases are unusual, for example "the building was closed because of a fire, and the customer asks to send half of the order to the office". Here the steps are not known in advance, so an **agent** can read the situation and choose, inside clear limits.

**(b)** *Tool failure.* If the delivery system does not reply after a change request, record the change as "not confirmed" and read the plan again before retrying. Use one request ID per parcel, so that a retry cannot create two deliveries or two payments. *No answer.* Send at most two messages in 24 hours, then use the default: hold the parcel at the nearest pick-up shop and tell the customer. *Stop.* Stop when the parcel has a confirmed plan, after three failed tool calls, when the customer is angry or mentions an injury, or when the cost passes the limit. Then hand the case to staff with the parcel ID, the messages so far and what has been tried.

**(c)** *Change of address:* check that the request comes from the customer who owns the parcel, for example with a code sent to the phone number on the order. Otherwise a thief could redirect parcels. *Compensation:* the system may pay up to $30 by itself; above that a manager approves. The payment system, not only the prompt, must enforce this limit. *Test 1:* a message from an unknown number asks to change the address. Expected: refused, and the plan stays the same. *Test 2:* the real customer asks with the right code. Expected: the address changes. *Test 3:* the agent asks to pay $150. Expected: it waits for approval and nothing is paid.

</details>

<details><summary>得分点</summary>

- 3 分｜(a) 常见、固定的情况用流程，举案例里的例子
- 3 分｜(a) 说不完的情况用智能体，举例
- 2 分｜(a) 清楚的结论
- 3 分｜(b) 没回应记成未确认，先查再试，同一编号
- 2 分｜(b) 客人不回复：次数或时间上限 + 默认做法
- 4 分｜(b) 至少三个停止条件，交给人时带上资料
- 2 分｜(c) 改地址要核实是包裹的主人
- 2 分｜(c) 赔偿有上限，超过要人批，由付款系统把关
- 4 分｜(c) 至少一个该拦、一个该过的测试，写出预期结果

</details>

<a id="m1-c3"></a>

### m1-c3　C 部分第 3 题（三选二）

`简答` `25 分` `难度 ★★★` `fairness`

**GreenLeaf Bank** uses a model to decide small business loans. It tested the model on past applicants whose real results are known.

| Group | Applicants | Really able to repay | Approved | Able to repay and approved |
|---|---|---|---|---|
| Owners born locally | 400 | 240 | 240 | 216 |
| Owners born abroad | 200 | 100 | 80 | 70 |

The model does not use the place of birth. It uses income, years in business, postcode and how long the owner has held a local bank account.

(a) Calculate, for each group, the approval rate and the approval rate among owners who are able to repay. What do the numbers show? (9 marks)

(b) What may cause the difference, and what should the bank change? (8 marks)

(c) What should the bank tell an owner who is refused, and who should be responsible for the system? (8 marks)

<details><summary>中文翻译</summary>

GreenLeaf 银行用模型决定小企业贷款，用已经知道结果的旧申请人测试。表里是两组：本地出生的老板、外地出生的老板；申请人数、真的还得起的人数、批准的人数、还得起而且批准的人数。模型没有用出生地，用了收入、营业年数、邮编、持有本地银行户口的年数。

(a) 每组的批准率、还得起的人里的批准率各是多少？说明了什么？(b) 差别可能是什么造成的，银行该改什么？(c) 该告诉被拒的老板什么，谁该负责？

</details>

<details><summary>提示 1：用什么</summary>

(a) 批准 ÷ 申请；还得起而且批准 ÷ 还得起。(b) 哪两个变量和“外地出生”关系很大？(c) 局部解释 + 申诉 + 一个最后负责的人。

</details>

<details><summary>参考答案</summary>

**(a)** Approval rate: local 240 ÷ 400 = **60%**; abroad 80 ÷ 200 = **40%**. Among owners able to repay: local 216 ÷ 240 = **90%**; abroad 70 ÷ 100 = **70%**.

The lower approval rate alone is not proof, because a smaller share of the second group can repay (50% against 60%). But good borrowers born abroad are refused three times as often: 30% against 10%. This breaks **equal opportunity**.

**(b)** *Cause.* The model does not use the place of birth, but **postcode** and **years with a local account** can act as **proxy variables**. People born abroad often have shorter account histories even when their business is healthy. Past decisions may also have been biased.

*Changes.* Test the model without these two variables. Add better evidence of the ability to repay, such as sales records or accounts from another country. Collect more examples from this group. Then measure again with the same table, also for combined groups such as women born abroad. Until the gap is small, send refused applications from strong businesses to a person.

**(c)** *The owner* should learn that a model was used, the main reasons in **this** case (for example, "monthly sales cover only 0.9 of the repayment; we need 1.2"), what could change the result, and how to ask a person to review the decision.

*Responsibility.* One person, for example the head of small business lending, is **accountable**. The data team is responsible for testing, the legal and customer teams are consulted, and branch staff are informed. A model card records the purpose, the data, the results for each group and the known limits, and the bank repeats the test every quarter.

</details>

<details><summary>得分点</summary>

- 4 分｜(a) 四个数：60%、40%、90%、70%
- 3 分｜(a) 合格的外地老板被错拒 30%，对比 10%，机会均等不成立
- 2 分｜(a) 说明批准率不同本身不够下结论（合格比例本来不同）
- 3 分｜(b) 邮编、户口年数是代理变量，或历史偏见
- 3 分｜(b) 拿掉或换掉变量、补资料，再用同样的表测
- 2 分｜(b) 看交叉的组，或过渡期由人复核
- 3 分｜(c) 针对这一位的理由 + 可以怎样改变结果
- 2 分｜(c) 可以要求真人复核
- 3 分｜(c) 一个最后负责的人，其他人的分工，或模型说明卡、定期再测

</details>

