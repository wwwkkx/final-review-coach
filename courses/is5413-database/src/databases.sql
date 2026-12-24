-- @db shop 连锁咖啡店
CREATE TABLE STORE (Store_ID TEXT, Store_Name TEXT, District TEXT);
INSERT INTO STORE VALUES ('S1','Harbour Cafe','Wan Chai'),('S2','Peak Cafe','Central'),('S3','Garden Cafe','Sha Tin'),('S4','Station Cafe','Mong Kok');
CREATE TABLE STAFF (Staff_ID TEXT, Staff_Name TEXT, Job_Title TEXT, Salary INTEGER, Store_ID TEXT);
INSERT INTO STAFF VALUES ('E1','Amy','Manager',28000,'S1'),('E2','Ben','Barista',18000,'S1'),('E3','Cara','Barista',19000,'S2'),('E4','Dan','Manager',30000,'S2'),('E5','Eva','Barista',17000,'S1'),('E6','Fred','Manager',26000,'S3');
CREATE TABLE DRINK (Drink_ID TEXT, Drink_Name TEXT, Category TEXT, Price INTEGER);
INSERT INTO DRINK VALUES ('D1','Latte','Coffee',38),('D2','Espresso','Coffee',28),('D3','Green Tea','Tea',30),('D4','Lemon Tea','Tea',26),('D5','Cocoa','Other',36);
CREATE TABLE SALE (Sale_ID INTEGER, Store_ID TEXT, Drink_ID TEXT, Qty INTEGER, Sale_Date TEXT);
INSERT INTO SALE VALUES (1,'S1','D1',3,'2026-12-01'),(2,'S1','D3',2,'2026-12-01'),(3,'S2','D1',5,'2026-12-02'),(4,'S2','D2',1,'2026-12-02'),(5,'S3','D4',4,'2026-12-02'),(6,'S1','D1',2,'2026-12-03'),(7,'S3','D1',1,'2026-12-03'),(8,'S2','D3',2,'2026-12-03');

-- @db gym 健身中心
CREATE TABLE MEMBER (Member_ID TEXT, Member_Name TEXT, District TEXT);
INSERT INTO MEMBER VALUES ('M1','Ada','Sha Tin'),('M2','Bob','Central'),('M3','Cindy','Sha Tin'),('M4','Derek','Tai Po'),('M5','Emma','Central');
CREATE TABLE COACH (Coach_ID TEXT, Coach_Name TEXT, District TEXT);
INSERT INTO COACH VALUES ('C1','Gary','Central'),('C2','Helen','Sha Tin'),('C3','Ivan','Kwun Tong');
CREATE TABLE CLASS (Class_ID TEXT, Class_Name TEXT, Fee INTEGER, Coach_ID TEXT);
INSERT INTO CLASS VALUES ('K1','Yoga',120,'C2'),('K2','Boxing',200,'C1'),('K3','Spinning',150,'C1'),('K4','Pilates',180,'C2'),('K5','Dance',100,NULL);
CREATE TABLE ENROL (Member_ID TEXT, Class_ID TEXT, Enrol_Date TEXT);
INSERT INTO ENROL VALUES ('M1','K1','2026-11-02'),('M1','K2','2026-11-05'),('M2','K2','2026-11-05'),('M3','K1','2026-11-08'),('M3','K3','2026-11-09'),('M3','K2','2026-12-01'),('M5','K4','2026-12-02');

-- @db clay 陶艺工作室
CREATE TABLE STUDIO (Studio_ID TEXT, Studio_Name TEXT, City TEXT);
INSERT INTO STUDIO VALUES ('S1','Blue Kiln','Hong Kong'),('S2','Mud and Fire','Hong Kong'),('S3','River Clay','Shanghai');
CREATE TABLE WORKSHOP (Workshop_ID TEXT, Studio_ID TEXT, Title TEXT, Level TEXT, Fee INTEGER);
INSERT INTO WORKSHOP VALUES ('W1','S1','First Cup','Beginner',280),('W2','S1','Tea Set','Intermediate',520),('W3','S1','Big Vase','Advanced',760),('W4','S2','First Bowl','Beginner',320),('W5','S2','Glaze Lab','Intermediate',460),('W6','S3','Hand Building','Beginner',240),('W7','S3','Wheel Basics','Intermediate',430);
CREATE TABLE LEARNER (Learner_ID TEXT, Learner_Name TEXT, Home_City TEXT);
INSERT INTO LEARNER VALUES ('L1','Amy Chan','Macau'),('L2','Ben Lee','Hong Kong'),('L3','Carol Wong','Taipei'),('L4','David Ho','Shanghai');
CREATE TABLE SIGNUP (Workshop_ID TEXT, Learner_ID TEXT, Class_Date TEXT, Seats INTEGER);
INSERT INTO SIGNUP VALUES ('W1','L1','2026-12-20',2),('W4','L2','2026-12-21',1),('W6','L3','2026-12-22',3),('W2','L1','2026-12-28',2);

-- @db food 外卖平台
CREATE TABLE CUSTOMER (Cust_No TEXT, Cust_Name TEXT, District TEXT);
INSERT INTO CUSTOMER VALUES ('C1','Amy Chan','Kowloon'),('C2','Ben Lee','Central'),('C3','Carol Ng','Kowloon'),('C4','David Ho','Sha Tin'),('C5','Eva Lam','Central');
CREATE TABLE RESTAURANT (Rest_No TEXT, Rest_Name TEXT, Cuisine TEXT);
INSERT INTO RESTAURANT VALUES ('R1','Noodle House','Chinese'),('R2','Pasta Bar','Italian'),('R3','Sushi Go','Japanese'),('R4','Curry Corner','Indian');
CREATE TABLE ORDERS (Order_No TEXT, Cust_No TEXT, Rest_No TEXT, Amount INTEGER, Order_Date TEXT);
INSERT INTO ORDERS VALUES ('O1','C1','R1',120,'2026-12-10'),('O2','C2','R1',95,'2026-12-12'),('O3','C1','R2',260,'2026-12-12'),('O4','C3','R3',180,'2026-12-12'),('O5','C2','R3',310,'2026-12-13'),('O6','C4','R1',75,'2026-12-13'),('O7','C1','R3',150,'2026-12-14');
