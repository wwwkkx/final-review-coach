# 从一段英文描述画出 ER 图：五步
<!-- topic: er-draw | min: 45 -->

## 例题

> A community library keeps the member number, name and phone numbers of each member. A member may borrow many copies over time. For each loan, the library records the loan date, the due date and the return date. The library may own several copies of the same book; each copy has a barcode and a shelf number. Each book has an ISBN, a title and a publish year, and is written by one or more authors.

**第 1 步：圈名词。** 每个名词分三堆：实体、属性、不画。

| 名词 | 放哪堆 |
|---|---|
| library | 不画：就是这个系统的主人，只有一个 |
| member, loan, copy, book, author | 实体 |
| member number, name, phone numbers, loan date … | 属性；phone **numbers** 是复数 → `{Phone}` 多值 |

**第 2 步：找动词，列关系。** Member – Makes – Loan；Loan – Is For – Copy；Book – Has – Copy；Author – Writes – Book。

**第 3 步：每条关系两头各问两句**（最多几个、最少几个）。A member **may** borrow → 最少 0。written by **one or more** authors → 最少 1、最多很多。

**第 4 步：画方框，写属性，标识符加下划线。** 题目没给编号的实体（作者），自己补一个 `Author ID`，在旁边写一句 Assumption。

**第 5 步：检查。**

- 每条线都有动词吗？
- 每一头都有两个符号吗？
- 有没有把对方的编号写进方框？（ER 图里不写外键，线已经表示了）
- 题目里每个名词都有去处吗？

![参考答案](../img/ans-library.svg)

> [!WARNING]
> BOOK 和 COPY 要分开：书名属于“这本书”，条码和书架属于“这一册”。借走的是一册，不是一个书名。航班和航班日期、课程和班次也是同样的道理。

## “列出所有实体和关系”怎么写

有的题先问 (a) 列出实体和关系，再问 (b) 画图。(a) 按这个格式写，又快又全：

```
Entities: MEMBER, LOAN, COPY, BOOK, AUTHOR
Relationships:
MEMBER - Makes - LOAN (1:M)
LOAN - Is For - COPY (M:1)
BOOK - Has - COPY (1:M)
AUTHOR - Writes - BOOK (M:N)
Assumption: each loan is for one copy.
```

有超类就多写一句：`FILM and EXHIBITION are subtypes of RELEASE.`
