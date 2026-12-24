# 线性回归：猜一个数字
<!-- topic: ml-regress | min: 45 -->

分类猜的是“是或否”，**回归**（regression）猜的是一个数，例如月租。前六步和分类一模一样，只换模型和打分方法。

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

df = pd.read_csv("../data/flat_rent.csv").drop(columns=["FlatID"])
df = pd.get_dummies(df, columns=["District"], drop_first=True, dtype=int)
print(list(df.columns))
X, y = df.drop(columns=["Rent"]), df["Rent"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=3)
reg = LinearRegression()
reg.fit(X_train, y_train)
reg_pred = reg.predict(X_test)
```

```text
['SizeSqft', 'Floor', 'BuildingAge', 'Rent', 'District_Kowloon', 'District_New Territories']
```

`drop_first=True`：三个地区只要两列就够。两列都是 0，就一定是第三个（这里是 Central）。

## 打分

```python
mse = mean_squared_error(y_test, reg_pred)
print(f"MSE:  {mse:.2f}")
print(f"RMSE: {mse ** 0.5:.2f}")        # 开根号，单位变回“元”
print(f"R2:   {r2_score(y_test, reg_pred):.4f}")
```

```text
MSE:  1688594.22
RMSE: 1299.46
R2:   0.9340
```

- **RMSE**：平均大约差多少钱。越小越好。
- **R²**：租金的高低变化，模型解释了几成。最好是 1。

## 看懂每个系数

```python
for name, c in zip(X.columns, reg.coef_):
    print(f"{name:<25}{c:9.1f}")
print(f"{'intercept':<25}{reg.intercept_:9.1f}")
```

```text
SizeSqft                      29.0
Floor                         55.5
BuildingAge                  -85.1
District_Kowloon           -4087.5
District_New Territories   -6431.5
intercept                  10304.7
```

- `SizeSqft`：其他条件一样，大 1 平方英尺，月租多这么多。
- `BuildingAge` 是负数：楼越旧越便宜。
- `District_Kowloon` 是负数：其他条件一样，九龙比 **Central**（被去掉的那个）便宜这么多。

> [!WARNING]
> 解释地区的系数，一定要说“和谁比”。被 `drop_first` 去掉的那一类就是比较的标准。
