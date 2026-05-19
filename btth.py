while True:
    print("--- BẮT ĐẦU CHƯƠNG TRÌNH ---")
    so_luong_nhan_vien = input("Nhập số lượng nhân viên cần quản lý: ")
    so_luong = int(so_luong_nhan_vien)

    for i in range(so_luong):
        print("----------------------------")
        print("Nhập thông tin cho nhân viên tiếp theo:")
        ten = input("Nhập tên nhân viên: ")
        so_ngay_chuoi = input("Nhập số ngày đi làm: ")
        so_ngay = int(so_ngay_chuoi)
        print(">> Bạn vừa nhập: Nhân viên", ten, "đi làm", so_ngay, "ngày.")

        if so_ngay < 20:
            print("-> Đánh giá: Cần cải thiện chuyên cần")
        else:
            print("-> Đánh giá: Nhân viên chuyên cần tốt")

    print("----------------------------")
    tra_loi = input("Bạn có muốn nhập tiếp cho đợt khác không? (y/n): ")
    
    if tra_loi == "n":
        print("Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!")
        break 