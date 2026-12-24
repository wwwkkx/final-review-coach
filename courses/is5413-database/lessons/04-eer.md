# 超类和子类：共同的放上面，特有的放下面
<!-- topic: eer | min: 45 -->

## 为什么要它

租车公司有轿车和卡车。两种车都有编号、品牌、日租金；但只有轿车关心座位数，只有卡车关心载重。全放一张表，轿车的“载重”永远是空的。

![VEHICLE 的子类](../img/eer-vehicle.svg)

- **超类** supertype：VEHICLE，放大家都有的属性
- **子类** subtype：CAR、TRUCK，只放自己特有的
- **属性继承** attribute inheritance：一辆 CAR 自动有品牌、日租金，不用再写一遍

> [!TIP]
> 判断要不要建子类：这种东西有没有**自己特有的属性或关系**？摩托车如果什么特别的都没有，就不用建，它只是 VEHICLE 里的一行。

## 两个问题，定四种画法

**问题一：每个超类的实例，一定属于某个子类吗？**

| 答案 | 名字 | 线 |
|---|---|---|
| 一定 | total specialization 完全 | 双线 |
| 不一定 | partial specialization 部分 | 单线 |

**问题二：能不能同时属于两个子类？**

| 答案 | 名字 | 圆圈里写 | 判别属性怎么写 |
|---|---|---|---|
| 不能，只能是一种 | disjoint 不相交 | d | 一个简单属性：`Vehicle Type = "C" / "T"` |
| 能，可以又是又是 | overlap 重叠 | o | 每个子类一个是/否：`Student?` `Tutor?` |

![重叠的例子](../img/eer-overlap.svg)

## 题目里的字眼

| 题目怎么说 | 画什么 |
|---|---|
| Every vehicle is **either** a car **or** a truck | 双线 + d |
| A vehicle may be a car or a truck, or something else | 单线 + d |
| A person can be a student, a tutor, **or both** | o |
| All parts are manufactured, purchased **or both** | 双线 + o |

> [!WARNING]
> **判别属性**（subtype discriminator）要写三处：超类方框里有这个属性名、线旁边写属性名、每条子类线旁写它的取值。只画圆圈不写它，会丢分。

## 关系连在谁身上

- 大家都有的关系连超类：每辆车都可以被租，RENTAL 连 VEHICLE。
- 只有一种才有的关系连子类：只有卡车需要指定司机，DRIVER 连 TRUCK。

## 两个方向想，结果一样

- **概括** generalization（自下而上）：先看到轿车、卡车，发现有共同点，往上抽出 VEHICLE。
- **特化** specialization（自上而下）：先有 VEHICLE，发现有几种，往下分。
