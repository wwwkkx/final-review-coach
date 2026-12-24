#!/usr/bin/env python3
"""把 Python 课里的代码真的跑一遍，把输出写回去。只有改了 Python 课的内容才需要运行。

- 讲解 lessons/*.md：```python 代码块按顺序跑，后面紧跟的 ```text 换成实际输出；
  后面紧跟的 ![](../img/xxx.svg) 换成实际画出来的图
- 题库 src/*.q.txt：参考答案逐题单独跑，输出写进 src/outputs.json，图写进 img/out-题号.svg

需要 numpy、pandas、matplotlib、scikit-learn。用法：python tools/run_python.py
"""
import contextlib
import io
import json
import os
import re
import sys
import traceback
import warnings
from pathlib import Path

os.environ["MPLBACKEND"] = "Agg"
import matplotlib
matplotlib.rcParams["svg.hashsalt"] = "coach"
matplotlib.rcParams["figure.figsize"] = (6, 3.8)
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from build import parse_questions

C = ROOT / "courses/is5312-python"
os.chdir(C / "lessons")  # 和 notebooks/ 一样在课程目录下一层，../data/ 都能找到
plt.show = lambda *a, **k: None
bad = 0


def run(code, ns, where):
    global bad
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        try:
            exec(compile(code, where, "exec"), ns)
        except Exception as e:
            if "# 会报错" in code:
                print(f"{type(e).__name__}: {e}")
            else:
                bad += 1
                print("ERR", where, file=sys.stderr)
                traceback.print_exc()
    for x in w:
        print("  警告", where, str(x.message).split("\n")[0][:100], file=sys.stderr)
    return buf.getvalue().rstrip("\n")


def save_fig(path):
    if not plt.get_fignums():
        return False
    plt.savefig(path, format="svg", bbox_inches="tight", metadata={"Date": None, "Creator": None})
    s = Path(path).read_text(encoding="utf-8")
    Path(path).write_text(re.sub(r"[ \t]+$", "", s, flags=re.M), encoding="utf-8", newline="\n")
    plt.close("all")
    return True


for p in sorted((C / "lessons").glob("*.md")):
    s, ns, k = p.read_text(encoding="utf-8"), {}, 0
    out, pos = "", 0
    for m in re.finditer(r"```python\n(.*?)```\n(?:\n(?=```text\n|!\[))?(?:```text\n.*?```\n|(!\[[^\]]*\]\((\.\./img/py-[^)]+)\))\n)?", s, re.S):
        k += 1
        res = run(m.group(1), ns, f"{p.name}#{k}")
        out += s[pos:m.start()] + "```python\n" + m.group(1) + "```\n"
        rest = s[m.start():m.end()]
        if m.group(2):
            if not save_fig(C / "lessons" / m.group(3)):
                bad += 1
                print("没有图", p.name, k, file=sys.stderr)
            out += "\n" + m.group(2) + "\n"
        elif "```text" in rest:
            out += "\n```text\n" + res + "\n```\n"
            plt.close("all")
        elif res:
            print("  有输出但没写 ```text：", p.name, k, res[:60], file=sys.stderr)
        pos = m.end()
    p.write_text(out + s[pos:], encoding="utf-8", newline="\n")

outs = {}
for p in sorted((C / "src").glob("*.q.txt")):
    for q in parse_questions(p):
        if q["t"] != "code":
            continue
        m = re.search(r"```python\n(.*?)```", q.get("ANS", ""), re.S)
        if not m:
            bad += 1
            print("没有 python 代码块", q["id"], file=sys.stderr)
            continue
        text = run(m.group(1), {}, q["id"])
        fig = save_fig(C / f"img/out-{q['id']}.svg")
        outs[q["id"]] = ("```text\n" + text + "\n```" if text else "") + (f"\n\n![图](img/out-{q['id']}.svg)" if fig else "")
(C / "src/outputs.json").write_text(json.dumps(outs, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("跑了", len(outs), "题，出错", bad)
sys.exit(1 if bad else 0)
