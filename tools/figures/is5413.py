from lib import er, flow, SVG, ACC, WARN, LINE, SUB, HEAD

COURSE = "is5413-database"
FIGS = {}


def legend():
    g = SVG(760, 200, "鸦脚符号怎么读")
    g.text(380, 20, "鸦脚符号怎么读：靠近方框的是“最多”，离方框远的是“最少”", 14, "middle", bold=True)
    rows = [("1", "正好一个（最少 1，最多 1）", "exactly one"), ("01", "零个或一个（最少 0，最多 1）", "optional one"),
            ("1m", "一个或多个（最少 1，最多很多）", "mandatory many"), ("0m", "零个或多个（最少 0，最多很多）", "optional many")]
    for k, (m, zh, en) in enumerate(rows):
        y = 52 + k * 38
        g.rect(230, y - 13, 70, 26, HEAD)
        g.text(265, y + 5, "实体", 13, "middle", bold=True)
        g.line(90, y, 230, y)
        x = 230
        def bar(d): g.line(x - d, y - 7, x - d, y + 7, sw=1.6)
        if m == "1": bar(8); bar(14)
        elif m == "01": bar(8); g.circle(x - 18, y, 5)
        else:
            g.line(x - 14, y, x, y - 8, sw=1.5); g.line(x - 14, y, x, y + 8, sw=1.5)
            if m == "1m": bar(18)
            else: g.circle(x - 20, y, 5)
        g.text(330, y + 5, zh, 13)
        g.text(600, y + 5, en, 12, color=SUB)
    return g.out()


FIGS["crow-legend"] = legend()
FIGS["er-cafe"] = er("咖啡店：一家店有很多员工，一杯饮品会被卖很多次", {
    "s": (30, 60, "STORE", ["*Store_ID", "Store_Name", "District"], "ent"),
    "e": (400, 60, "STAFF", ["*Staff_ID", "Staff_Name", "Job_Title", "Salary"], "ent"),
    "d": (30, 230, "DRINK", ["*Drink_ID", "Drink_Name", "Price"], "ent"),
}, [("s", "e", "1", "0m", "Employs"), ("s", "d", "0m", "1m", "Sells", None, ["Sale_Date, Qty"])], w=620, h=340)
FIGS["er-attr"] = er("一个实体里能见到的几种属性", {
    "m": (40, 50, "MEMBER", ["*Member ID", "Member Name (First, Last)", "Join Date", "{Phone}", "[Years Of Membership]", "Emergency Contact (可空)"], "ent"),
}, [], w=330, h=200)
FIGS["er-weak"] = er("弱实体：离开 HOTEL，单说“101 房”认不出是哪一间", {
    "h": (30, 60, "HOTEL", ["*Hotel No", "Hotel Name", "City"], "ent"),
    "r": (380, 60, "ROOM", ["~Room No", "Type", "Price"], "weak"),
}, [("h", "r", "1", "1m", "Has")], w=560, h=170)
FIGS["er-assoc"] = er("多对多带属性：拆成一个关联实体", {
    "s": (30, 60, "MEMBER", ["*Member ID", "Member Name"], "ent"),
    "e": (260, 60, "ENROLMENT", ["Enrol Date", "Fee Paid"], "assoc"),
    "c": (520, 60, "CLASS", ["*Class ID", "Class Name"], "ent"),
}, [("s", "e", "1", "0m", ""), ("e", "c", "0m", "1", "")], w=690, h=150)
FIGS["er-unary"] = er("一元关系：员工管理员工（线从自己出发又回到自己）", {
    "e": (120, 100, "EMPLOYEE", ["*Employee ID", "Employee Name", "Job Title"], "ent"),
}, [("e", "e", "01", "0m", "Manages", [(330, 130), (330, 62), (180, 62)])], w=440, h=200)
FIGS["eer-vehicle"] = er("超类和子类：共同的属性放上面，特有的放下面", {
    "v": (190, 50, "VEHICLE", ["*Vehicle ID", "Brand", "Daily Rate", "Vehicle Type"], "ent"),
    "c": (60, 260, "CAR", ["Seats"], "ent"),
    "t": (330, 260, "TRUCK", ["Capacity"], "ent"),
}, [], [("v", 245, 200, "d", True, ["c", "t"], "Vehicle Type =", {"c": '"C"', "t": '"T"'})], w=500, h=330)
FIGS["eer-overlap"] = er("overlap（o）+ partial（单线）：一个人可以又是学生又是助教", {
    "v": (190, 50, "PERSON", ["*Person ID", "Name", "Student? / Tutor?"], "ent"),
    "c": (50, 250, "STUDENT", ["Programme"], "ent"),
    "t": (340, 250, "TUTOR", ["Hourly Pay"], "ent"),
}, [], [("v", 245, 185, "o", False, ["c", "t"], "", {"c": 'Student? = "Y"', "t": 'Tutor? = "Y"'})], w=520, h=320)
FIGS["ans-library"] = er("参考答案：社区图书馆", {
    "m": (30, 60, "MEMBER", ["*Member No", "Name", "{Phone}"], "ent"),
    "l": (300, 60, "LOAN", ["*Loan No", "Loan Date", "Due Date", "Return Date"], "ent"),
    "c": (580, 60, "COPY", ["*Barcode", "Shelf"], "ent"),
    "b": (580, 240, "BOOK", ["*ISBN", "Title", "Publish Year"], "ent"),
    "a": (300, 240, "AUTHOR", ["*Author ID", "Author Name"], "ent"),
}, [("m", "l", "1", "0m", "Makes"), ("l", "c", "0m", "1", "Is For"), ("b", "c", "1", "0m", "Has"), ("a", "b", "1m", "0m", "Writes")], w=740, h=350)
FIGS["ans-vet"] = er("参考答案：宠物诊所", {
    "o": (30, 60, "OWNER", ["*Owner ID", "Name", "Phone"], "ent"),
    "p": (290, 60, "PET", ["*Pet ID", "Pet Name", "Species", "Birth Date"], "ent"),
    "v": (290, 260, "VISIT", ["*Visit No", "Visit Date", "Symptom", "Fee"], "ent"),
    "d": (30, 260, "VET", ["*Vet ID", "Vet Name", "{Specialty}"], "ent"),
    "m": (560, 260, "MEDICINE", ["*Med Code", "Med Name", "Unit Price"], "ent"),
}, [("o", "p", "1", "1m", "Owns"), ("p", "v", "1", "0m", "Has"), ("d", "v", "1", "0m", "Handles"), ("v", "m", "0m", "0m", "Uses", None, ["Dosage"])], w=720, h=380)
FIGS["ans-jobs"] = er("参考答案：招聘平台（超类 USER 用 d + 双线）", {
    "u": (250, 40, "USER", ["*User ID", "Email", "Join Date", "User Type"], "ent"),
    "s": (30, 250, "JOB SEEKER", ["Full Name", "{Skill}"], "ent"),
    "r": (480, 250, "RECRUITER", ["Position"], "ent"),
    "a": (30, 430, "APPLICATION", ["*App No", "Apply Date", "Status"], "ent"),
    "j": (290, 430, "JOB POST", ["*Job ID", "Title", "Salary", "Close Date"], "ent"),
    "c": (620, 430, "COMPANY", ["*Company ID", "Company Name", "Industry"], "ent"),
}, [("s", "a", "1", "0m", "Submits"), ("a", "j", "0m", "1", "Is For"), ("r", "j", "1", "0m", "Posts", [(500, 380), (380, 380)]), ("c", "r", "1", "1m", "Employs", [(680, 275)])],
    [("u", 310, 190, "d", True, ["s", "r"], "User Type =", {"s": '"S"', "r": '"R"'})], w=790, h=560)
FIGS["q-gym"] = er("题目给的图：健身中心", {
    "m": (30, 60, "MEMBER", ["*Member_ID", "Name", "{Phone}", "Member_Type"], "ent"),
    "g": (30, 290, "GOLD", ["Locker_No"], "ent"),
    "s": (190, 290, "STUDENT", ["School"], "ent"),
    "c": (420, 60, "CLASS", ["*Class_ID", "Class_Name", "Start_Time"], "ent"),
    "t": (420, 240, "COACH", ["*Coach_ID", "Coach_Name"], "ent"),
}, [("m", "c", "0m", "0m", "Enrols In", None, ["Enrol_Date"]), ("t", "c", "1", "0m", "Teaches")],
    [("m", 140, 220, "d", False, ["g", "s"], "Member_Type =", {"g": '"G"', "s": '"S"'})], w=590, h=370)
FIGS["mock1-er"] = er("参考答案：电影基金平台 ReelFund", {
    "f": (30, 50, "FUND", ["*Fund ID", "Fund Name"], "ent"),
    "s": (330, 50, "CALL", ["*Call ID", "Call Name", "Budget", "Deadline"], "ent"),
    "p": (640, 50, "PITCH", ["*Pitch ID", "Title", "Submit Date", "Requested Amount", "Status"], "ent"),
    "r": (330, 270, "DIRECTOR", ["*Director ID", "Name", "Email", "{Film Style}"], "ent"),
    "u": (30, 270, "STUDIO", ["*Studio ID", "Studio Name"], "ent"),
    "v": (640, 330, "JUDGEMENT", ["*Judgement ID", "Score", "Comments", "Judge Date"], "ent"),
    "j": (950, 50, "PRODUCTION", ["*Production ID", "Funded Amount", "Start Date", "End Date"], "ent"),
    "o": (950, 290, "RELEASE", ["*Release ID", "Title", "Year", "Release Type"], "ent"),
    "a": (880, 510, "FILM", ["Length", "Language"], "ent"),
    "t": (1060, 510, "EXHIBITION", ["Venue", "Visitors"], "ent"),
}, [("f", "s", "1", "0m", "Announces"), ("s", "p", "1", "0m", "Submitted To"), ("p", "j", "1", "01", "Becomes"), ("j", "o", "0m", "0m", "Leads To"),
    ("u", "r", "1", "0m", "Works For"), ("r", "p", "1", "0m", "Leads", [(365, 215), (665, 215)]), ("r", "p", "0m", "0m", "Co-directs", [(415, 245), (705, 245)]),
    ("r", "v", "1", "0m", "Writes"), ("p", "v", "1", "0m", "Has", [(735, 260)])],
    [("o", 1015, 450, "d", True, ["a", "t"], "Release Type =", {"a": '"Film"', "t": '"Exhibition"'})], w=1200, h=610)
FIGS["mock1-q3"] = er("Q3 题目给的图：网上书店", {
    "c": (30, 60, "CUSTOMER", ["*Cust_ID", "Cust_Name", "Email", "{Phone}"], "ent"),
    "o": (330, 60, "ORDER", ["*Order_ID", "Order_Date"], "ent"),
    "b": (600, 60, "BOOK", ["*ISBN", "Title", "Price", "Publisher_Name", "Publisher_Phone", "Book_Type"], "ent"),
    "e": (520, 320, "EBOOK", ["File_Size"], "ent"),
    "p": (710, 320, "PRINTED BOOK", ["Weight", "Stock_Qty"], "ent"),
}, [("c", "o", "1", "0m", "Places"), ("o", "b", "0m", "1m", "Contains", None, ["Quantity"])],
    [("b", 665, 260, "d", True, ["e", "p"], "Book_Type =", {"e": '"E"', "p": '"P"'})], w=860, h=410)
FIGS["mock2-er"] = er("参考答案：手作展 MakerFest", {
    "c": (30, 50, "FAIR", ["*Fair ID", "Name", "Year", "Venue"], "ent"),
    "t": (330, 50, "ZONE", ["*Zone ID", "Zone Name"], "ent"),
    "p": (650, 50, "EXHIBIT", ["*Exhibit ID", "Title", "Entry Date", "Status", "Exhibit Type"], "ent"),
    "s": (950, 50, "SESSION", ["*Session ID", "Time Slot", "Hall"], "ent"),
    "i": (30, 300, "GUILD", ["*Guild ID", "Name", "Country"], "ent"),
    "r": (330, 300, "MAKER", ["*Maker ID", "Name", "Email", "{Skill}"], "ent"),
    "v": (650, 380, "RATING", ["*Rating ID", "Score", "Comments", "Rating Date"], "ent"),
    "f": (880, 340, "INSTALLATION", ["Floor Area"], "ent"),
    "o": (1040, 340, "LIVE DEMO", ["Duration"], "ent"),
}, [("c", "t", "1", "1m", "Has"), ("t", "p", "1", "0m", "Entered In"), ("s", "p", "01", "0m", "Shown In"), ("i", "r", "1", "0m", "Belongs To"),
    ("r", "t", "1", "0m", "Looks After", [(352, 230)]), ("r", "p", "1m", "0m", "Makes (Name Order)", [(405, 215), (675, 215)]), ("r", "p", "1", "0m", "Is Contact For", [(428, 250), (712, 250)]),
    ("r", "v", "1", "0m", "Gives"), ("p", "v", "1", "0m", "Has", [(745, 300)])],
    [("p", 950, 240, "d", True, ["f", "o"], "Exhibit Type =", {"f": '"I"', "o": '"D"'})], w=1170, h=500)
FIGS["mock2-q3"] = er("Q3 题目给的图：培训中心", {
    "t": (30, 60, "TRAINER", ["*Trainer_ID", "Trainer_Name", "Email"], "ent"),
    "c": (310, 60, "COURSE", ["*Course_Code", "Title", "Fee", "Room_No", "Room_Capacity"], "ent"),
    "l": (620, 60, "LEARNER", ["*Learner_ID", "Learner_Name", "{Phone}", "Learner_Type"], "ent"),
    "s": (540, 300, "STUDENT", ["School"], "ent"),
    "o": (720, 300, "CORPORATE", ["Company"], "ent"),
}, [("t", "c", "1", "0m", "Teaches"), ("c", "l", "0m", "0m", "Enrols In", None, ["Grade"])],
    [("l", 680, 235, "d", True, ["s", "o"], "Learner_Type =", {"s": '"S"', "o": '"C"'})], w=860, h=370)

FIGS["fd-order"] = flow("一张大表里的函数依赖：谁决定谁", {
    "o": (30, 60, 100, 30, "Order_ID", "#e8f1ff"), "p": (30, 170, 100, 30, "Drink_ID", "#e8f1ff"),
    "od": (330, 40, 120, 30, "Order_Date"), "ci": (330, 85, 120, 30, "Cust_ID"), "cn": (580, 85, 130, 30, "Cust_Name"),
    "pn": (330, 160, 120, 30, "Drink_Name"), "pr": (330, 205, 120, 30, "Price"),
    "q": (330, 265, 120, 30, "Qty"), "both": (30, 265, 190, 30, "Order_ID + Drink_ID", "#e8f1ff"),
}, [("o", "od", "部分依赖"), ("o", "ci", "部分依赖"), ("ci", "cn", "传递依赖"), ("p", "pn", "部分依赖"), ("p", "pr", "部分依赖"), ("both", "q", "完全依赖（没问题）")], 740, 315)
FIGS["view-users"] = flow("视图把同一张表切成不同的窗口", {
    "hr": (30, 50, 130, 44, "人事部\n看全部", "#e8f1ff"), "fd": (30, 130, 130, 44, "前台\n看姓名和门店", "#e8f1ff"), "m": (30, 210, 130, 44, "S1 店长\n看自己店的人", "#e8f1ff"),
    "v1": (270, 130, 180, 44, "视图 STAFF_PUBLIC\n藏掉 Salary 这一栏", "#fff4d6"), "v2": (270, 210, 180, 44, "视图 S1_STAFF\n藏掉别的店的行", "#fff4d6"),
    "t": (560, 90, 170, 90, "基表 STAFF\nStaff_ID, Staff_Name\nJob_Title, Salary\nStore_ID", "#eef3f6"),
}, [("hr", "t", "SELECT 基表"), ("fd", "v1", ""), ("m", "v2", ""), ("v1", "t", ""), ("v2", "t", "")], 760, 280)
FIGS["three-tier"] = flow("三层客户端/服务器搬到云上", {
    "c": (30, 70, 170, 70, "客户端 client\n浏览器、手机 App\n显示页面、收输入", "#e8f1ff"),
    "a": (290, 70, 190, 70, "应用服务器\napplication server\n按业务规则处理", "#e6f4ee"),
    "d": (570, 70, 180, 70, "数据库服务器\ndatabase server\n存数据、回答查询", "#f3f0fa"),
    "s": (30, 190, 170, 50, "SaaS\n直接租做好的软件", "#fff"), "p": (290, 190, 190, 50, "PaaS\n租运行环境，代码自己写", "#fff"), "i": (570, 190, 180, 50, "IaaS\n租机器，系统自己装", "#fff"),
}, [("c", "a", "请求"), ("a", "d", "SQL"), ("s", "c", "", True), ("p", "a", "", True), ("i", "d", "", True)], 780, 260)
FIGS["rag-flow"] = flow("RAG：先找资料，再照着资料回答", {
    "doc": (20, 60, 120, 50, "公司文档\n几千页", "#eef3f6"), "ch": (190, 60, 130, 50, "切成小段\nchunks"), "vec": (370, 60, 130, 50, "变成向量\nembeddings"), "db": (550, 60, 140, 50, "向量数据库\nvector database", "#f3f0fa"),
    "q": (20, 200, 120, 50, "用户的问题", "#e8f1ff"), "top": (370, 200, 130, 50, "最像的几段"), "llm": (550, 200, 140, 50, "大模型 LLM\n照着这几段写", "#e6f4ee"), "ans": (740, 200, 110, 50, "带出处的\n回答", "#fff4d6"),
}, [("doc", "ch", ""), ("ch", "vec", ""), ("vec", "db", ""), ("q", "top", "也变成向量，去库里找"), ("db", "top", ""), ("top", "llm", ""), ("llm", "ans", "")], 870, 275)
FIGS["graph-rag"] = flow("Graph RAG：把文档变成一张关系网，顺着线找", {
    "a": (40, 70, 120, 40, "供应商 A", "#e8f1ff"), "p": (290, 70, 120, 40, "零件 X12", "#e6f4ee"), "m": (540, 70, 130, 40, "咖啡机 M3", "#e6f4ee"),
    "s": (540, 180, 130, 40, "旺角店", "#fff4d6"), "e": (290, 180, 120, 40, "召回通知", "#fde8e4"),
}, [("a", "p", "供应"), ("p", "m", "装在"), ("m", "s", "放在"), ("e", "p", "涉及")], 710, 245)
