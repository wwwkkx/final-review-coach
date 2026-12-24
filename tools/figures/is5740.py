from lib import SVG, flow, ACC, WARN, LINE, SUB, INK, HEAD

COURSE = "is5740-bi"
FIGS = {}
BLUE, GREEN, YEL = "#e8f1ff", "#e6f4ee", "#fff4d6"

FIGS["map"] = flow("先问两句话，就知道用哪种方法", {
    "q1": (20, 130, 150, 50, "有没有要猜的结果？\n(target)", BLUE),
    "q2": (250, 70, 160, 50, "结果是数字\n还是“是 / 否”？", BLUE), "q3": (250, 210, 160, 50, "分群，还是\n找一起买的东西？", BLUE),
    "a": (510, 40, 190, 40, "数字 → 线性回归", GREEN), "b": (510, 98, 240, 52, "是 / 否 → 逻辑回归、决策树\n集成、神经网络", GREEN),
    "c": (510, 180, 190, 40, "分群 → 聚类", GREEN), "d": (510, 245, 190, 40, "一起买 → 关联规则", GREEN)},
    [("q1", "q2", "有"), ("q1", "q3", "没有"), ("q2", "a", ""), ("q2", "b", ""), ("q3", "c", ""), ("q3", "d", "")], 780, 310)


def minis():
    g = SVG(780, 330, "想看什么，用哪种图")
    g.text(390, 20, "想看什么，用哪种图", 14, "middle", bold=True)
    names = [("柱状图 bar", "几类比大小"), ("折线图 line", "随时间变化"), ("饼图 pie", "各占百分之几"), ("直方图 histogram", "一列数字怎么分布"), ("箱线图 box plot", "几组的中位数和离群值"), ("散点图 scatter", "两列数字的关系")]
    for k, (a, b) in enumerate(names):
        x, y = 30 + (k % 3) * 250, 40 + (k // 3) * 145
        g.rect(x, y, 220, 90, "#fbfdfe", "#c9d3da")
        bx, by = x + 20, y + 80
        if k == 0:
            for i, h in enumerate([38, 60, 25, 48]):
                g.rect(bx + 12 + i * 44, by - h, 28, h, "#7fb7be", ACC)
        elif k == 1:
            g.poly([(bx, by - 15), (bx + 36, by - 28), (bx + 72, by - 22), (bx + 108, by - 45), (bx + 144, by - 40), (bx + 180, by - 62)], ACC, 2.2)
        elif k == 2:
            g.circle(x + 110, y + 45, 36, "#7fb7be", ACC)
            g.line(x + 110, y + 45, x + 110, y + 9, ACC); g.line(x + 110, y + 45, x + 142, y + 62, ACC); g.line(x + 110, y + 45, x + 78, y + 62, ACC)
        elif k == 3:
            for i, h in enumerate([8, 22, 46, 62, 50, 28, 14, 6]):
                g.rect(bx + 10 + i * 20, by - h, 20, h, "#7fb7be", ACC)
        elif k == 4:
            for i, (a1, a2, m, a3, a4) in enumerate([(66, 52, 40, 30, 16), (60, 40, 30, 22, 8)]):
                cx = bx + 55 + i * 75
                g.line(cx, by - a1, cx, by - a4); g.rect(cx - 18, by - a2, 36, a2 - a3, "#7fb7be", ACC); g.line(cx - 18, by - m, cx + 18, by - m, INK, 2)
            g.circle(bx + 55, by - 4, 3, "#fff", WARN)
        else:
            for i in range(14):
                g.circle(bx + 8 + i * 12.5, by - 8 - i * 3.8 - [0, 7, -4, 10, 2, -5, 8, -2, 6, -6, 9, 0, 5, -3][i], 3, "#7fb7be", ACC)
        g.text(x + 110, y + 108, a, 13, "middle", bold=True)
        g.text(x + 110, y + 125, b, 12, "middle", SUB)
    return g.out()


FIGS["charts"] = minis()


def box():
    g = SVG(760, 170, "箱线图每一段是什么")
    g.text(380, 20, "箱线图每一段是什么", 14, "middle", bold=True)
    y = 85
    X = lambda v: 60 + v * 6.4
    g.line(X(8), y, X(30), y); g.line(X(50), y, X(76), y); g.line(X(8), y - 12, X(8), y + 12); g.line(X(76), y - 12, X(76), y + 12)
    g.rect(X(30), y - 24, X(50) - X(30), 48, "#d7ebed", ACC); g.line(X(38), y - 24, X(38), y + 24, INK, 2.4)
    for v in (92, 98):
        g.circle(X(v), y, 4, "#fff", WARN, 1.8)
    for v, t in ((8, "最小"), (30, "Q1"), (38, "中位数"), (50, "Q3"), (76, "上限以内的最大"), (95, "离群值")):
        g.text(X(v), y + 48, t, 12, "middle", WARN if v == 95 else INK)
    g.text(X(40), y - 34, "中间一半的人，宽度 = IQR = Q3 − Q1", 12, "middle", ACC)
    g.text(380, 158, "上限 = Q3 + 1.5 × IQR，下限 = Q1 − 1.5 × IQR，超出去的单独画成点", 12, "middle", SUB)
    return g.out()


FIGS["box"] = box()


def skew():
    from math import exp, log
    g = SVG(760, 220, "偏度：尾巴往哪边拖")
    g.text(380, 20, "偏度：尾巴往哪边拖，平均数就被拉向哪边", 14, "middle", bold=True)
    for k, (t, f, md, mn) in enumerate([("对称：偏度约等于 0", lambda u: exp(-((u - .5) / .16) ** 2 / 2), .5, .5), ("右偏：偏度大于 0", lambda u: exp(-(log(u / .24 + 1e-9)) ** 2 / .55) if u > 0 else 0, .30, .40)]):
        x0, y0 = 40 + k * 370, 165
        pts = [(x0 + i * 3.1, y0 - 115 * f(i / 100)) for i in range(101)]
        g.poly(pts, ACC, 2)
        g.line(x0, y0, x0 + 310, y0)
        for v, n, c, dy in ((md, "中位数", INK, 18), (mn, "平均数", WARN, 34)):
            g.line(x0 + v * 310, y0, x0 + v * 310, y0 - 118, c, 1.2, "4 3")
            g.text(x0 + v * 310, y0 + dy, n, 12, "middle", c)
        g.text(x0 + 240, 62, t, 13, "middle", bold=True)
    return g.out()


FIGS["skew"] = skew()


def kmeans():
    import random
    rnd = random.Random(4)
    A = [(rnd.gauss(45, 9), rnd.gauss(45, 9)) for _ in range(9)] + [(rnd.gauss(120, 9), rnd.gauss(95, 10)) for _ in range(9)]
    g = SVG(800, 200, "K-means 四步")
    g.text(400, 20, "K-means：放中心 → 找最近 → 移到平均 → 再来一次，直到不动", 14, "middle", bold=True)
    C = [[(60, 105), (95, 35)], [(60, 105), (95, 35)], None, None]
    near = lambda p, c: min(range(2), key=lambda i: (p[0] - c[i][0]) ** 2 + (p[1] - c[i][1]) ** 2)
    lab = [near(p, C[0]) for p in A]
    mean = lambda L: [(sum(p[0] for p, l in zip(A, L) if l == i) / max(1, L.count(i)), sum(p[1] for p, l in zip(A, L) if l == i) / max(1, L.count(i))) for i in range(2)]
    c2 = mean(lab)
    cur, L = c2, lab
    for _ in range(9):
        L = [near(p, cur) for p in A]; cur = mean(L)
    pan = [("1 随便放 2 个中心", C[0], None), ("2 每人归最近的中心", C[0], lab), ("3 中心移到自己人的平均", c2, lab), ("4 重复到不再变", cur, L)]
    for k, (t, c, l) in enumerate(pan):
        x0, y0 = 20 + k * 195, 38
        g.rect(x0, y0, 178, 128, "#fbfdfe", "#c9d3da")
        for j, p in enumerate(A):
            g.circle(x0 + 8 + p[0], y0 + p[1], 4, "#dfe6ea" if l is None else ("#8ec7f0" if l[j] == 0 else "#f3c27a"), LINE, .8)
        for i, q in enumerate(c):
            cc = "#0b5fa5" if i == 0 else "#b3601f"
            for dx in (6, -6):
                g.line(x0 + 8 + q[0] - dx, y0 + q[1] - 6, x0 + 8 + q[0] + dx, y0 + q[1] + 6, cc, 3)
        g.text(x0 + 89, y0 + 148, t, 12, "middle")
    return g.out()


FIGS["kmeans"] = kmeans()


def curve(title, xs, series, xl, yl, note=None, w=620, h=300, mark=None, lo=0, hi=None):
    g = SVG(w, h, title)
    g.text(w / 2, 20, title, 14, "middle", bold=True)
    x0, x1, y0, y1 = 70, w - 130, h - 55, 45
    hi = hi or max(max(s[1]) for s in series) * 1.08
    X = lambda i: x0 + (x1 - x0) * i / (len(xs) - 1)
    Y = lambda v: y0 - (y0 - y1) * (v - lo) / (hi - lo)
    g.line(x0, y0, x1, y0); g.line(x0, y0, x0, y1)
    for i, x in enumerate(xs):
        g.text(X(i), y0 + 17, x, 11.5, "middle", SUB)
    for k in range(5):
        v = lo + (hi - lo) * k / 4
        g.text(x0 - 8, Y(v) + 4, f"{v:.2f}", 11, "end", SUB); g.line(x0, Y(v), x1, Y(v), "#e6ebee", 1)
    for n, v, c, d in series:
        g.poly([(X(i), Y(q)) for i, q in enumerate(v)], c, 2.2, d)
        for i, q in enumerate(v):
            g.circle(X(i), Y(q), 3, c, c)
        g.text(x1 + 8, Y(v[-1]) + 4, n, 12, "start", c, bold=True)
    if mark is not None:
        g.line(X(mark), y0, X(mark), y1, WARN, 1.3, "5 4"); g.text(X(mark) + 6, y1 + 8, note, 12, "start", WARN, bold=True, bg=True)
    g.text((x0 + x1) / 2, h - 14, xl, 12, "middle"); g.text(x0 - 40, y1 - 12, yl, 12, "start")
    return g.out()


FIGS["prune"] = curve("剧院爽约：叶子越多，训练错误越低；验证错误先降后升", [2, 3, 4, 5, 6, 8, 10, 15, 25, 40],
    [("训练 train", [.2250, .1613, .1613, .1613, .1562, .1562, .1500, .1400, .1300, .1225], ACC, None), ("验证 valid", [.2750, .2175, .2175, .2175, .2075, .2075, .2137, .2100, .2175, .2325], WARN, None)], "叶子数 leaves", "误分率", "6 片：验证最低", mark=4, lo=.1, hi=.3)
FIGS["iter"] = curve("网课 LearnUp：训练轮数", [1, 2, 3, 5, 8, 12, 20, 30],
    [("训练 train", [.333, .320, .314, .310, .297, .287, .268, .250], ACC, None), ("验证 valid", [.344, .329, .328, .322, .328, .328, .328, .358], WARN, None)], "轮数 iterations", "误分率", "第 5 轮：验证最低", mark=3, lo=.2, hi=.4)


def tree():
    g = SVG(860, 360, "剧院爽约的决策树")
    g.text(430, 20, "剧院爽约的决策树：从上往下问，走到叶子就是答案", 14, "middle", bold=True)

    def nd(x, y, t, leaf=None, w=170):
        h = 54
        g.rect(x - w / 2, y, w, h, {"1": "#fde8e4", "0": GREEN, None: BLUE}[leaf], r=8 if leaf is None else 0)
        for i, s in enumerate(t):
            g.text(x, y + 22 + i * 18, s, 12.5, "middle", bold=(i == 0))
        return x, y, h

    def ed(a, b, t):
        g.line(a[0], a[1] + a[2], b[0], b[1], end="arr")
        g.text((a[0] + b[0]) / 2, (a[1] + a[2] + b[1]) / 2 + 2, t, 12, "middle", ACC, bg=True)
    r = nd(430, 38, ["全部 800 人", "爽约 30.6%"])
    a = nd(210, 145, ["467 人", "爽约 9.9%"]); b = nd(650, 145, ["333 人", "爽约 59.8%"])
    ed(r, a, "买票的（FreeTicket = 0）"); ed(r, b, "送票的（FreeTicket = 1）")
    c = nd(110, 262, ["叶子 1：400 人", "爽约 5.0% → 会来"], "0", 180); d = nd(310, 262, ["叶子 2：67 人", "爽约 38.8% → 会来"], "0", 180)
    e = nd(550, 262, ["叶子 3：123 人", "爽约 29.3% → 会来"], "0", 180); f = nd(750, 262, ["叶子 4：210 人", "爽约 77.6% → 不来"], "1", 180)
    ed(a, c, "≤ 20 公里"); ed(a, d, "> 20 公里"); ed(b, e, "提前 ≤ 16 天"); ed(b, f, "提前 > 16 天")
    g.text(430, 345, "叶子里爽约的超过一半，就猜“不来”；没超过一半，就猜“会来”", 12, "middle", SUB)
    return g.out()


FIGS["tree"] = tree()


def net():
    g = SVG(700, 260, "3-2-1 的神经网络")
    g.text(350, 20, "3 个输入、2 个隐藏神经元、1 个输出：一共 11 个权重和偏置", 14, "middle", bold=True)
    L = [(110, [70, 130, 190], ["第一周时数", "年龄", "提醒次数"], BLUE), (360, [95, 165], ["H1", "H2"], GREEN), (590, [130], ["学完的概率"], YEL)]
    for (xa, ya, _, _), (xb, yb, _, _) in zip(L, L[1:]):
        for p in ya:
            for q in yb:
                g.line(xa + (44 if xa == 110 else 22), p, xb - (48 if xb == 590 else 22), q, "#9aa8b1", 1.1, end="arr")
    for x, ys, ns, c in L:
        for y, n in zip(ys, ns):
            g.rect(x - (44 if c != GREEN else 22), y - 16, 88 if c != GREEN else 44, 32, c, r=15)
            g.text(x, y + 4, n, 12, "middle", bold=True)
    for x, t in ((110, "输入层 input"), (360, "隐藏层 hidden"), (590, "输出层 output")):
        g.text(x, 236, t, 12.5, "middle", SUB)
    g.text(350, 254, "连线 3×2 + 2×1 = 8 个权重，加上 H1、H2、输出各 1 个偏置 = 11", 12, "middle", ACC)
    return g.out()


FIGS["net"] = net()
FIGS["ens"] = flow("两种集成：一起投票，或者一个接一个补错", {
    "d": (20, 60, 90, 44, "训练资料", HEAD), "s1": (160, 40, 110, 30, "抽样 1 → 树 1", GREEN), "s2": (160, 78, 110, 30, "抽样 2 → 树 2", GREEN), "s3": (160, 116, 110, 30, "抽样 3 → 树 3", GREEN), "v": (330, 72, 130, 40, "投票，多数赢", YEL),
    "e": (20, 200, 90, 44, "训练资料", HEAD), "b1": (150, 200, 100, 44, "树 1\n有些猜错", BLUE), "b2": (310, 200, 120, 44, "树 2\n专心补树 1 的错", BLUE), "b3": (490, 200, 120, 44, "树 3\n再补剩下的错", BLUE), "w": (670, 200, 90, 44, "加起来", YEL)},
    [("d", "s1", ""), ("d", "s2", ""), ("d", "s3", ""), ("s1", "v", ""), ("s2", "v", ""), ("s3", "v", ""), ("e", "b1", ""), ("b1", "b2", ""), ("b2", "b3", ""), ("b3", "w", "")], 790, 265)


def roc():
    g = SVG(420, 330, "ROC 曲线")
    g.text(210, 20, "ROC：越贴近左上角越好", 14, "middle", bold=True)
    X, Y = lambda v: 70 + v * 280, lambda v: 275 - v * 230
    g.line(X(0), Y(0), X(1), Y(0)); g.line(X(0), Y(0), X(0), Y(1)); g.line(X(0), Y(0), X(1), Y(1), SUB, 1.2, "5 4")
    g.poly([(X(a), Y(b)) for a, b in [(0, 0), (.03, .3), (.08, .55), (.16, .73), (.3, .86), (.5, .94), (1, 1)]], ACC, 2.4)
    g.poly([(X(a), Y(b)) for a, b in [(0, 0), (.08, .25), (.2, .46), (.38, .65), (.6, .82), (1, 1)]], WARN, 2.4)
    g.text(X(.33), Y(.8), "模型 A（好）", 12, "start", ACC, bold=True); g.text(X(.42), Y(.58), "模型 B", 12, "start", WARN, bold=True); g.text(X(.62), Y(.5), "乱猜", 12, "start", SUB)
    g.text(210, 305, "1 − specificity：没事的人里，误报几成", 12, "middle"); g.text(60, 38, "sensitivity：真的有事的人里，抓到几成", 12, "start")
    return g.out()


FIGS["roc"] = roc()
