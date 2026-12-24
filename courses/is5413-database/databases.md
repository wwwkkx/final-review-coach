<!-- 这个文件由 tools/build.py 生成。要改内容请改 src/ 里的源文件，再运行 python tools/build.py -->

# 练习用的数据库

题目里用到的表和完整数据都在这里，全部是编出来的练习数据。

<a id="shop"></a>

## shop　连锁咖啡店

**STORE**

| Store_ID | Store_Name | District |
|---|---|---|
| S1 | Harbour Cafe | Wan Chai |
| S2 | Peak Cafe | Central |
| S3 | Garden Cafe | Sha Tin |
| S4 | Station Cafe | Mong Kok |

**STAFF**

| Staff_ID | Staff_Name | Job_Title | Salary | Store_ID |
|---|---|---|---|---|
| E1 | Amy | Manager | 28000 | S1 |
| E2 | Ben | Barista | 18000 | S1 |
| E3 | Cara | Barista | 19000 | S2 |
| E4 | Dan | Manager | 30000 | S2 |
| E5 | Eva | Barista | 17000 | S1 |
| E6 | Fred | Manager | 26000 | S3 |

**DRINK**

| Drink_ID | Drink_Name | Category | Price |
|---|---|---|---|
| D1 | Latte | Coffee | 38 |
| D2 | Espresso | Coffee | 28 |
| D3 | Green Tea | Tea | 30 |
| D4 | Lemon Tea | Tea | 26 |
| D5 | Cocoa | Other | 36 |

**SALE**

| Sale_ID | Store_ID | Drink_ID | Qty | Sale_Date |
|---|---|---|---|---|
| 1 | S1 | D1 | 3 | 2026-12-01 |
| 2 | S1 | D3 | 2 | 2026-12-01 |
| 3 | S2 | D1 | 5 | 2026-12-02 |
| 4 | S2 | D2 | 1 | 2026-12-02 |
| 5 | S3 | D4 | 4 | 2026-12-02 |
| 6 | S1 | D1 | 2 | 2026-12-03 |
| 7 | S3 | D1 | 1 | 2026-12-03 |
| 8 | S2 | D3 | 2 | 2026-12-03 |

<a id="gym"></a>

## gym　健身中心

**MEMBER**

| Member_ID | Member_Name | District |
|---|---|---|
| M1 | Ada | Sha Tin |
| M2 | Bob | Central |
| M3 | Cindy | Sha Tin |
| M4 | Derek | Tai Po |
| M5 | Emma | Central |

**COACH**

| Coach_ID | Coach_Name | District |
|---|---|---|
| C1 | Gary | Central |
| C2 | Helen | Sha Tin |
| C3 | Ivan | Kwun Tong |

**CLASS**

| Class_ID | Class_Name | Fee | Coach_ID |
|---|---|---|---|
| K1 | Yoga | 120 | C2 |
| K2 | Boxing | 200 | C1 |
| K3 | Spinning | 150 | C1 |
| K4 | Pilates | 180 | C2 |
| K5 | Dance | 100 | NULL |

**ENROL**

| Member_ID | Class_ID | Enrol_Date |
|---|---|---|
| M1 | K1 | 2026-11-02 |
| M1 | K2 | 2026-11-05 |
| M2 | K2 | 2026-11-05 |
| M3 | K1 | 2026-11-08 |
| M3 | K3 | 2026-11-09 |
| M3 | K2 | 2026-12-01 |
| M5 | K4 | 2026-12-02 |

<a id="clay"></a>

## clay　陶艺工作室

**STUDIO**

| Studio_ID | Studio_Name | City |
|---|---|---|
| S1 | Blue Kiln | Hong Kong |
| S2 | Mud and Fire | Hong Kong |
| S3 | River Clay | Shanghai |

**WORKSHOP**

| Workshop_ID | Studio_ID | Title | Level | Fee |
|---|---|---|---|---|
| W1 | S1 | First Cup | Beginner | 280 |
| W2 | S1 | Tea Set | Intermediate | 520 |
| W3 | S1 | Big Vase | Advanced | 760 |
| W4 | S2 | First Bowl | Beginner | 320 |
| W5 | S2 | Glaze Lab | Intermediate | 460 |
| W6 | S3 | Hand Building | Beginner | 240 |
| W7 | S3 | Wheel Basics | Intermediate | 430 |

**LEARNER**

| Learner_ID | Learner_Name | Home_City |
|---|---|---|
| L1 | Amy Chan | Macau |
| L2 | Ben Lee | Hong Kong |
| L3 | Carol Wong | Taipei |
| L4 | David Ho | Shanghai |

**SIGNUP**

| Workshop_ID | Learner_ID | Class_Date | Seats |
|---|---|---|---|
| W1 | L1 | 2026-12-20 | 2 |
| W4 | L2 | 2026-12-21 | 1 |
| W6 | L3 | 2026-12-22 | 3 |
| W2 | L1 | 2026-12-28 | 2 |

<a id="food"></a>

## food　外卖平台

**CUSTOMER**

| Cust_No | Cust_Name | District |
|---|---|---|
| C1 | Amy Chan | Kowloon |
| C2 | Ben Lee | Central |
| C3 | Carol Ng | Kowloon |
| C4 | David Ho | Sha Tin |
| C5 | Eva Lam | Central |

**RESTAURANT**

| Rest_No | Rest_Name | Cuisine |
|---|---|---|
| R1 | Noodle House | Chinese |
| R2 | Pasta Bar | Italian |
| R3 | Sushi Go | Japanese |
| R4 | Curry Corner | Indian |

**ORDERS**

| Order_No | Cust_No | Rest_No | Amount | Order_Date |
|---|---|---|---|---|
| O1 | C1 | R1 | 120 | 2026-12-10 |
| O2 | C2 | R1 | 95 | 2026-12-12 |
| O3 | C1 | R2 | 260 | 2026-12-12 |
| O4 | C3 | R3 | 180 | 2026-12-12 |
| O5 | C2 | R3 | 310 | 2026-12-13 |
| O6 | C4 | R1 | 75 | 2026-12-13 |
| O7 | C1 | R3 | 150 | 2026-12-14 |

