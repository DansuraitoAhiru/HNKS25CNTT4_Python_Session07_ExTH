raw_data = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n==== HỆ THỐNG XỬ LÝ THÀNH VIÊN ====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("===================================")
    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            print(f"Chuỗi dữ liệu gốc: {raw_data}")
        case "2":
            infos = raw_data.split(";")

            full_name = infos[0].strip().title()
            birth_year = infos[1].strip()

            age = 2026 - int(birth_year)

            print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]")
            print(f"Họ và tên: {full_name}")
            print(f"Tuổi hiện tại: {age}")

        case "3":
            infos = raw_data.split(";")

            full_name = infos[0].strip().title()
            birth_year = infos[1].strip()

            name_parts = full_name.split(" ")

            first_name = name_parts[0]
            middle_name = name_parts[1]
            last_name = name_parts[-1]

            email = (first_name[0] + middle_name[0] + last_name).lower() + "@company.com"
            member_id = last_name.upper() + birth_year[-2:]

            print("\n========== THẺ THÀNH VIÊN MỚI ==========")
            print(f"Họ tên: {full_name}")
            print(f"Mã ID: {member_id}")
            print(f"Email: {email}")
            print("=========================================")
        case "4":
            print("Chương trình đã dừng!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")