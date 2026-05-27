name = input("Nhập họ tên: ").strip()
age_raw = input("Nhập tuổi: ").strip()

if not age_raw.isdigit():
    print("LỖI: Tuổi phải là số!")
else:
    age = int(age_raw)
    
    if name == "" or age < 0 or age > 150:
        print("LỖI: Tên không được để trống hoặc Tuổi không hợp lệ (0-150)!")
    else:
        if age < 6:
            result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
        elif age >= 80:
            result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
        else:
            result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tại sảnh."

        print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
        print(f"Bệnh nhân: {name}")
        print(f"Tuổi: {age}")
        print(f"Phân luồng: {result}")