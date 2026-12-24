<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# IS5542 商业生成式 AI

不考写程序，考遇到一个情景会不会判断：选哪个模型、答错了错在哪、权限和数据怎么管、分数怎么比、公不公平。

**我们复习时按这个题型结构练**：2 小时开卷：20 道选择 20 分，3 道简答 30 分，3 道案例选 2 道，每道 25 分

[练习册](exercises.md)（83 题） · [背诵卡](memo.md)（11 张） · [模考 1](mock-1.md) · [模考 2](mock-2.md)

## 复习计划

| 天 | 主题 | 约 | 讲解 | 练习 | 背诵 |
|---|---|---|---|---|---|
| 1 | 模型怎么写字 + 怎么选模型 | 130 分钟 | [大模型怎么写出一句话](lessons/01-how-llm.md)<br>[选模型：先画及格线，再比谁合算](lessons/02-choose-model.md) | [llm-01](exercises.md#llm-01)、[llm-02](exercises.md#llm-02)、[llm-03](exercises.md#llm-03) 等 12 题 | [怎样拿分](memo.md#f-score)<br>[选哪个模型](memo.md#f-model) |
| 2 | RAG、长输入、幻觉 | 170 分钟 | [RAG：先找资料，再回答](lessons/03-rag.md)<br>[长输入：放得下，不等于用得好](lessons/04-context.md)<br>[幻觉：说得很顺，却是编的](lessons/05-hallucination.md) | [rag-01](exercises.md#rag-01)、[rag-02](exercises.md#rag-02)、[rag-03](exercises.md#rag-03) 等 17 题 | [答错了，错在哪](memo.md#f-rag)<br>[长输入](memo.md#f-context)<br>[能不能信](memo.md#f-trust)<br>[选哪个模型](memo.md#f-model) |
| 3 | 智能体 + 出错怎么办 | 140 分钟 | [聊天机器人、固定流程、智能体](lessons/06-agents.md)<br>[智能体出错时：没确认就不能说成功](lessons/07-reliability.md) | [ag-01](exercises.md#ag-01)、[ag-02](exercises.md#ag-02)、[ag-03](exercises.md#ag-03) 等 12 题 | [智能体怎样才靠得住](memo.md#f-agent)<br>[答错了，错在哪](memo.md#f-rag) |
| 4 | 权限和数据安全 | 120 分钟 | [权限和安全：在真正做事的地方把关](lessons/08-security.md) | [sec-01](exercises.md#sec-01)、[sec-02](exercises.md#sec-02)、[sec-03](exercises.md#sec-03) 等 9 题 | [谁能做这件事](memo.md#f-access)<br>[数据会不会出去](memo.md#f-data)<br>[智能体怎样才靠得住](memo.md#f-agent) |
| 5 | 评测：分数怎么来的 | 120 分钟 | [评测：分数怎么来的，比数字本身重要](lessons/09-evaluation.md) | [ev-01](exercises.md#ev-01)、[ev-02](exercises.md#ev-02)、[ev-03](exercises.md#ev-03) 等 7 题 | [两个分数怎么比](memo.md#f-eval)<br>[谁能做这件事](memo.md#f-access) |
| 6 | 公平、解释、管治 | 160 分钟 | [负责任的 AI：公平、说得清、有人负责](lessons/10-responsible.md)<br>[管治：框架、法律和私隐](lessons/11-governance.md) | [fair-01](exercises.md#fair-01)、[fair-02](exercises.md#fair-02)、[fair-03](exercises.md#fair-03) 等 14 题 | [公不公平](memo.md#f-fair)<br>[两个分数怎么比](memo.md#f-eval) |
| 7 | 提示、业务价值、答题框架 | 160 分钟 | [提示：把话说清楚的六件事](lessons/12-prompting.md)<br>[用在生意上：先选对问题，再一步步放大](lessons/13-value.md)<br>[简答和案例怎么写，八个答题框架](lessons/14-answering.md) | [pr-01](exercises.md#pr-01)、[pr-02](exercises.md#pr-02)、[pr-03](exercises.md#pr-03) 等 12 题 | [值不值得、怎样上线](memo.md#f-value)<br>[怎样拿分](memo.md#f-score)<br>[公不公平](memo.md#f-fair) |
| 8 | 模考 1 + 对照得分点自己批 | 170 分钟 | — | [模考 1](mock-1.md) | [怎样拿分](memo.md#f-score)<br>[能不能信](memo.md#f-trust) |
| 9 | 只补错题，11 张背诵卡各默写一次 | 110 分钟 | — | — | [怎样拿分](memo.md#f-score)<br>[选哪个模型](memo.md#f-model)<br>[答错了，错在哪](memo.md#f-rag)<br>[长输入](memo.md#f-context)<br>[能不能信](memo.md#f-trust)<br>[谁能做这件事](memo.md#f-access)<br>[数据会不会出去](memo.md#f-data)<br>[智能体怎样才靠得住](memo.md#f-agent)<br>[两个分数怎么比](memo.md#f-eval)<br>[公不公平](memo.md#f-fair)<br>[值不值得、怎样上线](memo.md#f-value) |
| 10 | 模考 2 | 170 分钟 | — | [模考 2](mock-2.md) | — |

每天的顺序都一样：先重做上次错的题，再看新讲解，再做题，最后默写学过的背诵卡。
