check = "y"
while check == "y" :
    print("--- Cập nhật hồ sơ và đánh giá kpi ---")
    id = "".strip()
    name = "".strip()
    salary = int()
    score = float()
    year = -1
    print()
    print("[Nhập thông tin bệnh nhân]")
    while id == "" or len(id) == 0 :
        id = input("1.enter employee id : ").strip()
        if id == "" or len(id) == 0 :
            print(" Id không được để trống")

    while name == "" or len(name) == 0 :
        name = input("2.enter full name : ").strip()
        if name == "" or len(name) == 0 :
            print(" Tên không được để trống")

    while salary <= 0 : 
        salary = int(input(("3.enter current salary in VND (Number > 0 ) : ")))
        if salary <= 0 :
            print(" [!] Lỗi : Lương không thể là số âm ! Vui lòng nhập lại")

    while score <= 1.0 or score >= 5.0 :
        score = float(input("4.enter performance score(1.0 to 5.0) : "))
        if score <= 1.0 or score >= 5.0 : 
            print(" [!] Lỗi : Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0")

    while year < 0 : 
        year = int(input("enter year of experience (integet >= 0) : "))
        if year < 0 :
            print(" [!] Lỗi : năm không được nhỏ hơn 0")
    print()
    print("--- PROFILE CẬP NHẬT ---")
    print()
    print(f"- ID : {id}")
    print(f"- Name : {name}")
    print(f"- Salary : {salary} VND")
    print(f"- KPI Score : {score} / 5.0")
    print(f"- Experience : {year} year")
    print()
    print("--- IT SYSTEM LOG ---")
    print(f"employee_id          | {type(id)}")
    print(f"employee_name        | {type(id)}")
    print(f"curent_salary        | {type(id)}")
    print(f"performance_score    | {type(id)}")
    print(f"experience_years     | {type(id)}")
    print("------------------------------------")
    check = input("do you want to enter another employee ? (y/n) :")
print("Đang tắt Kiosk...Tạm biệt !")