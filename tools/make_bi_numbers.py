#!/usr/bin/env python3
"""IS5740 商业智能：题目里的“软件输出”都从这里来。

数据是随机造的（固定种子），表里的数字是真的拿这些数据算出来的，不是手写的。
需要 numpy、pandas、scikit-learn、statsmodels。运行后把结果印在屏幕上，写题时照抄。
"""
import warnings

import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.cluster import KMeans
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

warnings.filterwarnings("ignore")
sig = lambda p: "<.0001" if p < .0001 else f"{p:.4f}"


def clusters(title, groups, cols, n, seed, dec):
    r = np.random.default_rng(seed)
    X = np.vstack([np.column_stack([r.normal(m, s, int(n * w)) for m, s in g]) for w, g in groups])
    X = np.clip(X, 0, None)
    lab = KMeans(len(groups), n_init=20, random_state=0).fit_predict(StandardScaler().fit_transform(X))
    d = pd.DataFrame(X, columns=cols)
    t = d.groupby(lab).mean()
    t.insert(0, "Percent", pd.Series(lab).value_counts(normalize=True) * 100)
    t.loc["Overall"] = [100, *d.mean()]
    print(f"\n## {title}（n = {len(d)}）")
    print("| Cluster | Percent | " + " | ".join(cols) + " |\n|" + "---|" * (len(cols) + 2))
    for k, (i, row) in enumerate(t.iterrows(), 1):
        print(f"| {i if i == 'Overall' else k} | {row.iloc[0]:.1f}% | " + " | ".join(f"{v:.{p}f}" for v, p in zip(row.iloc[1:], dec)) + " |")


def ols(title, d, y):
    m = sm.OLS(d[y], sm.add_constant(d.drop(columns=[y]))).fit()
    print(f"\n## {title}（n = {len(d)}）\nF Value {m.fvalue:.2f}  Pr > F {sig(m.f_pvalue)}  R-Square {m.rsquared:.4f}  Adj R-Sq {m.rsquared_adj:.4f}")
    print("| Variable | Estimate | Std Error | t Value | Pr > \\|t\\| |\n|---|---|---|---|---|")
    for k in m.params.index:
        print(f"| {'Intercept' if k == 'const' else k} | {m.params[k]:.4g} | {m.bse[k]:.4g} | {m.tvalues[k]:.2f} | {sig(m.pvalues[k])} |")


def logit(title, d, y, cats):
    X = d.drop(columns=[y])
    m = sm.Logit(d[y], sm.add_constant(X)).fit(disp=0)
    print(f"\n## {title}（n = {len(d)}，事件率 {d[y].mean():.1%}）\nLikelihood Ratio Chi-Square {m.llr:.1f}  DF {int(m.df_model)}  Pr > ChiSq {sig(m.llr_pvalue)}")
    print("| Parameter | Estimate | Wald | Pr > ChiSq | Odds Ratio |\n|---|---|---|---|---|")
    for k in m.params.index:
        print(f"| {'Intercept' if k == 'const' else k} | {m.params[k]:.4f} | {m.tvalues[k] ** 2:.2f} | {sig(m.pvalues[k])} | {'' if k == 'const' else f'{np.exp(m.params[k]):.3f}'} |")
    for name, cs in cats.items():
        b, V = m.params[cs].values, m.cov_params().loc[cs, cs].values
        from scipy.stats import chi2
        w = b @ np.linalg.inv(V) @ b
        print(f"Type 3 {name}: DF {len(cs)}  Wald {w:.1f}  Pr {sig(chi2.sf(w, len(cs)))}")


def models(title, d, y, seed, sizes, leaf=10):
    X, t = d.drop(columns=[y]), d[y]
    a, b, p, q = train_test_split(X, t, test_size=.5, random_state=seed, stratify=t)
    err = lambda m, A=a, B=b: (1 - m.score(A, p), 1 - m.score(B, q))
    ase = lambda m, B=b: ((m.predict_proba(B)[:, 1] - q) ** 2).mean()
    print(f"\n## {title}：剪枝表\n| Leaves | Train misc. | Valid misc. |\n|---|---|---|")
    for k in sizes:
        m = DecisionTreeClassifier(max_leaf_nodes=k, min_samples_leaf=leaf, random_state=0).fit(a, p)
        e = err(m)
        print(f"| {k} | {e[0]:.4f} | {e[1]:.4f} |")
    sc = StandardScaler().fit(a)
    A, B = sc.transform(a), sc.transform(b)
    print("| Model | Train misc. | Valid misc. | Valid ASE |\n|---|---|---|---|")
    best = min(sizes, key=lambda k: (err(DecisionTreeClassifier(max_leaf_nodes=k, min_samples_leaf=leaf, random_state=0).fit(a, p))[1], k)) if sizes else 8
    for n, m, s in [("Logistic Regression", LogisticRegression(max_iter=5000), 1), (f"Decision Tree ({best} leaves)", DecisionTreeClassifier(max_leaf_nodes=max(best, 2), min_samples_leaf=leaf, random_state=0), 0),
                    ("Random Forest", RandomForestClassifier(300, min_samples_leaf=6, random_state=0), 0), ("Gradient Boosting", GradientBoostingClassifier(n_estimators=300, max_depth=4, random_state=0), 0),
                    ("Neural Network", MLPClassifier((5,), alpha=1, max_iter=2000, random_state=1), 1)]:
        P, Q = (A, B) if s else (a, b)
        m.fit(P, p)
        e = err(m, P, Q)
        print(f"| {n} | {e[0]:.4f} | {e[1]:.4f} | {ase(m, Q):.4f} |")
    lr = LogisticRegression(max_iter=5000).fit(A, p)
    for c in (.5, .3):
        z = lr.predict_proba(B)[:, 1] >= c
        print(f"cut-off {c}: TP {(z & (q == 1)).sum()} FN {(~z & (q == 1)).sum()} FP {(z & (q == 0)).sum()} TN {(~z & (q == 0)).sum()}")
    m = DecisionTreeClassifier(max_leaf_nodes=5, min_samples_leaf=40, random_state=0).fit(a, p)
    from sklearn.tree import export_text
    print(export_text(m, feature_names=list(X.columns), show_weights=True))


def nn(title, d, y, seed, epochs=30, hidden=(40, 40), lr=.02):
    X, t = d.drop(columns=[y]), d[y]
    a, b, p, q = train_test_split(X, t, test_size=.5, random_state=seed, stratify=t)
    sc = StandardScaler().fit(a)
    a, b = sc.transform(a), sc.transform(b)
    m = MLPClassifier(hidden, learning_rate_init=lr, random_state=seed)
    print(f"\n## {title}：训练轮数\n| Iteration | Train misc. | Valid misc. |\n|---|---|---|")
    for i in range(1, epochs + 1):
        m.partial_fit(a, p, classes=[0, 1])
        if i in (1, 2, 3, 5, 8, 12, 20, 30):
            print(f"| {i} | {1 - m.score(a, p):.3f} | {1 - m.score(b, q):.3f} |")


# ---------------- 讲解用：CoffeeGo 咖啡 App、LearnUp 网课
clusters("讲解 CoffeeGo 用户分群", [(.45, [(4, 1.5), (42, 8), (.72, .1)]), (.35, [(14, 3), (31, 6), (.85, .07)]), (.20, [(5, 2), (96, 14), (.25, .1)])], ["VisitsPerMonth", "SpendPerVisit", "MobileShare"], 1200, 57401, [1, 1, 2])
r = np.random.default_rng(57402)
n = 180
d = pd.DataFrame({"Seats": r.integers(12, 91, n), "AdSpend": r.gamma(3, 2, n).round(1), "Rating": np.clip(r.normal(4, .35, n), 2.8, 5).round(1), "Delivery": r.integers(0, 2, n), "WalkMinutes": r.integers(1, 21, n)})
d["Sales"] = 40 + 2.1 * d.Seats + 5.4 * d.AdSpend + 9 * d.Rating + 38 * d.Delivery - 2.6 * d.WalkMinutes + r.normal(0, 34, n)
ols("讲解 餐厅月销售额（千元）", d, "Sales")


def course(seed, n):
    r = np.random.default_rng(seed)
    d = pd.DataFrame({"FirstWeekHours": r.gamma(2.2, 1.6, n).round(1), "Age": np.clip(r.normal(31, 8, n), 16, 65).round(), "Reminders": r.integers(0, 8, n), "Paid": (r.random(n) < .45).astype(int)})
    pl = r.choice(3, n, p=[.5, .35, .15])
    d["PlanYearly"], d["PlanTeam"] = (pl == 1).astype(int), (pl == 2).astype(int)
    z = -2.7 + .36 * d.FirstWeekHours + .004 * d.Age + .10 * d.Reminders + .62 * d.Paid + .70 * d.PlanYearly + 1.15 * d.PlanTeam
    d["Finish"] = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)
    return d


d = course(57403, 2400)
logit("讲解 LearnUp 学完课程", d, "Finish", {"Plan": ["PlanYearly", "PlanTeam"]})
models("讲解 LearnUp", d, "Finish", 1, [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20])
nn("讲解 LearnUp", d, "Finish", 3)

r = np.random.default_rng(57404)
n = 1600
d = pd.DataFrame({"FreeTicket": (r.random(n) < .4).astype(int), "DaysAhead": r.integers(1, 41, n), "DistanceKm": r.gamma(2, 6, n).round(1), "Age": np.clip(r.normal(36, 13, n), 15, 80).round(), "PastVisits": r.poisson(2, n), "GroupSize": r.integers(1, 7, n)})
p = np.where(d.FreeTicket == 1, np.where(d.DaysAhead > 14, .72, .30), np.where(d.DistanceKm > 20, .34, .06))
d["NoShow"] = (r.random(n) < p).astype(int)
models("讲解 剧院爽约", d, "NoShow", 1, [2, 3, 4, 5, 6, 8, 10, 15, 25, 40], 4)

# ---------------- 模考 1：HotelHop 订房网站
clusters("模考 1 HotelHop 客人分群", [(.3, [(2, .8), (6.5, 1.5), (720, 120), (58, 12)]), (.36, [(9, 2), (1.6, .5), (980, 150), (6, 3)]), (.34, [(2.5, 1), (2.1, .6), (430, 90), (24, 8)])], ["StaysPerYear", "NightsPerStay", "PricePerNight", "DaysBookedAhead"], 2000, 57411, [1, 1, 0, 1])
r = np.random.default_rng(57412)
n = 400
d = pd.DataFrame({"StaysPerYear": r.poisson(4, n) + 1, "Age": np.clip(r.normal(40, 11, n), 18, 75).round(), "Member": (r.random(n) < .4).astype(int), "AppUser": (r.random(n) < .55).astype(int), "ReviewScore": np.clip(r.normal(4.1, .5, n), 1, 5).round(1), "DistanceFromHome": r.gamma(2, 400, n).round()})
d["AnnualSpend"] = 900 + 1150 * d.StaysPerYear + 6 * d.Age + 1480 * d.Member + 160 * d.AppUser + 540 * d.ReviewScore + .42 * d.DistanceFromHome + r.normal(0, 1900, n)
ols("模考 1 年消费", d, "AnnualSpend")
r = np.random.default_rng(57413)
n = 4000
d = pd.DataFrame({"LeadDays": r.gamma(1.6, 28, n).round(), "Nights": r.poisson(1.8, n) + 1, "PastCancels": r.poisson(.35, n), "SpecialRequests": r.poisson(.7, n)})
pay = r.choice(3, n, p=[.5, .3, .2])
d["PayOnline"], d["PayDeposit"] = (pay == 1).astype(int), (pay == 2).astype(int)
d["Returning"] = (r.random(n) < .3).astype(int)
z = -1.35 + .013 * d.LeadDays + .015 * d.Nights + .85 * d.PastCancels - .42 * d.SpecialRequests - .75 * d.PayOnline - 1.6 * d.PayDeposit - .5 * d.Returning
d["Cancel"] = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)
logit("模考 1 取消订单", d, "Cancel", {"Payment": ["PayOnline", "PayDeposit"]})
models("模考 1", d, "Cancel", 2, [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30])
nn("模考 1", d, "Cancel", 5)

# ---------------- 模考 2：FreshBox 半成品餐盒
clusters("模考 2 FreshBox 客人分群", [(.28, [(3.6, .5), (4.2, .8), (.15, .08), (34, 5)]), (.42, [(1.4, .4), (1.8, .5), (.55, .12), (29, 5)]), (.30, [(2.2, .5), (2.1, .5), (.08, .05), (57, 7)])], ["BoxesPerMonth", "PeoplePerBox", "PromoShare", "Age"], 1500, 57421, [1, 1, 2, 1])
r = np.random.default_rng(57422)
n = 320
d = pd.DataFrame({"HouseholdSize": r.integers(1, 6, n), "Income": np.clip(r.normal(38, 12, n), 12, 90).round(1), "RecipesTried": r.poisson(9, n), "Vegetarian": (r.random(n) < .25).astype(int), "LateDeliveries": r.poisson(1.2, n), "CookingYears": r.integers(0, 31, n)})
d["MonthlySpend"] = 120 + 165 * d.HouseholdSize + 5.2 * d.Income + 17 * d.RecipesTried - 12 * d.Vegetarian - 48 * d.LateDeliveries + .6 * d.CookingYears + r.normal(0, 170, n)
ols("模考 2 月消费", d, "MonthlySpend")
r = np.random.default_rng(57423)
n = 3600
d = pd.DataFrame({"MonthsActive": r.integers(1, 37, n), "SkippedWeeks": r.poisson(1.5, n), "AppRating": r.integers(1, 6, n), "Referred": (r.random(n) < .3).astype(int), "SupportCalls": r.poisson(.8, n)})
ch = r.choice(3, n, p=[.45, .35, .2])
d["ChannelSocial"], d["ChannelTV"] = (ch == 1).astype(int), (ch == 2).astype(int)
z = .1 - .045 * d.MonthsActive + .42 * d.SkippedWeeks - .22 * d.AppRating - .55 * d.Referred + .30 * d.SupportCalls + .45 * d.ChannelSocial + .02 * d.ChannelTV - .3
d["Leave"] = (r.random(n) < 1 / (1 + np.exp(-z))).astype(int)
logit("模考 2 退订", d, "Leave", {"Channel": ["ChannelSocial", "ChannelTV"]})
models("模考 2", d, "Leave", 4, [2, 3, 4, 5, 6, 7, 8, 10, 12, 15, 20, 30])
nn("模考 2", d, "Leave", 7)
