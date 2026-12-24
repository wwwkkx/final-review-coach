# 一起改

欢迎指出错误、补题、加课。

## 只收自己写的

请不要提交这些，翻译或改几个字的版本也不行：

- 学校的试卷、样卷、测验题和官方答案
- 课件、讲义、录音和它们的文字稿
- 教科书、付费资料、别人的笔记
- 任何人的姓名、学号、成绩，或 API Key

知识点大家都能讲，但是题目、案例、公司和数据请自己编。

## 报错

开一个 issue，写清楚：哪门课、题号（例如 `rag-06`）、哪里错、你认为对的是什么。

## 改内容

1. 改 `courses/<课>/` 里的 `lessons/` 或 `src/`，格式见 [题库格式](docs/content-format.md)。
2. 运行 `python tools/build.py`，把生成的文件一起提交。
3. 数字、SQL、程序要真的算过、跑过。

## 改程序

网页没有任何依赖，改 `app/` 里的文件，刷新就看得到。提交前跑测试：

```
python tools/build.py --check
python -m unittest discover tests
cd tests && npm install && npm test
```

最后一行只有测试时才需要 Node，用的人不用装。
