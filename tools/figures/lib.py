"""画图小工具：用几行 Python 描述一张图，生成 SVG（不依赖第三方库）。

seq()  顺序图    cls() 类图    act() 泳道活动图
er()   ER / EER 图    uc() 用例图    flow() 方框流程图
坐标都用“格子”或像素手动给，换来的是图能照考试的样子摆。
"""
from html import escape
import unicodedata

FONT = "'PingFang SC','Microsoft YaHei','Noto Sans CJK SC','WenQuanYi Zen Hei',Arial,sans-serif"
INK, SUB, LINE, FILL, HEAD = "#1f2933", "#5b6770", "#3b4a54", "#ffffff", "#eef3f6"
ACC, WARN, NEW = "#0b6e78", "#b3401f", "#fff4d6"


def tw(s, size=13):
    """估算文字宽度：中文按 1 个字宽，英文按 0.56 个字宽。"""
    return sum(size if unicodedata.east_asian_width(c) in "WF" else size * 0.56 for c in str(s))


class SVG:
    def __init__(self, w, h, title):
        self.w, self.h, self.title, self.b = w, h, title, []

    def add(self, s):
        self.b.append(s)

    def rect(self, x, y, w, h, fill=FILL, stroke=LINE, r=0, sw=1.3, dash=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')

    def line(self, x1, y1, x2, y2, color=LINE, sw=1.3, dash=None, end=None, start=None):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        e = f' marker-end="url(#{end})"' if end else ""
        s = f' marker-start="url(#{start})"' if start else ""
        self.add(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{sw}"{d}{e}{s}/>')

    def poly(self, pts, color=LINE, sw=1.3, dash=None, end=None, fill="none", close=False):
        d = f' stroke-dasharray="{dash}"' if dash else ""
        e = f' marker-end="url(#{end})"' if end else ""
        p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        tag = "polygon" if close else "polyline"
        self.add(f'<{tag} points="{p}" fill="{fill}" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"{d}{e}/>')

    def circle(self, x, y, r, fill=FILL, stroke=LINE, sw=1.3):
        self.add(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

    def text(self, x, y, s, size=13, anchor="start", color=INK, bold=False, ul=False, italic=False, bg=False):
        if bg:
            w = tw(s, size) + 6
            x0 = {"start": x - 3, "middle": x - w / 2, "end": x - w + 3}[anchor]
            self.add(f'<rect x="{x0:.1f}" y="{y - size:.1f}" width="{w:.1f}" height="{size + 5:.1f}" fill="#fff"/>')
        a = ' font-weight="700"' if bold else ""
        a += ' text-decoration="underline"' if ul else ""
        a += ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}"{a}>{escape(str(s))}</text>')

    def out(self):
        def mk(i, path, fill, w=10, h=10, rx=9):
            return (f'<marker id="{i}" viewBox="0 0 10 10" refX="{rx}" refY="5" markerWidth="{w}" markerHeight="{h}" '
                    f'orient="auto-start-reverse" markerUnits="userSpaceOnUse"><path d="{path}" fill="{fill}" stroke="{LINE}" stroke-width="1.2"/></marker>')
        defs = ("<defs>" + mk("arr", "M0,0 L10,5 L0,10 z", LINE) + mk("open", "M0,0 L10,5 L0,10", "none", 12, 12)
                + mk("tri", "M0,0 L10,5 L0,10 z", "#fff", 16, 16) + "</defs>")
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w:.0f} {self.h:.0f}" width="{self.w:.0f}" height="{self.h:.0f}" '
                f'font-family="{FONT}" role="img" aria-label="{escape(self.title, True)}"><title>{escape(self.title)}</title>'
                f'{defs}<rect width="100%" height="100%" fill="#fff"/>' + "".join(self.b) + "</svg>\n")


# ---------------------------------------------------------------- 顺序图
def seq(title, parts, steps, gap=None, left=30):
    """parts: [(id, 标题, 类型)]，类型 actor / obj / view / ctrl / da / sys / new（new = 中途新建）
    steps: ("msg", 从, 到, 文字) 实线；("ret", 从, 到, 文字) 虚线；("new", 从, 到, 文字) 新建对象；
           ("loop"|"alt"|"opt", 条件) 开框；("else", 条件)；("end",) 关框；("note", 文字)
    """
    ids = [p[0] for p in parts]
    # 每一列的间距按最长的相邻消息算
    need = [90.0] * (len(ids))
    wbox = {p[0]: max(78, tw(p[1], 13) + 22) for p in parts}
    for s in steps:
        if s[0] in ("msg", "ret", "new"):
            a, b = ids.index(s[1]), ids.index(s[2])
            if a == b:
                if a < len(ids) - 1:
                    need[a] = max(need[a], tw(s[3], 12) + 46)
                continue
            lo, hi = min(a, b), max(a, b)
            per = (tw(s[3], 12) + 30 + (wbox[s[2]] / 2 if s[0] == "new" else 0)) / (hi - lo)
            for k in range(lo, hi):
                need[k] = max(need[k], per)
    for k in range(len(ids) - 1):
        need[k] = max(need[k], (wbox[ids[k]] + wbox[ids[k + 1]]) / 2 + 14)
    depth = 0
    mx = 0
    for s in steps:
        if s[0] in ("loop", "alt", "opt"):
            depth += 1
            mx = max(mx, depth)
        if s[0] == "end":
            depth -= 1
    pad = left + mx * 12
    x, cx = {}, pad + wbox[ids[0]] / 2
    for k, i in enumerate(ids):
        x[i] = cx
        cx += need[k]
    last = ids[-1]
    selfw = max([tw(s[3], 12) + 46 for s in steps if s[0] in ("msg", "ret") and s[1] == s[2] == last] or [0])
    W = x[last] + max(wbox[last] / 2, selfw) + pad
    top = 34
    H = top + 60 + sum({"msg": 32, "ret": 28, "new": 44, "loop": 30, "alt": 30, "opt": 30, "else": 26, "end": 14, "note": 26}[s[0]]
                       + (12 if s[0] == "msg" and s[1] == s[2] else 0) for s in steps) + 24
    g = SVG(W, H, title)
    g.text(W / 2, 20, title, 14, "middle", bold=True)
    kind = {p[0]: p[2] for p in parts}
    name = {p[0]: p[1] for p in parts}
    born = {}

    def head(i, y):
        w = wbox[i]
        if kind[i] == "actor":
            cxx = x[i]
            g.circle(cxx, y + 6, 6)
            g.line(cxx, y + 12, cxx, y + 26)
            g.line(cxx - 10, y + 17, cxx + 10, y + 17)
            g.line(cxx, y + 26, cxx - 8, y + 36)
            g.line(cxx, y + 26, cxx + 8, y + 36)
            g.text(cxx, y + 50, name[i], 12, "middle", bold=True)
            return y + 54
        fill = {"view": "#e8f1ff", "ctrl": "#e6f4ee", "da": "#f3f0fa", "new": NEW, "sys": HEAD}.get(kind[i], HEAD)
        yy = y + 16
        tag = {"view": "«view»", "ctrl": "«controller»"}.get(kind[i])
        h = 38 if tag else 28
        yy = y + 54 - h if kind[i] != "new" else y
        g.rect(x[i] - w / 2, yy, w, h, fill)
        if tag:
            g.text(x[i], yy + 14, tag, 10.5, "middle", SUB)
            g.text(x[i], yy + 30, name[i], 13, "middle", bold=True, ul=True)
        else:
            g.text(x[i], yy + 19, name[i], 13, "middle", bold=True, ul=True)
        return yy + h

    created = {s[2] for s in steps if s[0] == "new"}
    life = []
    for i in ids:
        if i not in created:
            born[i] = head(i, top)
    y = top + 78
    frames = []
    body = []  # 框要画在线的下面一层，先存起来
    for s in steps:
        k = s[0]
        if k in ("loop", "alt", "opt"):
            frames.append([k, s[1], y - 12, [], len(frames)])
            y += 30
        elif k == "else":
            frames[-1][3].append((y - 10, s[1]))
            y += 26
        elif k == "end":
            f = frames.pop()
            body.append((f, y - 8))
            y += 14
        elif k == "note":
            g.text(pad, y + 4, s[1], 12, color=WARN)
            y += 26
        elif k == "new":
            a, b = x[s[1]], x[s[2]]
            head(s[2], y - 14)
            born[s[2]] = y + 14
            edge = b - wbox[s[2]] / 2 if b > a else b + wbox[s[2]] / 2
            g.line(a, y, edge, y, end="arr")
            g.text((a + edge) / 2, y - 6, s[3], 12, "middle", bg=True)
            y += 44
        else:
            a, b = x[s[1]], x[s[2]]
            dash = "6 4" if k == "ret" else None
            mark = "open" if k == "ret" else "arr"
            if s[1] == s[2]:
                g.poly([(a, y), (a + 28, y), (a + 28, y + 14), (a + 2, y + 14)], dash=dash, end=mark)
                g.text(a + 34, y + 10, s[3], 12, bg=True)
                y += 44
            else:
                g.line(a, y, b, y, dash=dash, end=mark)
                g.text((a + b) / 2, y - 6, s[3], 12, "middle", color=INK if k == "msg" else SUB, bg=True)
                y += 32 if k == "msg" else 28
    bottom = y + 6
    under = []
    save, g.b = g.b, under
    for i in ids:
        if i in born:
            g.line(x[i], born[i], x[i], bottom, "#8a98a3", 1.1, "5 4")
    for (kd, cond, y0, elses, lv), y1 in body:
        x0, x1 = 8 + lv * 12, W - 8 - lv * 12
        g.rect(x0, y0, x1 - x0, y1 - y0, "none", ACC, sw=1.3)
        lab = {"loop": "Loop", "alt": "Alt", "opt": "Opt"}[kd]
        g.poly([(x0, y0), (x0 + 42, y0), (x0 + 42, y0 + 12), (x0 + 34, y0 + 18), (x0, y0 + 18)], ACC, fill="#e4f2f3", close=True)
        g.text(x0 + 6, y0 + 13, lab, 11.5, color=ACC, bold=True)
        g.text(x0 + 50, y0 + 14, f"[{cond}]", 12, color=ACC, bold=True, bg=True)
        for ye, c in elses:
            g.line(x0, ye, x1, ye, ACC, 1.1, "6 4")
            g.text(x0 + 50, ye + 14, f"[{c}]", 12, color=ACC, bold=True, bg=True)
    g.b = save[:1] + under + save[1:]
    g.h = bottom + 14
    return g.out()


# ---------------------------------------------------------------- 类图
def cls(title, boxes, links, w=None, h=None):
    """boxes: {id: (x, y, 名字, [属性], [方法]或None, 标签或None)}  坐标是左上角
    links: (甲, 乙, 甲端文字, 乙端文字, 类型, 名字, [拐点])
           类型：assoc 关联 / nav 导航箭头（指向乙）/ gen 泛化（乙是父类）/ whole 整体在乙 / link 关联类虚线（乙写成 "a|b" 表示连到 a-b 线的中点）
    """
    size = {}
    for i, (x, y, name, at, op, tag) in boxes.items():
        ww = max([tw(name, 13) + 26, 96] + [tw(a, 12) + 18 for a in at + (op or [])] + ([tw(tag, 11) + 20] if tag else []))
        hh = 26 + (14 if tag else 0) + max(1, len(at)) * 17 + 8 + ((len(op) * 17 + 8) if op else (14 if op is not None else 0))
        size[i] = (x, y, ww, hh)
    W = w or max(x + a for x, y, a, b in size.values()) + 24
    H = h or max(y + b for x, y, a, b in size.values()) + 24
    g = SVG(W, H, title)
    g.text(W / 2, 20, title, 14, "middle", bold=True)

    def c(i):
        x, y, a, b = size[i]
        return x + a / 2, y + b / 2

    def edge(i, tx, ty):
        x, y, a, b = size[i]
        cx, cy = x + a / 2, y + b / 2
        # 对得上就走直线
        if x + 8 <= tx <= x + a - 8:
            return (tx, y if ty < cy else y + b)
        if y + 8 <= ty <= y + b - 8:
            return (x if tx < cx else x + a, ty)
        dx, dy = tx - cx, ty - cy
        k = min((a / 2) / abs(dx) if dx else 9e9, (b / 2) / abs(dy) if dy else 9e9)
        return cx + dx * k, cy + dy * k

    mids = {}
    for lk in links:
        a, b, ta, tb, kind = lk[:5]
        name = lk[5] if len(lk) > 5 else ""
        via = lk[6] if len(lk) > 6 else []
        if kind == "link":
            p, q = mids[b]
            s = edge(a, p, q)
            g.line(s[0], s[1], p, q, dash="5 4")
            continue
        ca, cb = c(a), c(b)
        if via:
            pa, pb = edge(a, *via[0]), edge(b, *via[-1])
        else:
            xa, ya, wa, ha = size[a]
            xb, yb, wb, hb = size[b]
            lo, hi = max(xa, xb) + 10, min(xa + wa, xb + wb) - 10
            lo2, hi2 = max(ya, yb) + 10, min(ya + ha, yb + hb) - 10
            if lo <= hi:
                m = (lo + hi) / 2
                pa, pb = edge(a, m, cb[1]), edge(b, m, ca[1])
            elif lo2 <= hi2:
                m = (lo2 + hi2) / 2
                pa, pb = edge(a, cb[0], m), edge(b, ca[0], m)
            else:
                pa, pb = edge(a, *cb), edge(b, *ca)
        pts = [pa] + list(via) + [pb]
        end = {"nav": "arr", "gen": "tri"}.get(kind)
        g.poly(pts, end=end, sw=1.6 if kind == "nav" else 1.3, color=ACC if kind == "nav" else LINE)
        if kind == "whole":
            ex, ey = pb
            px, py = pts[-2]
            L = max(1, ((px - ex) ** 2 + (py - ey) ** 2) ** .5)
            ux, uy = (px - ex) / L, (py - ey) / L
            g.poly([(ex, ey), (ex + ux * 8 - uy * 5, ey + uy * 8 + ux * 5), (ex + ux * 16, ey + uy * 16), (ex + ux * 8 + uy * 5, ey + uy * 8 - ux * 5)], fill="#fff", close=True)
        k = len(pts) // 2
        mid = ((pts[k - 1][0] + pts[k][0]) / 2, (pts[k - 1][1] + pts[k][1]) / 2)
        mids[f"{a}|{b}"] = mid

        def lab(p, q, t):
            if not t:
                return
            horiz = abs(q[0] - p[0]) >= abs(q[1] - p[1])
            if horiz:
                s = 1 if q[0] > p[0] else -1
                g.text(p[0] + s * 7, p[1] - 6, t, 12, "start" if s > 0 else "end", ACC, bold=True)
            else:
                s = 1 if q[1] > p[1] else -1
                g.text(p[0] + 7, p[1] + (16 if s > 0 else -8), t, 12, "start", ACC, bold=True)
        lab(pts[0], pts[1], ta)
        lab(pts[-1], pts[-2], tb)
        if name:
            horiz = abs(pts[k][0] - pts[k - 1][0]) >= abs(pts[k][1] - pts[k - 1][1])
            if horiz:
                g.text(mid[0], mid[1] - 6, name, 11.5, "middle", SUB, italic=True, bg=True)
            else:
                g.text(mid[0] + 8, mid[1] + 4, name, 11.5, "start", SUB, italic=True, bg=True)
    for i, (x, y, name, at, op, tag) in boxes.items():
        _, _, ww, hh = size[i]
        g.rect(x, y, ww, hh, "#fff")
        hd = 26 + (14 if tag else 0)
        g.rect(x, y, ww, hd, "#e6f4ee" if tag else HEAD)
        if tag:
            g.text(x + ww / 2, y + 14, tag, 11, "middle", SUB)
        g.text(x + ww / 2, y + hd - 9, name, 13, "middle", bold=True)
        yy = y + hd + 16
        for a in at:
            g.text(x + 9, yy, a, 12)
            yy += 17
        if op is not None:
            yl = y + hd + max(1, len(at)) * 17 + 8
            g.line(x, yl, x + ww, yl)
            yy = yl + 16
            for o in op:
                g.text(x + 9, yy, o, 12, color=ACC)
                yy += 17
    return g.out()


# ---------------------------------------------------------------- 泳道活动图
def act(title, lanes, nodes, edges, lane_w=None, row_h=58):
    """lanes: [泳道名]；nodes: {id: (泳道序号或小数, 行, 类型, 文字)}，类型 start / end / act / dec / bar
    edges: (从, 到, 文字, [拐弯方式])，拐弯方式 "" 直走 / "L" 从左侧绕 / "R" 从右侧绕 / "H" 先横后竖 / "D" 先竖后横
    """
    lw = lane_w or [260] * len(lanes)
    lx = [20]
    for v in lw:
        lx.append(lx[-1] + v)
    rows = max(n[1] for n in nodes.values()) + 1
    top = 62
    W, H = lx[-1] + 20, top + rows * row_h + 24
    g = SVG(W, H, title)
    g.text(W / 2, 20, title, 14, "middle", bold=True)
    for k, n in enumerate(lanes):
        g.rect(lx[k], 32, lw[k], H - 44, "none", "#8a98a3", sw=1.1)
        g.rect(lx[k], 32, lw[k], 24, HEAD, "#8a98a3", sw=1.1)
        g.text(lx[k] + lw[k] / 2, 49, n, 13, "middle", bold=True)

    def wrap(t, n):
        out, cur, cw = [], "", 0
        for word in (t.split(" ") if all(ord(c) < 0x2e80 for c in t) else list(t)):
            sep = " " if cur and all(ord(c) < 0x2e80 for c in t) else ""
            if cw + tw(sep + word, 12) > n and cur:
                out.append(cur)
                cur, cw = word, tw(word, 12)
            else:
                cur += sep + word
                cw += tw(sep + word, 12)
        return out + [cur]
    pos = {}
    for i, (ln, r, kind, t) in nodes.items():
        k = int(ln)
        f = ln - k
        cx = lx[k] + lw[k] * (f if f else 0.5)
        cy = top + r * row_h + 22
        if kind in ("start", "end"):
            w = h = 18
        elif kind == "dec":
            w, h = 30, 30
        elif kind == "bar":
            w, h = (lw[k] * 0.55, 6)
        else:
            m = (lw[k] - 36) if not f else lw[k] * 0.46
            ls = wrap(t, m - 16)
            w = min(m, max(tw(s, 12) for s in ls) + 22)
            h = len(ls) * 15 + 12
        pos[i] = (cx, cy, w, h)
    drawn = []
    for e in edges:
        a, b, t = e[:3]
        how = e[3] if len(e) > 3 else ""
        xa, ya, wa, ha = pos[a]
        xb, yb, wb, hb = pos[b]
        if how in ("L", "R"):
            s = -1 if how == "L" else 1
            off = (e[4] if len(e) > 4 else 24)
            xs = min(xa - wa / 2, xb - wb / 2) - off if s < 0 else max(xa + wa / 2, xb + wb / 2) + off
            pts = [(xa + s * wa / 2, ya), (xs, ya), (xs, yb), (xb + s * wb / 2, yb)]
        elif how == "D":
            s = 1 if xa > xb else -1
            pts = [(xa, ya + ha / 2), (xa, yb), (xb + s * wb / 2, yb)]
        elif abs(xa - xb) < 3:
            pts = [(xa, ya + ha / 2), (xb, yb - hb / 2)]
        elif abs(ya - yb) < 3:
            s = 1 if xb > xa else -1
            pts = [(xa + s * wa / 2, ya), (xb - s * wb / 2, yb)]
        elif how == "H" or nodes[a][2] == "dec":
            s = 1 if xb > xa else -1
            tx = xb if nodes[b][2] != "bar" else max(xb - wb / 2 + 12, min(xb + wb / 2 - 12, xb))
            pts = [(xa + s * wa / 2, ya), (tx, ya), (tx, yb - hb / 2)]
        else:
            my = yb - hb / 2 - 11
            tx = xb if nodes[b][2] != "bar" else (max(xb - wb / 2 + 10, min(xb + wb / 2 - 10, xa)))
            pts = [(xa, ya + ha / 2), (xa, my), (tx, my), (tx, yb - hb / 2)] if abs(tx - xa) > 2 else [(xa, ya + ha / 2), (xa, yb - hb / 2)]
        g.poly(pts, end="arr")
        if t:
            (x1, y1), (x2, y2) = pts[0], pts[1]
            if abs(y1 - y2) < 2:
                s = 1 if x2 > x1 else -1
                drawn.append((x1 + s * 6, y1 - 6, t, "start" if s > 0 else "end"))
            else:
                drawn.append((x1 + 6, y1 + 15, t, "start"))
    for i, (ln, r, kind, t) in nodes.items():
        x, y, w, h = pos[i]
        if kind == "start":
            g.circle(x, y, 8, INK, INK)
        elif kind == "end":
            g.circle(x, y, 9)
            g.circle(x, y, 5, INK, INK)
        elif kind == "dec":
            g.poly([(x, y - 15), (x + 15, y), (x, y + 15), (x - 15, y)], fill="#fff", close=True)
            if t:
                g.text(x + 20, y + 4, t, 12, "start", color=SUB, bg=True)
        elif kind == "bar":
            g.rect(x - w / 2, y - 3, w, 6, INK, INK)
            g.text(x + w / 2 + 6, y + 4, t, 12, color=ACC, bold=True, bg=True)
        else:
            m = (lw[int(ln)] - 36) if not (ln - int(ln)) else lw[int(ln)] * 0.46
            ls = wrap(t, m - 16)
            g.rect(x - w / 2, y - h / 2, w, h, "#fff", r=11)
            for j, s in enumerate(ls):
                g.text(x, y - h / 2 + 17 + j * 15, s, 12, "middle")
    for x, y, t, a in drawn:
        g.text(x, y, t, 12, a, ACC, bold=True, bg=True)
    return g.out()


# ---------------------------------------------------------------- ER / EER
def er(title, ents, rels, subs=(), w=None, h=None):
    """ents: {id: (x, y, 名字, [属性], 类型)}  属性前缀：* 标识符（下划线）、~ 部分标识符；类型 ent / weak / assoc
    rels: (甲, 乙, 甲端, 乙端, 名字, [拐点], [关系属性])  端符号："1" 正好一个 "01" 零或一 "1m" 一或多 "0m" 零或多
    subs: (超类, x, y, "d"/"o", total, [子类], 判别属性文字, {子类: 取值})
    """
    size = {}
    for i, (x, y, name, at, kind) in ents.items():
        ww = max([tw(name, 13) + 26, 104] + [tw(a.lstrip("*~"), 12) + 20 for a in at])
        size[i] = (x, y, ww, 26 + len(at) * 17 + (8 if at else 0))
    W = w or max(a + c for a, b, c, d in size.values()) + 24
    H = h or max(b + d for a, b, c, d in size.values()) + 24
    g = SVG(W, H, title)
    g.text(W / 2, 20, title, 14, "middle", bold=True)

    def side(i, tx, ty):
        x, y, a, b = size[i]
        if x + 6 <= tx <= x + a - 6:
            return (tx, y, 0, -1) if ty < y + b / 2 else (tx, y + b, 0, 1)
        if y + 6 <= ty <= y + b - 6:
            return (x, ty, -1, 0) if tx < x + a / 2 else (x + a, ty, 1, 0)
        cy = y + b / 2
        return (x, cy, -1, 0) if tx < x else (x + a, cy, 1, 0)

    def mark(p, kind):
        x, y, dx, dy = p
        nx, ny = -dy, dx

        def bar(d):
            g.line(x + dx * d + nx * 7, y + dy * d + ny * 7, x + dx * d - nx * 7, y + dy * d - ny * 7, sw=1.5)
        if kind == "1":
            bar(8), bar(14)
        elif kind == "01":
            bar(8)
            g.circle(x + dx * 18, y + dy * 18, 5)
        else:
            for s in (-1, 1):
                g.line(x + dx * 14, y + dy * 14, x + nx * 8 * s, y + ny * 8 * s, sw=1.4)
            if kind == "1m":
                bar(18)
            else:
                g.circle(x + dx * 20, y + dy * 20, 5)

    for r in rels:
        a, b, ka, kb, name = r[:5]
        via = r[5] if len(r) > 5 and r[5] else []
        xa, ya, wa, ha = size[a]
        xb, yb, wb, hb = size[b]
        if via:
            pa, pb = side(a, *via[0]), side(b, *via[-1])
        else:
            lo, hi = max(xa, xb) + 8, min(xa + wa, xb + wb) - 8
            lo2, hi2 = max(ya, yb) + 8, min(ya + ha, yb + hb) - 8
            if lo2 <= hi2:
                m = (lo2 + hi2) / 2
                pa, pb = side(a, xb + wb / 2, m), side(b, xa + wa / 2, m)
            elif lo <= hi:
                m = (lo + hi) / 2
                pa, pb = side(a, m, yb + hb / 2), side(b, m, ya + ha / 2)
            else:
                pa, pb = side(a, xb + wb / 2, yb + hb / 2), side(b, xa + wa / 2, ya + ha / 2)
        pts = [pa[:2]] + list(via) + [pb[:2]]
        g.poly(pts)
        mark(pa, ka)
        mark(pb, kb)
        segs = [(abs(pts[k][0] - pts[k - 1][0]) + abs(pts[k][1] - pts[k - 1][1]), k) for k in range(1, len(pts))]
        k = max(segs)[1]
        (x1, y1), (x2, y2) = pts[k - 1], pts[k]
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        ra = r[6] if len(r) > 6 else None
        if abs(x2 - x1) >= abs(y2 - y1):
            g.text(mx, my - 7, name, 12, "middle", ACC, bold=True, bg=True)
            if ra:
                ww = max(tw(t, 12) for t in ra) + 16
                g.line(mx, my, mx, my + 16, dash="4 3")
                g.rect(mx - ww / 2, my + 16, ww, 17 * len(ra) + 6, "#fff")
                for j, t in enumerate(ra):
                    g.text(mx, my + 31 + 17 * j, t, 12, "middle")
        else:
            g.text(mx + 9, my + 4, name, 12, "start", ACC, bold=True, bg=True)
            if ra:
                ww = max(tw(t, 12) for t in ra) + 16
                xx = mx + tw(name, 12) + 34
                g.line(mx + tw(name, 12) + 14, my, xx, my, dash="4 3")
                g.rect(xx, my - 12, ww, 17 * len(ra) + 6, "#fff")
                for j, t in enumerate(ra):
                    g.text(xx + 8, my + 3 + 17 * j, t, 12)
    for sup, cx, cy, ch, total, kids, disc, vals in subs:
        x, y, a, b = size[sup]
        px = min(max(cx, x + 12), x + a - 12)
        for d in ((-3, 3) if total else (0,)):
            g.line(px + d, y + b, cx + d, cy - 11)
        g.text(cx + 16, cy - 16, disc, 12, color=SUB, bg=True)
        for k in kids:
            kx, ky, ka, kb = size[k]
            tx = kx + ka / 2
            ax, ay = cx + (tx - cx) * 0.12, cy + 11
            g.line(ax, ay, tx, ky)
            # 子集符号 U
            ux, uy = (ax + tx) / 2, (ay + ky) / 2
            g.add(f'<path d="M{ux-6:.1f},{uy+5:.1f} L{ux-6:.1f},{uy-2:.1f} A6,6 0 0 1 {ux+6:.1f},{uy-2:.1f} L{ux+6:.1f},{uy+5:.1f}" fill="none" stroke="{LINE}" stroke-width="1.3"/>')
            if k in vals:
                g.text(ux + (12 if tx >= cx else -12), uy + 6, vals[k], 12, "start" if tx >= cx else "end", ACC, bg=True)
        g.circle(cx, cy, 11)
        g.text(cx, cy + 5, ch, 13, "middle", bold=True)
    for i, (x, y, name, at, kind) in ents.items():
        _, _, ww, hh = size[i]
        r = 12 if kind == "assoc" else 0
        g.rect(x, y, ww, hh, "#fff", r=r)
        if kind == "weak":
            g.rect(x + 3, y + 3, ww - 6, hh - 6, "none", r=0)
        g.text(x + ww / 2, y + 18, name, 13, "middle", bold=True)
        if at:
            g.line(x, y + 26, x + ww, y + 26)
        for j, t in enumerate(at):
            g.text(x + 9, y + 42 + j * 17, t.lstrip("*~"), 12, ul=t[0] in "*~", bold=t[0] == "*")
    return g.out()


# ---------------------------------------------------------------- 用例图 / 方框流程
def uc(title, system, actors, cases, links, incl=(), w=640, h=None):
    """actors: {id: (x, y, 名字)}；cases: {id: (x, y, 名字)}；links: (参与者, 用例)；incl: (用例, 被包含的用例)"""
    H = h or max(y for x, y, n in cases.values()) + 60
    g = SVG(w, H, title)
    g.text(w / 2, 20, title, 14, "middle", bold=True)
    xs = [x for x, y, n in cases.values()]
    rx = {i: max(62, tw(n, 12.5) / 2 + 16) for i, (x, y, n) in cases.items()}
    x0 = min(cases[i][0] - rx[i] for i in cases) - 24
    x1 = max(cases[i][0] + rx[i] for i in cases) + 24
    g.rect(x0, 34, x1 - x0, H - 48, "#fbfdfe")
    g.text((x0 + x1) / 2, 52, system, 13, "middle", bold=True)
    for a, c in links:
        ax, ay, _ = actors[a]
        cx, cy, _ = cases[c]
        s = -1 if ax < cx else 1
        g.line(ax + (14 if ax < cx else -14), ay + 18, cx + s * rx[c], cy)
    for a, b in incl:
        xa, ya, _ = cases[a]
        xb, yb, _ = cases[b]
        if abs(xa - xb) > rx[a] + rx[b] + 20:
            s = 1 if xb > xa else -1
            p, q = (xa + s * rx[a], ya), (xb - s * rx[b], yb)
        else:
            s = 1 if yb > ya else -1
            p, q = (xa, ya + s * 19), (xb, yb - s * 19)
        g.line(p[0], p[1], q[0], q[1], dash="6 4", end="open")
        g.text((p[0] + q[0]) / 2 + 4, (p[1] + q[1]) / 2 - 5, "«includes»", 11, "middle", SUB, bg=True)
    for i, (x, y, n) in cases.items():
        g.add(f'<ellipse cx="{x}" cy="{y}" rx="{rx[i]:.1f}" ry="19" fill="#fff" stroke="{LINE}" stroke-width="1.3"/>')
        g.text(x, y + 4, n, 12.5, "middle")
    for i, (x, y, n) in actors.items():
        g.circle(x, y, 7)
        g.line(x, y + 7, x, y + 24)
        g.line(x - 11, y + 13, x + 11, y + 13)
        g.line(x, y + 24, x - 9, y + 36)
        g.line(x, y + 24, x + 9, y + 36)
        g.text(x, y + 52, n, 12, "middle", bold=True)
    return g.out()


def flow(title, boxes, arrows, w, h):
    """boxes: {id: (x, y, w, h, 文字(可用\\n换行), 颜色)}；arrows: (从, 到, 文字, 虚线?)"""
    g = SVG(w, h, title)
    g.text(w / 2, 20, title, 14, "middle", bold=True)
    for e in arrows:
        a, b, t = e[:3]
        dash = "6 4" if len(e) > 3 and e[3] else None
        xa, ya, wa, ha = boxes[a][:4]
        xb, yb, wb, hb = boxes[b][:4]
        ca, cb = (xa + wa / 2, ya + ha / 2), (xb + wb / 2, yb + hb / 2)
        if xa + wa <= xb or xb + wb <= xa:
            s = 1 if xb > xa else -1
            y = ca[1] if yb <= ca[1] <= yb + hb else (cb[1] if ya <= cb[1] <= ya + ha else None)
            p = (xa + (wa if s > 0 else 0), y if y is not None else ca[1])
            q = (xb + (0 if s > 0 else wb), y if y is not None else cb[1])
        else:
            s = 1 if yb > ya else -1
            x = (max(xa, xb) + min(xa + wa, xb + wb)) / 2
            p, q = (x, ya + (ha if s > 0 else 0)), (x, yb + (0 if s > 0 else hb))
        g.line(*p, *q, end="arr", dash=dash)
        if t:
            if abs(p[0] - q[0]) < 2:
                g.text(p[0] + 7, (p[1] + q[1]) / 2 + 4, t, 12, "start", ACC, bg=True)
            else:
                g.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2 - 6, t, 12, "middle", ACC, bg=True)
    for i, b in boxes.items():
        x, y, bw, bh, t = b[:5]
        g.rect(x, y, bw, bh, b[5] if len(b) > 5 else "#fff", r=7)
        ls = t.split("\n")
        y0 = y + bh / 2 - (len(ls) - 1) * 8.5 + 4.5
        for k, s in enumerate(ls):
            g.text(x + bw / 2, y0 + k * 17, s, 12.5, "middle", bold=(k == 0 and len(ls) > 1))
    return g.out()
