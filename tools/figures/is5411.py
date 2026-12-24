from lib import seq, cls, act, uc, flow

COURSE = "is5411-uml"
FIGS = {}

# ------------------------------------------------ 讲解用的案例：FixIt 手机维修店
FIGS["chain"] = flow("一条链：每张图都从上一张图来", {
    "c": (20, 60, 120, 54, "案例文字\n题目给的", "#eef3f6"),
    "u": (190, 60, 130, 54, "用例图\n谁用系统做什么", "#e8f1ff"),
    "a": (370, 40, 150, 40, "活动图：做事的步骤", "#e8f1ff"),
    "d": (370, 100, 150, 40, "领域类图：记住什么", "#e8f1ff"),
    "s": (570, 40, 160, 40, "分析 SSD：输入和输出", "#e8f1ff"),
    "f": (370, 200, 150, 54, "first-cut DCD\n挑类、画导航箭头", "#e6f4ee"),
    "q": (570, 200, 160, 54, "design SSD\n对象之间怎么传话", "#e6f4ee"),
    "k": (780, 200, 160, 54, "complete DCD\n补上每个类的方法", "#e6f4ee"),
}, [("c", "u", ""), ("u", "a", ""), ("u", "d", ""), ("a", "s", ""), ("d", "f", "照抄属性"), ("s", "q", "外层照抄"), ("f", "q", ""), ("q", "k", "")], 960, 280)

FIGS["uc-fixit"] = uc("FixIt 手机维修店的用例图", "FixIt Repair System",
    {"c": (60, 110, "Clerk"), "m": (590, 150, "Manager")},
    {"r": (230, 90, "Register customer"), "o": (230, 160, "Open repair ticket"), "k": (230, 230, "Hand back devices"),
     "a": (440, 120, "Assign technician"), "p": (440, 200, "Print monthly report")},
    [("c", "r"), ("c", "o"), ("c", "k"), ("m", "a"), ("m", "p")], w=650)
FIGS["uc-includes"] = uc("几个用例都要做的同一步，抽出来用 «includes»", "Clinic System",
    {"n": (60, 110, "Receptionist")},
    {"b": (230, 90, "Book visit"), "c": (230, 180, "Cancel visit"), "v": (470, 135, "Verify patient")},
    [("n", "b"), ("n", "c")], [("b", "v"), ("c", "v")], w=610)

FIGS["act-fixit"] = act("活动图：Open repair ticket", ["Clerk", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Scan customer's QR code"), "a2": (1, 1, "act", "Show name; open a new ticket"),
    "b1": (0, 2, "bar", "For each device"), "a3": (0, 3, "act", "Enter service code and device model"),
    "a4": (1, 3, "act", "Show service name and price"), "d": (1, 4, "dec", ""),
    "a5": (1.27, 5, "act", "Show \"out of parts\""), "a6": (1.75, 5, "act", "Add a line to the ticket"), "a7": (1.75, 6, "act", "Reduce parts left by one"),
    "b2": (1, 7, "bar", "End for each"), "e": (1, 8, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "b1", ""), ("b1", "a3", ""), ("a3", "a4", ""), ("a4", "d", ""),
     ("d", "a5", "[no parts]"), ("d", "a6", "[parts left]"), ("a6", "a7", ""), ("a5", "b2", ""), ("a7", "b2", ""), ("b2", "e", "")], [280, 360])
FIGS["act-diamond"] = act("同一件事，用菱形绕回去也看得懂", ["Clerk", "System"], {
    "s": (0, 0, "start", ""), "a": (0, 1, "act", "Scan item"), "b": (1, 1, "act", "Show price"), "d": (0, 2, "dec", "more items?"), "e": (0, 3, "end", "")},
    [("s", "a", ""), ("a", "b", ""), ("b", "d", ""), ("d", "a", "[yes]", "L", 60), ("d", "e", "[no]")], [280, 240])

FIGS["cd-fixit"] = cls("FixIt 的领域类图", {
    "c": (30, 50, "Customer", ["customerID", "name", "phone", "email"], None, None),
    "t": (270, 50, "Ticket", ["ticketNo", "openDate", "status"], None, None),
    "n": (530, 50, "Technician", ["techID", "name", "skill"], None, None),
    "l": (270, 210, "TicketLine", ["deviceModel", "agreedPrice"], None, None),
    "s": (530, 210, "Service", ["serviceCode", "serviceName", "price", "partsLeft"], None, None)},
    [("c", "t", "1", "0..*", "assoc", "opens"), ("t", "n", "0..*", "0..1", "assoc", "repaired by"), ("t", "l", "1", "1..*", "assoc", "contains"), ("l", "s", "0..*", "1", "assoc", "is for")], w=670)
FIGS["mult"] = cls("多重性怎么读：站在一头，看另一头写的数", {
    "a": (40, 60, "Customer", ["Amy"], None, None), "b": (330, 60, "Ticket", ["T1, T2, T3"], None, None)},
    [("a", "b", "1", "0..*", "assoc", "opens")], w=470, h=140)
FIGS["assoc-class"] = cls("关联类：成绩既不是学生的，也不是课的", {
    "s": (40, 50, "Student", ["studentID", "name"], None, None), "c": (380, 50, "Course", ["courseCode", "title"], None, None),
    "e": (200, 170, "Enrolment", ["enrolDate", "grade"], None, None)},
    [("s", "c", "0..*", "0..*", "assoc", ""), ("e", "s|c", "", "", "link")], w=520)
FIGS["gen"] = cls("泛化：共同的放上面，特有的放下面", {
    "v": (190, 50, "Vehicle", ["plateNo", "dailyRate"], None, None), "c": (60, 190, "Car", ["seats"], None, None), "t": (320, 190, "Van", ["loadKg"], None, None)},
    [("c", "v", "", "", "gen", "", [(108, 160), (238, 160)]), ("t", "v", "", "", "gen", "", [(368, 160), (238, 160)])], w=480)

FIGS["ssd-fixit"] = seq("分析 SSD：Open repair ticket", [("c", "Clerk", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "openTicket(customerID)"), ("ret", "s", "c", "name, ticketNo"),
    ("loop", "for each device"), ("msg", "c", "s", "addDevice(serviceCode, deviceModel)"),
    ("alt", "partsLeft = 0"), ("ret", "s", "c", "\"out of parts\""), ("else", "else"), ("ret", "s", "c", "serviceName, price"), ("end",), ("end",)], left=60)
FIGS["layers"] = flow("三层：每一层只和旁边的层说话", {
    "u": (20, 70, 90, 50, "Clerk\n参与者", "#eef3f6"),
    "v": (170, 60, 130, 70, "视图层 view\n:TicketPage\n收输入、显示", "#e8f1ff"),
    "k": (360, 60, 150, 70, "控制器 controller\n:TicketHandler\n转交，不做细活", "#e6f4ee"),
    "d": (570, 60, 150, 70, "领域层 domain\naCust:Customer\n记资料、做业务", "#fff4d6"),
    "a": (780, 60, 150, 70, "数据访问层 DA\n:CustomerDA\n读写数据库", "#f3f0fa"),
}, [("u", "v", ""), ("v", "k", ""), ("k", "d", ""), ("d", "a", "")], 950, 160)
FIGS["fc-fixit"] = cls("first-cut DCD：Open repair ticket", {
    "h": (30, 120, "TicketHandler", [""], [""], "«controller»"),
    "c": (240, 50, "Customer", ["-customerID: String", "-name: String", "-phone: String", "-email: String"], [], None),
    "t": (470, 50, "Ticket", ["-ticketNo: String", "-openDate: Date", "-status: String"], [], None),
    "l": (690, 50, "TicketLine", ["-deviceModel: String", "-agreedPrice: Double"], [], None),
    "s": (240, 220, "Service", ["-serviceCode: String", "-serviceName: String", "-price: Double", "-partsLeft: Integer"], [], None)},
    [("h", "c", "", "", "nav"), ("h", "s", "", "", "nav"), ("c", "t", "", "", "nav"), ("t", "l", "", "", "nav")])


def ds_fixit(level):
    parts = [("k", "Clerk", "actor"), ("v", ":TicketPage", "view"), ("h", ":TicketHandler", "ctrl")]
    objs = [("c", "aCust:Customer", "new"), ("cd", ":CustomerDA", "da"), ("t", "aTicket:Ticket", "new"), ("td", ":TicketDA", "da"),
            ("s", "aServ:Service", "new"), ("sd", ":ServiceDA", "da"), ("l", "aLine:TicketLine", "new"), ("ld", ":TicketLineDA", "da")]
    st = [("msg", "k", "v", "openTicket(customerID)"), ("msg", "v", "h", "openTicket(customerID)")]
    if level == 1:
        return parts + objs[:1], st + [("new", "h", "c", "aCust:=createCustomer(customerID)"), ("ret", "c", "h", "name"), ("ret", "h", "v", "name"), ("ret", "v", "k", "name")]
    st += [("new", "h", "c", "aCust:=createCustomer(customerID)"), ("msg", "c", "cd", "getCustomerInfo(customerID)"), ("ret", "cd", "c", "name, phone")]
    if level == 2:
        return parts + objs[:2], st + [("ret", "c", "h", "name"), ("ret", "h", "v", "name"), ("ret", "v", "k", "name")]
    st += [("msg", "h", "c", "addTicket()"), ("new", "c", "t", "aTicket:=createTicket(customerID)"), ("msg", "t", "td", "insertTicket(aTicket)"), ("ret", "td", "t", "ticketNo"),
           ("ret", "t", "c", "ticketNo"), ("ret", "c", "h", "name, ticketNo"), ("ret", "h", "v", "name, ticketNo"), ("ret", "v", "k", "name, ticketNo"),
           ("loop", "for each device"), ("msg", "k", "v", "addDevice(serviceCode, deviceModel)"), ("msg", "v", "h", "addDevice(serviceCode, deviceModel)"),
           ("new", "h", "s", "aServ:=createService(serviceCode)"), ("msg", "s", "sd", "getServiceInfo(serviceCode)"), ("ret", "sd", "s", "serviceName, price, partsLeft"), ("ret", "s", "h", "serviceName, price, partsLeft"),
           ("alt", "partsLeft = 0"), ("ret", "h", "v", "\"out of parts\""), ("ret", "v", "k", "\"out of parts\""),
           ("else", "else"), ("msg", "h", "c", "addLine(serviceCode, deviceModel, price)"), ("msg", "c", "t", "addLine(serviceCode, deviceModel, price)"),
           ("new", "t", "l", "aLine:=createTicketLine(ticketNo, serviceCode, deviceModel, price)"), ("msg", "l", "ld", "insertTicketLine(aLine)"), ("ret", "ld", "l", "confirmation"),
           ("msg", "h", "s", "usePart()"), ("msg", "s", "sd", "updateService(aServ)"), ("ret", "sd", "s", "confirmation"),
           ("ret", "h", "v", "serviceName, price"), ("ret", "v", "k", "serviceName, price"), ("end",), ("end",)]
    return parts + objs, st


FIGS["ds-1"] = seq("第一步：输入从人走到控制器，控制器新建起点对象", *ds_fixit(1))
FIGS["ds-2"] = seq("第二步：对象去找自己的 DA 拿资料", *ds_fixit(2))
FIGS["ds-fixit"] = seq("完整的 design SSD：Open repair ticket", *ds_fixit(3))
FIGS["cdc-fixit"] = cls("complete DCD：Open repair ticket", {
    "h": (30, 130, "TicketHandler", [""], ["+openTicket(customerID)", "+addDevice(serviceCode, deviceModel)"], "«controller»"),
    "c": (330, 50, "Customer", ["-customerID: String", "-name: String", "-phone: String", "-email: String"], ["+createCustomer(customerID)", "+addTicket()", "+addLine(serviceCode, deviceModel, price)"], None),
    "t": (650, 50, "Ticket", ["-ticketNo: String", "-openDate: Date", "-status: String"], ["+createTicket(customerID)", "+addLine(serviceCode, deviceModel, price)"], None),
    "l": (650, 260, "TicketLine", ["-deviceModel: String", "-agreedPrice: Double"], ["+createTicketLine(…)"], None),
    "s": (330, 280, "Service", ["-serviceCode: String", "-serviceName: String", "-price: Double", "-partsLeft: Integer"], ["+createService(serviceCode)", "+usePart()"], None)},
    [("h", "c", "", "", "nav"), ("h", "s", "", "", "nav"), ("c", "t", "", "", "nav"), ("t", "l", "", "", "nav")])

# ------------------------------------------------ 练习：SnapRent 相机出租
FIGS["snap-uc"] = uc("SnapRent 的用例图（题目给的）", "SnapRent System", {"c": (60, 110, "Counter staff"), "m": (560, 130, "Manager")},
    {"r": (240, 90, "Register member"), "o": (240, 160, "Rent equipment"), "k": (240, 230, "Return equipment"), "v": (430, 160, "View overdue list")},
    [("c", "r"), ("c", "o"), ("c", "k"), ("m", "v")], w=620)
FIGS["snap-ad"] = act("参考答案：Rent equipment 活动图", ["Counter staff", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Scan member card, enter deposit"), "a2": (1, 1, "act", "Show name and phone; open a new rental"),
    "b1": (0, 2, "bar", "For each piece"), "a3": (0, 3, "act", "Scan equipment ID and enter due date"), "a4": (1, 3, "act", "Check status"), "d": (1, 4, "dec", ""),
    "a5": (1.27, 5, "act", "Show warning"), "a6": (1.75, 5, "act", "Show brand, model, daily rate"), "a7": (1.75, 6, "act", "Add a rental line"), "a8": (1.75, 7, "act", "Mark piece as rented"),
    "b2": (1, 8, "bar", "End for each"), "e": (1, 9, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "b1", ""), ("b1", "a3", ""), ("a3", "a4", ""), ("a4", "d", ""), ("d", "a5", "[not available]"), ("d", "a6", "[available]"),
     ("a6", "a7", ""), ("a7", "a8", ""), ("a5", "b2", ""), ("a8", "b2", ""), ("b2", "e", "")], [280, 400])
FIGS["snap-cd"] = cls("参考答案：SnapRent 领域类图", {
    "m": (30, 50, "Member", ["memberID", "name", "phone", "email", "address"], None, None),
    "r": (250, 50, "Rental", ["rentalNo", "rentalDate", "deposit"], None, None),
    "l": (250, 210, "RentalLine", ["dueDate", "returnDate", "lateFee"], None, None),
    "e": (480, 195, "Equipment", ["equipmentID", "brand", "model", "category", "dailyRate", "status"], None, None)},
    [("m", "r", "1", "0..*", "assoc", "makes"), ("r", "l", "1", "1..*", "assoc", "contains"), ("l", "e", "0..*", "1", "assoc", "is for")], w=620)
FIGS["snap-ssd"] = seq("Rent equipment 的分析 SSD（题目给的）", [("c", "Counter staff", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "startRental(memberID, deposit)"), ("ret", "s", "c", "name, phone, rentalNo"), ("loop", "for each piece"),
    ("msg", "c", "s", "rentEquipment(equipmentID, dueDate)"), ("alt", "status not \"available\""), ("ret", "s", "c", "warning"), ("else", "else"), ("ret", "s", "c", "brand, model, dailyRate"), ("end",), ("end",)], left=60)
FIGS["snap-fc"] = cls("参考答案：Rent equipment first-cut DCD", {
    "h": (30, 130, "RentHandler", [""], [""], "«controller»"),
    "m": (230, 50, "Member", ["-memberID: String", "-name: String", "-phone: String", "-email: String", "-address: String"], [], None),
    "r": (440, 50, "Rental", ["-rentalNo: String", "-rentalDate: Date", "-deposit: Double"], [], None),
    "l": (650, 50, "RentalLine", ["-dueDate: Date", "-returnDate: Date", "-lateFee: Double"], [], None),
    "e": (230, 240, "Equipment", ["-equipmentID: String", "-brand: String", "-model: String", "-category: String", "-dailyRate: Double", "-status: String"], [], None)},
    [("h", "m", "", "", "nav"), ("h", "e", "", "", "nav"), ("m", "r", "", "", "nav"), ("r", "l", "", "", "nav")])
FIGS["snap-ds"] = seq("参考答案：Rent equipment design SSD", [
    ("k", "Counter staff", "actor"), ("v", ":RentPage", "view"), ("h", ":RentHandler", "ctrl"), ("m", "aM:Member", "new"), ("md", ":MemberDA", "da"), ("r", "aR:Rental", "new"), ("rd", ":RentalDA", "da"),
    ("e", "aE:Equipment", "new"), ("ed", ":EquipmentDA", "da"), ("l", "aRL:RentalLine", "new"), ("ld", ":RentalLineDA", "da")], [
    ("msg", "k", "v", "startRental(memberID, deposit)"), ("msg", "v", "h", "startRental(memberID, deposit)"), ("new", "h", "m", "aM:=createMember(memberID)"), ("msg", "m", "md", "getMemberInfo(memberID)"), ("ret", "md", "m", "name, phone"),
    ("msg", "h", "m", "openRental(deposit)"), ("new", "m", "r", "aR:=createRental(memberID, deposit)"), ("msg", "r", "rd", "insertRental(aR)"), ("ret", "rd", "r", "rentalNo"), ("ret", "r", "m", "rentalNo"),
    ("ret", "m", "h", "name, phone, rentalNo"), ("ret", "h", "v", "name, phone, rentalNo"), ("ret", "v", "k", "name, phone, rentalNo"),
    ("loop", "for each piece"), ("msg", "k", "v", "rentEquipment(equipmentID, dueDate)"), ("msg", "v", "h", "rentEquipment(equipmentID, dueDate)"),
    ("new", "h", "e", "aE:=createEquipment(equipmentID)"), ("msg", "e", "ed", "getEquipmentInfo(equipmentID)"), ("ret", "ed", "e", "brand, model, dailyRate, status"), ("ret", "e", "h", "brand, model, dailyRate, status"),
    ("alt", "status not \"available\""), ("ret", "h", "v", "warning"), ("ret", "v", "k", "warning"), ("else", "else"),
    ("msg", "h", "m", "addRentalLine(equipmentID, dueDate)"), ("msg", "m", "r", "addRentalLine(equipmentID, dueDate)"), ("new", "r", "l", "aRL:=createRentalLine(rentalNo, equipmentID, dueDate)"), ("msg", "l", "ld", "insertRentalLine(aRL)"), ("ret", "ld", "l", "confirmation"),
    ("msg", "h", "e", "markRented()"), ("msg", "e", "ed", "updateEquipment(aE)"), ("ret", "ed", "e", "confirmation"),
    ("ret", "h", "v", "brand, model, dailyRate"), ("ret", "v", "k", "brand, model, dailyRate"), ("end",), ("end",)])
FIGS["snap-cdc"] = cls("参考答案：Rent equipment complete DCD", {
    "h": (30, 150, "RentHandler", [""], ["+startRental(memberID, deposit)", "+rentEquipment(equipmentID, dueDate)"], "«controller»"),
    "m": (330, 50, "Member", ["-memberID: String", "-name: String", "-phone: String", "-email: String", "-address: String"], ["+createMember(memberID)", "+openRental(deposit)", "+addRentalLine(equipmentID, dueDate)"], None),
    "r": (640, 50, "Rental", ["-rentalNo: String", "-rentalDate: Date", "-deposit: Double"], ["+createRental(memberID, deposit)", "+addRentalLine(equipmentID, dueDate)"], None),
    "l": (640, 270, "RentalLine", ["-dueDate: Date", "-returnDate: Date", "-lateFee: Double"], ["+createRentalLine(…)"], None),
    "e": (330, 290, "Equipment", ["-equipmentID: String", "-brand: String", "-model: String", "-category: String", "-dailyRate: Double", "-status: String"], ["+createEquipment(equipmentID)", "+markRented()"], None)},
    [("h", "m", "", "", "nav"), ("h", "e", "", "", "nav"), ("m", "r", "", "", "nav"), ("r", "l", "", "", "nav")])

FIGS["ret-ssd"] = seq("Return equipment 的分析 SSD（题目给的）", [("c", "Counter staff", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "returnEquipment(equipmentID)"), ("ret", "s", "c", "returnDate, lateFee")], left=60)
FIGS["ret-fc"] = cls("参考答案：Return equipment first-cut DCD", {
    "h": (30, 60, "ReturnHandler", [""], [""], "«controller»"),
    "l": (230, 50, "RentalLine", ["-dueDate: Date", "-returnDate: Date", "-lateFee: Double"], [], None),
    "e": (460, 50, "Equipment", ["-equipmentID: String", "-brand: String", "-model: String", "-category: String", "-dailyRate: Double", "-status: String"], [], None)},
    [("h", "l", "", "", "nav"), ("l", "e", "", "", "nav")])
FIGS["ret-ds"] = seq("参考答案：Return equipment design SSD", [
    ("k", "Counter staff", "actor"), ("v", ":ReturnPage", "view"), ("h", ":ReturnHandler", "ctrl"), ("l", "aRL:RentalLine", "new"), ("ld", ":RentalLineDA", "da"), ("e", "aE:Equipment", "new"), ("ed", ":EquipmentDA", "da")], [
    ("msg", "k", "v", "returnEquipment(equipmentID)"), ("msg", "v", "h", "returnEquipment(equipmentID)"),
    ("new", "h", "l", "aRL:=createRentalLine(equipmentID)"), ("msg", "l", "ld", "getOpenLine(equipmentID)"), ("ret", "ld", "l", "dueDate"),
    ("new", "l", "e", "aE:=createEquipment(equipmentID)"), ("msg", "e", "ed", "getEquipmentInfo(equipmentID)"), ("ret", "ed", "e", "dailyRate"), ("ret", "e", "l", "dailyRate"),
    ("msg", "h", "l", "recordReturn()"), ("msg", "l", "ld", "updateRentalLine(aRL)"), ("ret", "ld", "l", "confirmation"),
    ("msg", "l", "e", "markAvailable()"), ("msg", "e", "ed", "updateEquipment(aE)"), ("ret", "ed", "e", "confirmation"),
    ("ret", "l", "h", "returnDate, lateFee"), ("ret", "h", "v", "returnDate, lateFee"), ("ret", "v", "k", "returnDate, lateFee")])
FIGS["ret-cdc"] = cls("参考答案：Return equipment complete DCD", {
    "h": (30, 60, "ReturnHandler", [""], ["+returnEquipment(equipmentID)"], "«controller»"),
    "l": (300, 50, "RentalLine", ["-dueDate: Date", "-returnDate: Date", "-lateFee: Double"], ["+createRentalLine(equipmentID)", "+recordReturn()"], None),
    "e": (590, 50, "Equipment", ["-equipmentID: String", "-brand: String", "-model: String", "-category: String", "-dailyRate: Double", "-status: String"], ["+createEquipment(equipmentID)", "+markAvailable()"], None)},
    [("h", "l", "", "", "nav"), ("l", "e", "", "", "nav")])

# ------------------------------------------------ 小练习的图
FIGS["q-gym-ad"] = act("参考答案：Register member 活动图", ["Receptionist", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Enter name, phone and plan"), "a2": (1, 1, "act", "Check whether phone is registered"), "d": (1, 2, "dec", ""),
    "a3": (1.27, 3, "act", "Show existing member ID"), "a4": (1.75, 3, "act", "Create member, give member ID"), "a5": (1.75, 4, "act", "Print member card"), "m": (1, 5, "dec", ""), "e": (1, 6, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "d", ""), ("d", "a3", "[registered]"), ("d", "a4", "[new]"), ("a4", "a5", ""), ("a3", "m", "", "D"), ("a5", "m", "", "D"), ("m", "e", "")], [280, 400])
FIGS["q-clinic-cd"] = cls("参考答案：诊所领域类图", {
    "p": (30, 60, "Patient", ["patientID", "name", "phone", "allergy"], None, None), "v": (250, 60, "Visit", ["visitDate", "startTime", "diagnosis"], None, None), "d": (470, 60, "Doctor", ["doctorID", "name", "specialty"], None, None),
    "m": (250, 220, "Medicine", ["medCode", "medName", "unitPrice"], None, None), "x": (430, 235, "Prescription", ["dosage", "days"], None, None)},
    [("p", "v", "1", "0..*", "assoc", "makes"), ("v", "d", "0..*", "1", "assoc", "seen by"), ("v", "m", "0..*", "0..*", "assoc", ""), ("x", "v|m", "", "", "link")], w=600)
FIGS["q-ship-ssd"] = seq("参考答案：Send parcels 分析 SSD", [("c", "Clerk", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "startShipment(senderPhone)"), ("ret", "s", "c", "senderName, address"), ("loop", "for each parcel"), ("msg", "c", "s", "addParcel(weight, destination)"), ("ret", "s", "c", "parcelNo, price"),
    ("end",), ("msg", "c", "s", "finishShipment(paymentMethod)"), ("ret", "s", "c", "totalPrice, receiptNo")], left=60)
FIGS["q-reg-fc"] = cls("参考答案：Register customer first-cut DCD", {
    "h": (30, 60, "RegisterHandler", [""], [""], "«controller»"), "c": (240, 50, "Customer", ["-customerID: String", "-name: String", "-phone: String", "-email: String"], [], None),
    "a": (460, 50, "Address", ["-street: String", "-district: String", "-city: String"], [], None)}, [("h", "c", "", "", "nav"), ("c", "a", "", "", "nav")])
FIGS["q-reg-ds"] = seq("参考答案：Register customer design SSD", [
    ("k", "Clerk", "actor"), ("v", ":RegisterPage", "view"), ("h", ":RegisterHandler", "ctrl"), ("c", "aC:Customer", "new"), ("cd", ":CustomerDA", "da"), ("a", "aA:Address", "new"), ("ad", ":AddressDA", "da")], [
    ("msg", "k", "v", "registerCustomer(name, phone, email, address)"), ("msg", "v", "h", "registerCustomer(name, phone, email, address)"),
    ("new", "h", "c", "aC:=createCustomer(name, phone, email, address)"), ("msg", "c", "cd", "insertCustomer(aC)"), ("ret", "cd", "c", "customerID"),
    ("new", "c", "a", "aA:=createAddress(customerID, address)"), ("msg", "a", "ad", "insertAddress(aA)"), ("ret", "ad", "a", "confirmation"),
    ("ret", "c", "h", "customerID"), ("ret", "h", "v", "customerID"), ("ret", "v", "k", "customerID")])

# ------------------------------------------------ 模考 1：KitchenLab 烹饪学校
FIGS["m1-uc"] = uc("Figure 1：KitchenLab 用例图（题目给的）", "KitchenLab System", {"r": (60, 100, "Receptionist"), "m": (640, 90, "Manager"), "c": (640, 220, "Chef")},
    {"a": (240, 80, "Register member"), "b": (240, 145, "Enroll in classes"), "p": (240, 210, "Pay for enrollments"), "s": (460, 80, "Schedule sessions"), "t": (460, 145, "Print income report"), "k": (460, 215, "Check in members"), "x": (460, 275, "Close check-in")},
    [("r", "a"), ("r", "b"), ("r", "p"), ("m", "s"), ("m", "t"), ("c", "k"), ("c", "x")], w=700)
FIGS["m1-ad1"] = act("参考答案 Q1(a)：Register member", ["Receptionist", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Enter name, phone, e-mail and date of birth"), "a2": (1, 1, "act", "Check whether phone is registered"), "d": (1, 2, "dec", ""),
    "a3": (1.27, 3, "act", "Show existing member ID"), "a4": (1.75, 3, "act", "Create member, give member ID"), "a5": (1.75, 4, "act", "Print membership card"), "m": (1, 5, "dec", ""), "e": (1, 6, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "d", ""), ("d", "a3", "[registered]"), ("d", "a4", "[new]"), ("a4", "a5", ""), ("a3", "m", "", "D"), ("a5", "m", "", "D"), ("m", "e", "")], [290, 400])
FIGS["m1-ad2"] = act("参考答案 Q1(b)：Enroll in classes", ["Receptionist", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Scan membership card"), "a2": (1, 1, "act", "Show member's name and phone"), "b1": (0, 2, "bar", "For each session"),
    "a3": (0, 3, "act", "Enter session ID"), "a4": (1, 3, "act", "Show course title, date, start time, seats left"), "d": (1, 4, "dec", ""),
    "a5": (1.27, 5, "act", "Show \"session full\""), "a6": (1.75, 5, "act", "Record enrollment (today, booked)"), "a7": (1.75, 6, "act", "Reduce seats left by one"), "b2": (1, 7, "bar", "End for each"), "e": (1, 8, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "b1", ""), ("b1", "a3", ""), ("a3", "a4", ""), ("a4", "d", ""), ("d", "a5", "[session full]"), ("d", "a6", "[seats left]"), ("a6", "a7", ""), ("a5", "b2", ""), ("a7", "b2", ""), ("b2", "e", "")], [280, 400])
FIGS["m1-cd"] = cls("参考答案 Q2：KitchenLab 领域类图", {
    "m": (30, 60, "Member", ["memberID", "name", "phone", "email", "dateOfBirth"], None, None),
    "s": (390, 60, "ClassSession", ["sessionID", "date", "startTime", "room", "seatsLeft"], None, None),
    "c": (610, 50, "Course", ["courseCode", "title", "cuisineType", "level", "fee"], None, None),
    "h": (610, 230, "Chef", ["chefID", "name", "specialty"], None, None),
    "e": (205, 220, "Enrollment", ["enrollDate", "status"], None, None),
    "p": (205, 350, "Payment", ["paymentNo", "paymentDate", "totalAmount", "method"], None, None)},
    [("m", "s", "0..*", "0..*", "assoc", ""), ("e", "m|s", "", "", "link"), ("s", "c", "0..*", "1", "assoc", "runs"), ("s", "h", "0..*", "1", "assoc", "taught by", [(456, 280)]), ("e", "p", "1..*", "1", "assoc", "paid by")], w=740)
FIGS["m1-ssd"] = seq("Enroll in classes 的分析 SSD", [("c", "Receptionist", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "verifyMember(memberID)"), ("ret", "s", "c", "name, phone"), ("loop", "for each session"), ("msg", "c", "s", "enrollSession(sessionID)"), ("ret", "s", "c", "title, date, startTime, seatsLeft"),
    ("alt", "seatsLeft = 0"), ("ret", "s", "c", "\"session full\""), ("else", "else"), ("ret", "s", "c", "confirmation"), ("end",), ("end",)], left=60)
FIGS["m1-fc"] = cls("参考答案 Q3：Enroll in classes first-cut DCD", {
    "h": (30, 140, "EnrollHandler", [""], [""], "«controller»"),
    "m": (240, 50, "Member", ["-memberID: String", "-name: String", "-phone: String", "-email: String", "-dateOfBirth: Date"], [], None),
    "e": (470, 60, "Enrollment", ["-enrollDate: Date", "-status: String"], [], None),
    "s": (240, 230, "ClassSession", ["-sessionID: String", "-date: Date", "-startTime: Time", "-room: String", "-seatsLeft: Integer"], [], None),
    "c": (470, 230, "Course", ["-courseCode: String", "-title: String", "-cuisineType: String", "-level: String", "-fee: Double"], [], None)},
    [("h", "m", "", "", "nav"), ("h", "s", "", "", "nav"), ("m", "e", "", "", "nav"), ("s", "c", "", "", "nav")])
FIGS["m1-ds"] = seq("参考答案 Q4：Enroll in classes design SSD", [
    ("k", "Receptionist", "actor"), ("v", ":EnrollPage", "view"), ("h", ":EnrollHandler", "ctrl"), ("m", "aM:Member", "new"), ("md", ":MemberDA", "da"), ("s", "aS:ClassSession", "new"), ("sd", ":ClassSessionDA", "da"),
    ("c", "aC:Course", "new"), ("cd", ":CourseDA", "da"), ("e", "aE:Enrollment", "new"), ("ed", ":EnrollmentDA", "da")], [
    ("msg", "k", "v", "verifyMember(memberID)"), ("msg", "v", "h", "verifyMember(memberID)"), ("new", "h", "m", "aM:=createMember(memberID)"), ("msg", "m", "md", "getMemberInfo(memberID)"), ("ret", "md", "m", "name, phone"),
    ("ret", "m", "h", "name, phone"), ("ret", "h", "v", "name, phone"), ("ret", "v", "k", "name, phone"),
    ("loop", "for each session"), ("msg", "k", "v", "enrollSession(sessionID)"), ("msg", "v", "h", "enrollSession(sessionID)"), ("new", "h", "s", "aS:=createClassSession(sessionID)"), ("msg", "s", "sd", "getSessionInfo(sessionID)"), ("ret", "sd", "s", "date, startTime, seatsLeft, courseCode"),
    ("new", "s", "c", "aC:=createCourse(courseCode)"), ("msg", "c", "cd", "getCourseInfo(courseCode)"), ("ret", "cd", "c", "title"), ("ret", "c", "s", "title"), ("ret", "s", "h", "title, date, startTime, seatsLeft"),
    ("ret", "h", "v", "title, date, startTime, seatsLeft"), ("ret", "v", "k", "title, date, startTime, seatsLeft"),
    ("alt", "seatsLeft = 0"), ("ret", "h", "v", "\"session full\""), ("ret", "v", "k", "\"session full\""), ("else", "else"),
    ("msg", "h", "m", "addEnrollment(sessionID)"), ("new", "m", "e", "aE:=createEnrollment(memberID, sessionID)"), ("msg", "e", "ed", "insertEnrollment(aE)"), ("ret", "ed", "e", "confirmation"),
    ("msg", "h", "s", "reduceSeat()"), ("msg", "s", "sd", "updateSession(aS)"), ("ret", "sd", "s", "confirmation"), ("ret", "h", "v", "confirmation"), ("ret", "v", "k", "confirmation"), ("end",), ("end",)])
FIGS["m1-cdc"] = cls("加做题参考答案：Enroll in classes complete DCD", {
    "h": (30, 160, "EnrollHandler", [""], ["+verifyMember(memberID)", "+enrollSession(sessionID)"], "«controller»"),
    "m": (270, 50, "Member", ["-memberID: String", "-name: String", "-phone: String", "-email: String", "-dateOfBirth: Date"], ["+createMember(memberID)", "+addEnrollment(sessionID)"], None),
    "e": (560, 60, "Enrollment", ["-enrollDate: Date", "-status: String"], ["+createEnrollment(memberID, sessionID)"], None),
    "s": (270, 270, "ClassSession", ["-sessionID: String", "-date: Date", "-startTime: Time", "-room: String", "-seatsLeft: Integer"], ["+createClassSession(sessionID)", "+reduceSeat()"], None),
    "c": (560, 270, "Course", ["-courseCode: String", "-title: String", "-cuisineType: String", "-level: String", "-fee: Double"], ["+createCourse(courseCode)"], None)},
    [("h", "m", "", "", "nav"), ("h", "s", "", "", "nav"), ("m", "e", "", "", "nav"), ("s", "c", "", "", "nav")])

# ------------------------------------------------ 模考 2：PawHome 动物收容所
FIGS["m2-uc"] = uc("Figure 1：PawHome 用例图（题目给的）", "PawHome System", {"r": (60, 110, "Shelter staff"), "m": (640, 90, "Manager"), "c": (640, 200, "Vet")},
    {"a": (240, 80, "Register adopter"), "b": (240, 150, "Adopt pets"), "p": (240, 220, "Add pet"), "t": (460, 110, "Print adoption report"), "k": (460, 210, "Record vaccination")},
    [("r", "a"), ("r", "b"), ("r", "p"), ("m", "t"), ("c", "k")], w=700)
FIGS["m2-ad1"] = act("参考答案 Q1(a)：Register adopter", ["Shelter staff", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Enter name, phone, e-mail, address, date of birth, home type"), "a2": (1, 1, "act", "Check age"), "d": (1, 2, "dec", ""),
    "a3": (1.27, 3, "act", "Show message"), "a4": (1.75, 3, "act", "Create adopter, give adopter ID"), "a5": (1.75, 4, "act", "Print adopter card"), "m": (1, 5, "dec", ""), "e": (1, 6, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "d", ""), ("d", "a3", "[under 18]"), ("d", "a4", "[18 or over]"), ("a4", "a5", ""), ("a3", "m", "", "D"), ("a5", "m", "", "D"), ("m", "e", "")], [290, 400])
FIGS["m2-ad2"] = act("参考答案 Q1(b)：Adopt pets", ["Shelter staff", "System"], {
    "s": (0, 0, "start", ""), "a1": (0, 1, "act", "Scan adopter card"), "a2": (1, 1, "act", "Show adopter's name and phone"), "b1": (0, 2, "bar", "For each pet"),
    "a3": (0, 3, "act", "Enter pet ID"), "a4": (1, 3, "act", "Show name, species, fee, last vaccination date"), "d": (1, 4, "dec", ""),
    "a5": (1.27, 5, "act", "Show \"not available\""), "a6": (1.75, 5, "act", "Record adoption, show adoption number"), "a7": (1.75, 6, "act", "Change status to adopted"), "b2": (1, 7, "bar", "End for each"), "e": (1, 8, "end", "")},
    [("s", "a1", ""), ("a1", "a2", ""), ("a2", "b1", ""), ("b1", "a3", ""), ("a3", "a4", ""), ("a4", "d", ""), ("d", "a5", "[not available]"), ("d", "a6", "[available]"), ("a6", "a7", ""), ("a5", "b2", ""), ("a7", "b2", ""), ("b2", "e", "")], [280, 420])
FIGS["m2-cd"] = cls("参考答案 Q2：PawHome 领域类图", {
    "a": (30, 60, "Adopter", ["adopterID", "name", "phone", "email", "address", "dateOfBirth", "homeType"], None, None),
    "d": (250, 60, "Adoption", ["adoptionNo", "adoptionDate", "fee"], None, None),
    "p": (470, 50, "Pet", ["petID", "name", "species", "breed", "age", "gender", "fee", "status"], None, None),
    "k": (690, 70, "Kennel", ["kennelNo", "size", "building"], None, None),
    "v": (460, 280, "Vaccination", ["vaccineName", "date"], None, None),
    "t": (690, 275, "Vet", ["vetID", "name", "clinicPhone"], None, None)},
    [("a", "d", "1", "0..*", "assoc", "makes"), ("d", "p", "0..1", "1", "assoc", "is for"), ("p", "k", "0..3", "1", "assoc", "kept in"), ("p", "v", "1", "0..*", "assoc", "receives"), ("v", "t", "0..*", "1", "assoc", "given by")], w=820)
FIGS["m2-ssd"] = seq("Adopt pets 的分析 SSD", [("c", "Shelter staff", "actor"), ("s", ":System", "sys")], [
    ("msg", "c", "s", "verifyAdopter(adopterID)"), ("ret", "s", "c", "name, phone"), ("loop", "for each pet"), ("msg", "c", "s", "adoptPet(petID)"), ("ret", "s", "c", "name, species, fee, lastVaccinationDate"),
    ("alt", "status not \"available\""), ("ret", "s", "c", "\"not available\""), ("else", "else"), ("ret", "s", "c", "adoptionNo"), ("end",), ("end",)], left=60)
FIGS["m2-fc"] = cls("参考答案 Q3：Adopt pets first-cut DCD", {
    "h": (30, 150, "AdoptHandler", [""], [""], "«controller»"),
    "a": (240, 50, "Adopter", ["-adopterID: String", "-name: String", "-phone: String", "-email: String", "-address: String", "-dateOfBirth: Date", "-homeType: String"], [], None),
    "d": (480, 60, "Adoption", ["-adoptionNo: String", "-adoptionDate: Date", "-fee: Double"], [], None),
    "p": (240, 265, "Pet", ["-petID: String", "-name: String", "-species: String", "-breed: String", "-age: Integer", "-gender: String", "-fee: Double", "-status: String"], [], None),
    "v": (480, 290, "Vaccination", ["-vaccineName: String", "-date: Date"], [], None)},
    [("h", "a", "", "", "nav"), ("h", "p", "", "", "nav"), ("a", "d", "", "", "nav"), ("p", "v", "", "", "nav")])
FIGS["m2-ds"] = seq("参考答案 Q4：Adopt pets design SSD", [
    ("k", "Shelter staff", "actor"), ("v", ":AdoptPage", "view"), ("h", ":AdoptHandler", "ctrl"), ("a", "aA:Adopter", "new"), ("ad", ":AdopterDA", "da"), ("p", "aP:Pet", "new"), ("pd", ":PetDA", "da"),
    ("c", "aV:Vaccination", "new"), ("cd", ":VaccinationDA", "da"), ("d", "aD:Adoption", "new"), ("dd", ":AdoptionDA", "da")], [
    ("msg", "k", "v", "verifyAdopter(adopterID)"), ("msg", "v", "h", "verifyAdopter(adopterID)"), ("new", "h", "a", "aA:=createAdopter(adopterID)"), ("msg", "a", "ad", "getAdopterInfo(adopterID)"), ("ret", "ad", "a", "name, phone"),
    ("ret", "a", "h", "name, phone"), ("ret", "h", "v", "name, phone"), ("ret", "v", "k", "name, phone"),
    ("loop", "for each pet"), ("msg", "k", "v", "adoptPet(petID)"), ("msg", "v", "h", "adoptPet(petID)"), ("new", "h", "p", "aP:=createPet(petID)"), ("msg", "p", "pd", "getPetInfo(petID)"), ("ret", "pd", "p", "name, species, fee, status"),
    ("new", "p", "c", "aV:=createVaccination(petID)"), ("msg", "c", "cd", "getLastVaccination(petID)"), ("ret", "cd", "c", "date"), ("ret", "c", "p", "lastVaccinationDate"), ("ret", "p", "h", "name, species, fee, status, lastVaccinationDate"),
    ("ret", "h", "v", "name, species, fee, lastVaccinationDate"), ("ret", "v", "k", "name, species, fee, lastVaccinationDate"),
    ("alt", "status not \"available\""), ("ret", "h", "v", "\"not available\""), ("ret", "v", "k", "\"not available\""), ("else", "else"),
    ("msg", "h", "a", "addAdoption(petID, fee)"), ("new", "a", "d", "aD:=createAdoption(adopterID, petID, fee)"), ("msg", "d", "dd", "insertAdoption(aD)"), ("ret", "dd", "d", "adoptionNo"), ("ret", "d", "a", "adoptionNo"), ("ret", "a", "h", "adoptionNo"),
    ("msg", "h", "p", "markAdopted()"), ("msg", "p", "pd", "updatePet(aP)"), ("ret", "pd", "p", "confirmation"), ("ret", "h", "v", "adoptionNo"), ("ret", "v", "k", "adoptionNo"), ("end",), ("end",)])
FIGS["m2-cdc"] = cls("参考答案 Q5：Adopt pets complete DCD", {
    "h": (30, 170, "AdoptHandler", [""], ["+verifyAdopter(adopterID)", "+adoptPet(petID)"], "«controller»"),
    "a": (270, 50, "Adopter", ["-adopterID: String", "-name: String", "-phone: String", "-email: String", "-address: String", "-dateOfBirth: Date", "-homeType: String"], ["+createAdopter(adopterID)", "+addAdoption(petID, fee)"], None),
    "d": (560, 60, "Adoption", ["-adoptionNo: String", "-adoptionDate: Date", "-fee: Double"], ["+createAdoption(adopterID, petID, fee)"], None),
    "p": (270, 300, "Pet", ["-petID: String", "-name: String", "-species: String", "-breed: String", "-age: Integer", "-gender: String", "-fee: Double", "-status: String"], ["+createPet(petID)", "+markAdopted()"], None),
    "v": (560, 320, "Vaccination", ["-vaccineName: String", "-date: Date"], ["+createVaccination(petID)"], None)},
    [("h", "a", "", "", "nav"), ("h", "p", "", "", "nav"), ("a", "d", "", "", "nav"), ("p", "v", "", "", "nav")])
