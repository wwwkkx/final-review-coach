#!/usr/bin/env python3
"""生成 courses/is5312-python/data/ 里的练习数据。全部是随机造的，不是真实记录。
需要 numpy、pandas。固定了随机种子，重复运行结果一样。
"""
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent.parent / "courses/is5312-python/data"
OUT.mkdir(parents=True, exist_ok=True)
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def grid(name, rows, first="Name"):
    with open(OUT / name, "w", encoding="utf-8", newline="\n") as f:
        f.write(",".join([first] + MONTHS) + "\n")
        for k, v in rows.items():
            f.write(k + "," + ",".join(map(str, v)) + "\n")


def save(df, name):
    df.to_csv(OUT / name, index=False, lineterminator="\n")


# 六个商场每月人流（千人）
grid("mall_visitors.txt", {
    "Harbour": [210, 230, 200, 190, 185, 220, 260, 270, 210, 225, 240, 310],
    "Garden": [120, 150, 118, 122, 130, 135, 150, 148, 126, 131, 140, 170],
    "Station": [300, 290, 305, 310, 315, 320, 330, 335, 318, 322, 340, 360],
    "Hilltop": [80, 95, 70, 60, 58, 50, 45, 44, 60, 75, 82, 96],
    "Lakeside": [150, 160, 155, 165, 180, 210, 250, 255, 200, 170, 160, 158],
    "Airport": [250, 260, 240, 245, 238, 262, 300, 298, 255, 258, 266, 330],
})

r = np.random.default_rng(531201)
n = 300
drinks = {"Latte": 38, "Mocha": 42, "Espresso": 28, "Green Tea": 26, "Lemon Tea": 24}
prod = r.choice(list(drinks), n, p=[.32, .2, .14, .16, .18])
branch = r.choice(["Central", "Mong Kok", "Sha Tin", "Wan Chai"], n, p=[.32, .3, .18, .2])
rating = np.clip(np.round(r.normal(3.9, .7, n), 1), 1, 5)
df = pd.DataFrame({"OrderID": np.arange(1001, 1001 + n), "Date": pd.to_datetime("2026-09-01") + pd.to_timedelta(np.sort(r.integers(0, 91, n)), unit="D"),
                   "Branch": branch, "Product": prod, "Quantity": r.choice([1, 2, 3, 4, 5], n, p=[.42, .3, .15, .08, .05]),
                   "UnitPrice": [drinks[p] for p in prod], "CustomerAge": np.clip(r.normal(33, 10, n).round(), 16, 70).astype(int), "Rating": rating})
df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
df.loc[r.choice(n, 24, replace=False), "Rating"] = np.nan
df.loc[r.choice(n, 6, replace=False), "CustomerAge"] = 999
save(df, "cafe_orders.csv")

n = 240
visits = np.clip(r.normal(9, 4.5, n).round(), 0, 25).astype(int)
plan = r.choice(["Basic", "Plus", "Premium"], n, p=[.5, .32, .18])
fee = np.array([{"Basic": 299, "Plus": 449, "Premium": 699}[p] for p in plan])
comp = r.poisson(1.0, n)
months = r.integers(1, 37, n)
z = 1.3 - .26 * visits + .75 * comp - .04 * months + .0012 * fee
cancel = r.random(n) < 1 / (1 + np.exp(-z))
df = pd.DataFrame({"MemberID": [f"G{i:03d}" for i in range(1, n + 1)], "Age": np.clip(r.normal(34, 9, n).round(), 18, 65), "Gender": r.choice(["Female", "Male"], n),
                   "Plan": plan, "VisitsPerMonth": visits, "Fee": fee, "Complaints": comp, "MonthsJoined": months, "Cancelled": np.where(cancel, "Yes", "No")})
df.loc[r.choice(n, 9, replace=False), "Age"] = np.nan
save(df, "gym_members.csv")

n = 200
size = np.clip(r.normal(480, 150, n).round(), 180, 1000).astype(int)
floor, age = r.integers(1, 41, n), r.integers(0, 46, n)
dist = r.choice(["Central", "Kowloon", "New Territories"], n, p=[.25, .4, .35])
rent = 4200 + size * 29 + floor * 55 - age * 95 + np.array([{"Central": 6500, "Kowloon": 2400, "New Territories": 0}[d] for d in dist]) + r.normal(0, 1300, n)
save(pd.DataFrame({"FlatID": np.arange(1, n + 1), "SizeSqft": size, "Floor": floor, "BuildingAge": age, "District": dist, "Rent": (rent / 100).round().astype(int) * 100}), "flat_rent.csv")

# 模考 1
grid("mock1_reservoir.txt", {
    "Pine": [62, 60, 58, 61, 70, 82, 90, 95, 93, 85, 76, 68],
    "Cedar": [40, 38, 36, 41, 52, 66, 75, 80, 78, 60, 50, 44],
    "Maple": [84, 83, 82, 82, 80, 78, 80, 80, 82, 76, 73, 70],
    "Willow": [60, 55, 50, 45, 42, 48, 52, 50, 54, 50, 47, 47],
    "Birch": [30, 28, 25, 29, 40, 58, 72, 79, 70, 52, 41, 34],
}, "Reservoir")
r = np.random.default_rng(531211)
n = 360
topic = r.choice(["Tech", "History", "Comedy", "News", "Health"], n, p=[.3, .16, .24, .18, .12])
df = pd.DataFrame({"EpisodeID": np.arange(1, n + 1), "Topic": topic, "Country": r.choice(["Korea", "Japan", "Brazil", "France", "Canada", "India"], n, p=[.23, .2, .17, .15, .13, .12]),
                   "Minutes": np.clip(r.normal(38, 14, n).round(), 6, 95).astype(int), "Plays": np.round(np.exp(r.normal(8.1, .8, n))).astype(int),
                   "Rating": np.clip(np.round(r.normal(4.0, .5, n), 1), 1.5, 5), "Host": r.choice(["Solo", "Duo", "Panel"], n, p=[.5, .35, .15])})
df.loc[r.choice(n, 27, replace=False), "Rating"] = np.nan
df.loc[r.choice(n, 7, replace=False), "Minutes"] = -1
save(df, "mock1_podcast.csv")
n = 260
income = np.clip(r.normal(32, 11, n), 10, 80).round(1)
debt = np.clip(r.normal(9, 5, n), 0, 30).round(1)
job = r.integers(0, 21, n)
z = -1.1 - .055 * income + .30 * debt - .10 * job + 1.0
late = r.random(n) < 1 / (1 + np.exp(-z))
df = pd.DataFrame({"ClientID": [f"C{i:03d}" for i in range(1, n + 1)], "Income": income, "Debt": debt, "YearsInJob": job, "Housing": r.choice(["Rent", "Own"], n, p=[.6, .4]), "Education": r.choice(["School", "Degree", "Master"], n, p=[.4, .45, .15]), "Late": np.where(late, "Yes", "No")})
df.loc[r.choice(n, 8, replace=False), "Income"] = np.nan
save(df, "mock1_loan.csv")

# 模考 2
grid("mock2_noise.txt", {
    "School": [58, 57, 60, 61, 63, 60, 48, 47, 62, 63, 61, 55],
    "Market": [72, 80, 71, 70, 72, 74, 75, 76, 73, 72, 74, 82],
    "Park": [45, 47, 50, 52, 53, 55, 58, 57, 52, 50, 47, 45],
    "Harbour": [66, 67, 65, 66, 68, 70, 73, 74, 70, 69, 68, 70],
    "Hospital": [50, 50, 49, 51, 50, 52, 51, 50, 52, 50, 49, 50],
    "Station": [78, 77, 78, 79, 80, 80, 81, 82, 79, 78, 79, 84],
}, "Place")
r = np.random.default_rng(531221)
n = 340
veh = r.choice(["Bike", "Van", "Drone"], n, p=[.5, .38, .12])
km = np.clip(r.gamma(3, 2.2, n), .5, 25).round(1)
mins = (8 + km * np.array([{"Bike": 3.6, "Van": 2.7, "Drone": 1.6}[v] for v in veh]) + r.normal(0, 5, n)).round().clip(4).astype(int)
df = pd.DataFrame({"ParcelID": np.arange(5001, 5001 + n), "Zone": r.choice(["North", "South", "East", "West", "Islands"], n, p=[.26, .24, .22, .18, .1]), "Vehicle": veh, "DistanceKm": km, "Minutes": mins,
                   "WeightKg": np.clip(r.gamma(2, 1.6, n), .1, 20).round(1), "Score": np.clip(np.round(r.normal(8.0, 1.2, n)), 1, 10)})
df.loc[r.choice(n, 21, replace=False), "Score"] = np.nan
df.loc[r.choice(n, 5, replace=False), "WeightKg"] = 0
save(df, "mock2_parcels.csv")
n = 220
ram = r.choice([6, 8, 12, 16], n, p=[.25, .4, .25, .1])
sto = r.choice([128, 256, 512], n, p=[.45, .4, .15])
ageM = r.integers(1, 49, n)
bat = np.clip(100 - ageM * .55 - r.gamma(2, 1.5, n), 60, 100).round().astype(int)
price = 2100 + ram * 95 + sto * 3.1 - ageM * 46 + (bat - 80) * 18 + r.normal(0, 190, n)
save(pd.DataFrame({"PhoneID": np.arange(1, n + 1), "RAM": ram, "Storage": sto, "AgeMonths": ageM, "Battery": bat, "Colour": r.choice(["Black", "White", "Blue"], n), "Price": (np.clip(price, 300, None) / 10).round().astype(int) * 10}), "mock2_phones.csv")
print("OK", sorted(p.name for p in OUT.iterdir()))
