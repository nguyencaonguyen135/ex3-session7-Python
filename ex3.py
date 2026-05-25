raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    print("====================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        case "1":
            print("\n[DỮ LIỆU GỐC TỪ CRM]:")
            print(raw_data)
            
        case "2":
            print("\n" + "="*81)
            print(f"| {'BÁO CÁO NHÂN SỰ ĐÃ CHUẨN HÓA':^77} |")
            print("="*81)
            print(f"| {'Mã NV':<10} | {'Họ và Tên':<25} | {'Số Điện Thoại':<18} | {'Phòng Ban':<12} |")
            print("|" + "-"*12 + "|" + "-"*27 + "|" + "-"*20 + "|" + "-"*14 + "|")
            
            employee_list = raw_data.split("|")
            
            for emp_raw in employee_list:

                fields = emp_raw.split(";")
                emp_id = fields[0].strip().upper()
                full_name = fields[1].strip().title()
                dept = fields[3].strip().upper()
                
                phone_raw = fields[2].strip().replace("-", "")
                if phone_raw.isdigit():
                    phone_formatted = "******" + phone_raw[6:]
                else:
                    phone_formatted = "Invalid Format"
            
                print(f"| {emp_id:<10} | {full_name:<25} | {phone_formatted:<18} | {dept:<12} |")
                
            print("="*81)
            
        case "3":
            search_input = input("\nNhập mã nhân viên cần tìm (Ví dụ: emp-002): ")
            search_id = search_input.strip().upper()
            is_found = False
            
            employee_list = raw_data.split("|")
            for emp_raw in employee_list:
                fields = emp_raw.split(";")
                emp_id = fields[0].strip().upper()
                
                if emp_id == search_id:
                    full_name = fields[1].strip().title()
                    dept = fields[3].strip().upper()
                    phone_raw = fields[2].strip().replace("-", "")
                    phone_formatted = "******" + phone_raw[6:] if phone_raw.isdigit() else "Invalid Format"
                    
                    print(f"\n[KẾT QUẢ TÌM THẤY] Thông tin nhân viên {search_id}:")
                    print(f"- Họ và tên:     {full_name}")
                    print(f"- Số điện thoại: {phone_formatted}")
                    print(f"- Phòng ban:     {dept}")
                    
                    is_found = True
                    break  
            
            if not is_found:
                print(f"\nKhông tìm thấy nhân viên có mã '{search_input}'")
                
        case "4":
            print("\nThoát chương trình. Hẹn gặp lại!")
            break
            
        case _:
            print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")