print("="*50)
print("     KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI     ")
print("="*50)

choice = ""
while choice != "n":
    # Nhập mã nhân viên
    while True:
        employee_id = input("Enter Employee ID: ").strip()
        if employee_id == "":
            print("[!] LỖI: Mã nhân viên không được để trống!")
        else:
            break
            
    # Nhập họ tên
    while True:
        employee_name = input("Enter Full Name: ").strip()
        if employee_name == "": 
            print("[!] LỖI: Họ tên không được để trống!")
        else:
            break
            
    # Nhập lương
    while True:
        try:
            employee_salary = float(input("Enter current Salary in VND (Number > 0): ").strip())
            if employee_salary <= 0:  # Lương nên lớn hơn 0
                print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập vào một số hợp lệ!")
            
    # Nhập điểm KPI
    while True:
        try:
            employee_kpi = float(input("Enter Performance Score (1.0 to 5.0): ").strip())
            if 1.0 > employee_kpi or employee_kpi > 5.0:
                print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập vào một số hợp lệ!")
                
    # Nhập năm kinh nghiệm
    while True:
        try:
            employee_year_exp = float(input("Enter Year of Experience (Integer >=0): ").strip())
            if employee_year_exp < 0: 
                print("[!] LỖI: Số năm kinh nghiệm phải lớn hơn hoặc bằng 0!")
            else:
                break
        except ValueError:
            print("[!] LỖI: Vui lòng nhập vào một số hợp lệ!")

    print("="*30)
    print("E-PROFILE CẬP NHẬT")
    print("="*30)
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {employee_salary}")
    print(f"- KPI Score: {employee_kpi}")
    print(f"- Experience: {employee_year_exp}")
    print("\n")
    
    print("="*30)
    print("        IT SYSTEM LOG        ")
    print("="*30)
    print(f"employee_id       |   {type(employee_id)}")
    print(f"employee_name     |   {type(employee_name)}")
    print(f"employee_salary   |   {type(employee_salary)}")
    print(f"employee_kpi      |   {type(employee_kpi)}")
    print(f"employee_year_exp |   {type(employee_year_exp)}")
    print("\n")
    print("-"*30)
    
    choice = input("Do you want to enter another employee? (y/n): ").strip().lower()
    if choice == "n":
        print("Đang tắt Kiosk... Tạm biệt!")