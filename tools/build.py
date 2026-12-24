#!/usr/bin/env python3
"""把 courses/*/src 里的题库源文件变成两样东西：

1. courses/*/exercises.md、memo.md、mock-*.md、README.md —— 在 GitHub 上直接能看的版本
2. app/data/*.js —— 网页用的数据（写成 js 是为了双击 index.html 也能打开）

只用标准库。用法：python tools/build.py          重新生成
                  python tools/build.py --check  只检查，不写文件（有错返回 1）
题库格式见 docs/content-format.md
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TYPES = {"mc": "选择", "sort": "分类", "num": "手算", "sa": "简答", "sql": "手写 SQL", "code": "写代码", "draw": "画图"}
FIELDS = ["T", "EN", "ZH", "INFO", "H1", "H2", "ITEMS", "CATS", "KEY", "DB", "ANS", "PTS", "OUT", "WHY", "SETUP"]
GEN = "<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->\n\n"
errors = []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def parse_questions(path):
    """@@ 题号 | 类型 | 知识点 | 难度 | 分值 开头，后面是一个个字段。"""
    out, cur, field = [], None, None
    for n, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        if raw.startswith("@@"):
            p = [s.strip() for s in raw[2:].split("|")]
            if len(p) < 4 or p[1] not in TYPES:
                err(f"{path}:{n}", f"题头写错了：{raw}")
                cur = None
                continue
            cur = {"id": p[0], "t": p[1], "topic": p[2], "lv": int(p[3]), "marks": float(p[4]) if len(p) > 4 and p[4] else 1, "_n": n, "_f": path.name, "opts": []}
            out.append(cur)
            field = None
            continue
        if cur is None:
            continue
        m = re.match(r"^([A-Z][A-Z0-9]*):(?: |$)(.*)$", raw)
        if m and m.group(1) in FIELDS:
            field = m.group(1)
            cur[field] = m.group(2)
            continue
        m = re.match(r"^(\*?)([A-F])\. (.*)$", raw)
        if m and cur["t"] == "mc" and field in ("T", "EN", "ZH", "INFO", "SETUP", None, "OPT"):
            if m.group(1):
                cur["ans"] = len(cur["opts"])
            cur["opts"].append(m.group(3))
            field = "OPT"
            continue
        if field == "OPT":
            if raw.strip():
                cur["opts"][-1] += "\n" + raw
            continue
        if field:
            cur[field] += "\n" + raw
    return out


def clean(q, course):
    w = f"{course}/{q['_f']}:{q['_n']} {q['id']}"
    r = {"id": q["id"], "t": q["t"], "topic": q["topic"], "lv": q["lv"], "marks": q["marks"]}
    g = lambda k: q.get(k, "").strip("\n").rstrip()
    r["title"] = g("T").split("\n")[0].strip()
    body = "\n".join(g("T").split("\n")[1:]).strip("\n")
    if body:
        r["stem"] = body
    for a, b in (("EN", "en"), ("ZH", "zh"), ("INFO", "info"), ("H1", "h1"), ("H2", "h2"), ("ANS", "model"), ("OUT", "out"), ("WHY", "why"), ("DB", "db"), ("SETUP", "setup")):
        if g(a):
            r[b] = g(a)
    if not r["title"]:
        err(w, "缺标题 T:")
    t = q["t"]
    if t == "mc":
        r["opts"], r["ans"] = q["opts"], q.get("ans")
        if len(q["opts"]) < 3 or q.get("ans") is None:
            err(w, "选择题至少 3 个选项，正确项前面加 *")
        if not r.get("why"):
            err(w, "选择题缺 WHY 解析")
    elif t == "sort":
        r["cats"] = [c.strip() for c in g("CATS").split(";") if c.strip()]
        r["items"] = []
        for ln in g("ITEMS").split("\n"):
            if ln.strip():
                a, _, b = ln.rpartition("=>")
                b = b.strip()
                if b not in r["cats"]:
                    err(w, f"分类里没有「{b}」")
                    continue
                r["items"].append([a.strip().lstrip("- "), r["cats"].index(b)])
        if len(r["items"]) < 3:
            err(w, "分类题至少 3 行")
    elif t == "num":
        r["key"] = []
        for part in g("KEY").split(";"):
            m = re.match(r"^\s*(?:(.*?)=)?\s*(-?[\d.]+)\s*(?:±\s*([\d.]+))?\s*$", part)
            if not m:
                err(w, f"KEY 写错：{part}")
                continue
            r["key"].append([(m.group(1) or "").strip(), float(m.group(2)), float(m.group(3) or 0.005)])
        if not r.get("why") and not r.get("model"):
            err(w, "手算题缺 WHY（步骤）")
    else:
        if not r.get("model"):
            err(w, "缺参考答案 ANS")
        r["pts"] = []
        for ln in g("PTS").split("\n"):
            if ln.strip():
                m = re.match(r"^-?\s*([\d.]+)\s*\|\s*(.*)$", ln)
                if not m:
                    err(w, f"PTS 写错：{ln}")
                    continue
                r["pts"].append([float(m.group(1)), m.group(2).strip()])
        if r["pts"]:
            s = sum(p[0] for p in r["pts"])
            if abs(s - r["marks"]) > 1e-6:
                err(w, f"得分点合计 {s:g}，题目写的是 {r['marks']:g}")
        elif t != "code" and t != "sql":
            err(w, "缺得分点 PTS")
        if t == "sql":
            m = re.search(r"```sql\n(.*?)```", r.get("model", ""), re.S)
            if not m:
                err(w, "SQL 题的 ANS 里要有 ```sql 代码块")
            else:
                r["sql"] = m.group(1).strip()
            if not r.get("db"):
                err(w, "SQL 题要写 DB:")
    return r


def parse_lesson(path, course):
    s = path.read_text(encoding="utf-8")
    m = re.match(r"# (.+?)\n+<!-- topic: (.+?) \| min: (\d+) -->\n", s)
    if not m:
        err(f"{course}/{path.name}", "讲解开头要写：# 标题 换行 <!-- topic: a, b | min: 20 -->")
        return None
    for im in re.findall(r"\]\((\.\./img/[^)]+)\)", s):
        if not (path.parent / im).exists():
            err(f"{course}/{path.name}", f"图不存在：{im}")
    return {"id": path.stem, "title": m.group(1).strip(), "topics": [x.strip() for x in m.group(2).split(",")], "min": int(m.group(3)), "md": s[m.end():].strip()}


def parse_memo(path):
    """## 题号 标题 ｜ 口诀 开头；每行 - 英文 ｜ 中文 ｜ 讲解，**粗体** 是得分词。"""
    out = []
    if not path.exists():
        return out
    for ln in path.read_text(encoding="utf-8").split("\n"):
        if ln.startswith("## "):
            head, _, hook = ln[3:].partition("｜")
            i, _, title = head.strip().partition(" ")
            out.append({"id": i, "title": title.strip(), "hook": hook.strip(), "ask": "", "lines": []})
        elif ln.startswith("? ") and out:
            out[-1]["ask"] = ln[2:].strip()
        elif ln.startswith("- ") and out:
            p = [x.strip() for x in ln[2:].split("｜")]
            out[-1]["lines"].append((p + ["", ""])[:3])
            if "**" not in p[0]:
                err(path, f"背诵行没有标粗体得分词：{p[0][:40]}")
    return out


def details(summary, body):
    return f"<details><summary>{summary}</summary>\n\n{body}\n\n</details>\n\n" if body else ""


def q_md(q, imgfix=""):
    lab = f"`{TYPES[q['t']]}`" + (f" `{q['marks']:g} 分`" if q["marks"] != 1 else "") + f" `难度 {'★' * q['lv']}` `{q['topic']}`"
    s = f'<a id="{q["id"]}"></a>\n\n### {q["id"]}　{q["title"]}\n\n{lab}\n\n'
    for k in ("en", "stem"):
        if q.get(k):
            s += q[k] + "\n\n"
    if q.get("setup"):
        s += q["setup"] + "\n\n"
    if q.get("db"):
        s += f"数据表见 [databases.md](databases.md#{q['db']})。\n\n"
    s += details("中文翻译", q.get("zh", ""))
    if q.get("info"):
        s += "> [!NOTE]\n> " + q["info"].replace("\n", "\n> ") + "\n\n"
    if q["t"] == "mc":
        s += "\n".join(f"- **{'ABCDEF'[i]}.** " + o.replace("\n", "\n  ") for i, o in enumerate(q["opts"])) + "\n\n"
        s += details("提示", q.get("h1", ""))
        s += details("答案和解析", f"**{'ABCDEF'[q['ans'] or 0]}**\n\n{q.get('why', '')}")
    elif q["t"] == "sort":
        s += "可选：" + " / ".join(q["cats"]) + "\n\n" + "\n".join(f"{i}. {a}" for i, (a, b) in enumerate(q["items"], 1)) + "\n\n"
        s += details("提示", q.get("h1", ""))
        s += details("答案和解析", "\n".join(f"{i}. {q['cats'][b]}" for i, (a, b) in enumerate(q["items"], 1)) + ("\n\n" + q["why"] if q.get("why") else ""))
    elif q["t"] == "num":
        s += details("提示", q.get("h1", ""))
        s += details("答案和步骤", "\n".join(f"- {n + '：' if n else ''}**{v:g}**" for n, v, _ in q["key"]) + "\n\n" + (q.get("why") or q.get("model", "")))
    else:
        s += details("提示 1：用什么", q.get("h1", ""))
        s += details("提示 2：骨架", q.get("h2", ""))
        s += details("期望输出", q.get("out", "") if q["t"] == "code" else "")
        s += details("参考答案", q["model"] + (("\n\n运行结果：\n\n" + q["out"]) if q.get("out") and q["t"] != "code" else ""))
        s += details("得分点", "\n".join(f"- {p:g} 分｜{x}" for p, x in q.get("pts", [])))
        s += details("为什么", q.get("why", ""))
    return s


def notebook(cells):
    """cells: ("md" 或 "code", 文字) 的列表 → .ipynb 的 JSON。"""
    out = []
    for i, (k, t) in enumerate(cells):
        x = {"cell_type": "markdown" if k == "md" else "code", "id": f"c{i:03d}", "metadata": {}, "source": t.splitlines(keepends=True)}
        if k == "code":
            x.update(execution_count=None, outputs=[])
        out.append(x)
    return json.dumps({"cells": out, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}, "nbformat": 4, "nbformat_minor": 5}, ensure_ascii=False, indent=1) + "\n"


def notebooks(d, title, qs):
    """同一组写代码题出两本：练习本（提示和期望输出折叠）和答案本。"""
    up = lambda t: t.replace("](img/", "](../img/")
    ex = [("md", f"# {title}\n\n先自己写，再点开“期望输出”对照。数据在 `../data/`。做完打开同名的 answers 对答案。")]
    an = [("md", f"# {title}（答案）")]
    for q in qs:
        head = f"### {q['id']}　{q['title']}（{q['marks']:g} 分）\n\n" + "".join(q[k] + "\n\n" for k in ("en", "stem", "setup") if q.get(k))
        ex.append(("md", up(head + details("中文翻译", q.get("zh", "")) + details("提示：用什么", q.get("h1", "")) + details("骨架", q.get("h2", "")) + details("期望输出", q.get("out", ""))).rstrip()))
        ex.append(("code", ""))
        an.append(("md", f"### {q['id']}　{q['title']}" + (f"\n\n{q['why']}" if q.get("why") else "")))
        an.append(("code", re.search(r"```python\n(.*?)```", q["model"], re.S).group(1).rstrip()))
        an.append(("md", "得分点\n\n" + "\n".join(f"- {p:g} 分｜{x}" for p, x in q.get("pts", []))))
    return notebook(ex), notebook(an)


def table(rows):
    return "\n".join(["| " + " | ".join(rows[0]) + " |", "|" + "---|" * len(rows[0])] + ["| " + " | ".join(r) + " |" for r in rows[1:]])


def db_md(dbs):
    """data/databases.sql 里每个库用 -- @db 名字 标题 开头。"""
    s = GEN + "# 练习用的数据库\n\n题目里用到的表和完整数据都在这里，全部是编出来的练习数据。\n\n"
    for d in dbs:
        s += f'<a id="{d["id"]}"></a>\n\n## {d["id"]}　{d["title"]}\n\n'
        for t in d["tables"]:
            s += f"**{t['name']}**\n\n" + table([t["cols"]] + t["rows"]) + "\n\n"
    return s


def parse_dbs(path):
    import sqlite3
    out = []
    if not path.exists():
        return out
    for part in re.split(r"^-- @db ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        head, _, sql = part.partition("\n")
        i, _, title = head.strip().partition(" ")
        con = sqlite3.connect(":memory:")
        con.executescript(sql)
        tables = []
        for (name,) in con.execute("select name from sqlite_master where type='table' order by rowid").fetchall():
            cur = con.execute(f'select * from "{name}"')
            tables.append({"name": name, "cols": [c[0] for c in cur.description], "rows": [["NULL" if v is None else str(v) for v in r] for r in cur.fetchall()]})
        out.append({"id": i, "title": title, "sql": sql.strip(), "tables": tables})
    return out


def run_sql(db, sql):
    import sqlite3
    con = sqlite3.connect(":memory:")
    con.executescript(db["sql"])
    m = re.match(r"\s*CREATE\s+VIEW\s+(\w+)", sql, re.I)
    if m:
        con.executescript(sql)
        cur = con.execute(f"SELECT * FROM {m.group(1)}")
    else:
        cur = con.execute(sql.rstrip().rstrip(";"))
    cols = [c[0] for c in cur.description]
    return cols, [["NULL" if v is None else (f"{v:.2f}".rstrip("0").rstrip(".") if isinstance(v, float) else str(v)) for v in r] for r in cur.fetchall()]


def build_course(d):
    c = d.name
    meta = json.loads((d / "src/course.json").read_text(encoding="utf-8"))
    dbs = parse_dbs(d / "src/databases.sql")
    dbm = {x["id"]: x for x in dbs}
    lessons = [x for x in (parse_lesson(p, c) for p in sorted((d / "lessons").glob("*.md"))) if x]
    qs, mocks = [], []
    op = d / "src/outputs.json"
    outs = json.loads(op.read_text(encoding="utf-8")) if op.exists() else {}
    for p in sorted((d / "src").glob("*.q.txt")):
        part = [clean(q, c) for q in parse_questions(p)]
        for q in part:
            if q["t"] == "code":
                if outs.get(q["id"]):
                    q["out"] = outs[q["id"]]
                elif not q.get("out"):
                    err(f"{c}/{q['id']}", "没有期望输出，请先运行 python tools/run_python.py")
            if q["t"] == "sql" and q.get("db") in dbm and q.get("sql"):
                try:
                    cols, rows = run_sql(dbm[q["db"]], q["sql"])
                    q["out"] = table([cols] + rows) if rows else "（0 行）"
                except Exception as e:
                    err(f"{c}/{q['id']}", f"参考 SQL 跑不通：{e}")
            elif q["t"] == "sql":
                err(f"{c}/{q['id']}", "DB 不存在")
        if p.name.startswith("mock"):
            k = p.name.split(".")[0]
            info = meta["mocks"][k]
            mocks.append({"id": k, **info, "qs": part})
        else:
            qs += part
    memo = parse_memo(d / "src/memo.txt")
    # 互相引用检查
    ids = [q["id"] for q in qs] + [q["id"] for m in mocks for q in m["qs"]]
    for i in {x for x in ids if ids.count(x) > 1}:
        err(c, f"题号重复：{i}")
    topics = set(meta["topics"])
    for q in qs + [q for m in mocks for q in m["qs"]]:
        if q["topic"] not in topics:
            err(c, f"{q['id']} 的知识点 {q['topic']} 没登记在 course.json")
        for f in ("en", "stem", "zh", "info", "h1", "h2", "model", "out", "why", "setup"):
            for im in re.findall(r"\]\((img/[^)]+)\)", q.get(f, "")):
                if not (d / im).exists():
                    err(c, f"{q['id']} 图不存在：{im}")
    lids, mids = {x["id"] for x in lessons}, {x["id"] for x in memo}
    taught = {t for x in lessons for t in x["topics"]}
    for t in topics - taught:
        err(c, f"知识点 {t} 没有讲解")
    for t in taught - topics:
        err(c, f"讲解里的知识点 {t} 没登记")
    byt = {}
    for q in qs:
        byt.setdefault(q["topic"], []).append(q["id"])
    for t in topics:
        if t not in byt:
            err(c, f"知识点 {t} 没有练习题")
    seen_l, seen_q = set(), set()
    for k, day in enumerate(meta["days"], 1):
        for x in day.get("lessons", []):
            if x not in lids:
                err(c, f"第 {k} 天的讲解 {x} 不存在")
            seen_l.add(x)
        day["qs"] = [i for t in day.get("topics", []) for i in byt.get(t, [])] + day.get("qs", [])
        for x in day["qs"]:
            if x not in ids:
                err(c, f"第 {k} 天的题 {x} 不存在")
            seen_q.add(x)
        for x in day.get("memo", []):
            if x not in mids:
                err(c, f"第 {k} 天的背诵卡 {x} 不存在")
        if day.get("mock") and day["mock"] not in meta["mocks"]:
            err(c, f"第 {k} 天的模考不存在")
    for x in lids - seen_l:
        err(c, f"讲解 {x} 没排进计划")
    for x in {q["id"] for q in qs} - seen_q:
        err(c, f"题 {x} 没排进计划")
    data = {"id": c, **{k: meta[k] for k in ("code", "name", "en", "intro", "topics", "days", "exam", "sections")}, **({"note": meta["note"]} if meta.get("note") else {}), "lessons": lessons, "qs": qs, "memo": memo, "mocks": mocks, "dbs": dbs}
    files = {}
    # 练习册
    s = GEN + f"# {meta['name']}　练习册\n\n先做，再点开答案。写代码、手写 SQL、画图和简答题建议写在纸上，写完按得分点自己打分。\n\n"
    s += " · ".join(f"[{n}](#sec-{i})" for i, (n, _) in enumerate(meta["sections"])) + "\n\n"
    for i, (n, ts) in enumerate(meta["sections"]):
        s += f'<a id="sec-{i}"></a>\n\n## {n}\n\n'
        for t in ts:
            for q in qs:
                if q["topic"] == t:
                    s += q_md(q)
    missing = topics - {t for _, ts in meta["sections"] for t in ts}
    if missing:
        err(c, f"sections 里漏了 {missing}")
    files[d / "exercises.md"] = s
    for m in mocks:
        s = GEN + f"# {m['title']}\n\n{m['intro']}\n\n- 时间：{m['minutes']} 分钟\n- 满分：{m.get('total') or sum(q['marks'] for q in m['qs']):g} 分\n- 规则：{m['rules']}\n\n"
        if m.get("case"):
            s += "## 案例\n\n" + m["case"] + "\n\n" + details("中文翻译", m.get("case_zh", "")) + "## 题目\n\n"
        files[d / f"{m['id']}.md"] = s + "".join(q_md(q) for q in m["qs"])
    if memo:
        s = GEN + f"# {meta['name']}　背诵卡\n\n粗体是得分词。先看中文讲解弄懂，再合上写英文。\n\n"
        for m in memo:
            s += f'<a id="{m["id"]}"></a>\n\n## {m["title"]}\n\n' + (f"题目这样问：*{m['ask']}*\n\n" if m["ask"] else "")
            s += table([["要写的英文", "中文意思", "讲解"]] + [[x.replace("|", "\\|") for x in ln] for ln in m["lines"]]) + "\n\n" + (f"怎么记：{m['hook']}\n\n" if m["hook"] else "")
        files[d / "memo.md"] = s
    if dbs:
        files[d / "databases.md"] = db_md(dbs)
    if meta.get("notebooks"):
        qm = {q["id"]: q for q in qs}
        sets = [(f"day-{k:02d}", f"第 {k} 天：{day['title']}", [qm[i] for i in day["qs"] if qm[i]["t"] == "code"]) for k, day in enumerate(meta["days"], 1)]
        sets += [(m["id"], m["title"], [q for q in m["qs"] if q["t"] == "code"]) for m in mocks]
        for name, title, part in sets:
            if part:
                files[d / f"notebooks/{name}.ipynb"], files[d / f"notebooks/{name}-answers.ipynb"] = notebooks(d, title, part)
    s = GEN + f"# {meta['code']} {meta['name']}\n\n{meta['intro']}\n\n**我们复习时按这个题型结构练**：{meta['exam']}\n\n" + (f"{meta['note']}\n\n" if meta.get("note") else "")
    s += f"[练习册](exercises.md)（{len(qs)} 题）" + (f" · [背诵卡](memo.md)（{len(memo)} 张）" if memo else "") + "".join(f" · [{m['title']}]({m['id']}.md)" for m in mocks) + (" · [练习用数据库](databases.md)" if dbs else "") + (" · [Jupyter 练习本](notebooks/)" if meta.get("notebooks") else "") + "\n\n## 复习计划\n\n"
    lt = {x["id"]: x for x in lessons}
    mt = {x["id"]: x for x in memo}
    rows = [["天", "主题", "约", "讲解", "练习", "背诵"]]
    for k, day in enumerate(meta["days"], 1):
        n = len(day["qs"])
        ex = "、".join(f"[{i}](exercises.md#{i})" for i in day["qs"][:3]) + (f" 等 {n} 题" if n > 3 else "")
        if day.get("mock"):
            ex = f"[{meta['mocks'][day['mock']]['title']}]({day['mock']}.md)"
        rows.append([str(k), day["title"], f"{day['min']} 分钟", "<br>".join(f"[{lt[x]['title']}](lessons/{x}.md)" for x in day.get("lessons", []) if x in lt) or "—", ex or "—", "<br>".join(f"[{mt[x]['title']}](memo.md#{x})" for x in day.get("memo", []) if x in mt) or "—"])
    files[d / "README.md"] = s + table(rows) + "\n\n每天的顺序都一样：先重做上次错的题，再看新讲解，再做题，最后默写学过的背诵卡。\n"
    return data, files


def main():
    check = "--check" in sys.argv
    index, files = [], {}
    for d in sorted((ROOT / "courses").iterdir()):
        if not (d / "src/course.json").exists():
            continue
        data, f = build_course(d)
        files.update(f)
        files[ROOT / "app/data" / f"{d.name}.js"] = "(window.COURSES=window.COURSES||{})[" + json.dumps(d.name) + "]=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";\n"
        index.append({"id": d.name, "code": data["code"], "name": data["name"], "en": data["en"], "intro": data["intro"], "n": {"lessons": len(data["lessons"]), "qs": len(data["qs"]), "memo": len(data["memo"]), "mocks": len(data["mocks"]), "days": len(data["days"])}})
        print(f"{d.name}: 讲解 {len(data['lessons'])}，练习 {len(data['qs'])}，背诵 {len(data['memo'])}，模考 {len(data['mocks'])}（{sum(len(m['qs']) for m in data['mocks'])} 题），计划 {len(data['days'])} 天")
    coach = {p.stem: p.read_text(encoding="utf-8").strip() for p in sorted((ROOT / "coach").glob("*.md")) if p.stem != "README"}
    files[ROOT / "app/data/index.js"] = "window.COURSE_INDEX=" + json.dumps(index, ensure_ascii=False) + ";\nwindow.COACH=" + json.dumps(coach, ensure_ascii=False).replace("</", "<\\/") + ";\n"
    if errors:
        print("\n".join(["", f"有 {len(errors)} 处要改："] + ["  " + e for e in errors]))
        if check:
            sys.exit(1)
    stale = []
    for p, s in files.items():
        old = p.read_text(encoding="utf-8") if p.exists() else None
        if old != s:
            stale.append(p)
            if not check:
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text(s, encoding="utf-8", newline="\n")
    if check and stale:
        print("下面这些文件不是最新的，请运行 python tools/build.py：", *stale, sep="\n  ")
        sys.exit(1)
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
