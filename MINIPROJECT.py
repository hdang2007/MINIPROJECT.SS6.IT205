# ==============================
# HỆ THỐNG QUẢN LÝ KHO
# ==============================

# Khởi tạo tồn kho
laptop = 0
phone = 0
tablet = 0

# Chương trình chính
while True:

    print("\n========== HỆ THỐNG QUẢN LÝ KHO ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát chương trình")

    choice = int(input("Nhập lựa chọn của bạn: "))

    # =====================================
    # 1. XEM BÁO CÁO TỒN KHO
    # =====================================
    if choice == 1:

        print("\n========== BÁO CÁO TỒN KHO ==========")

        print(f"Laptop ({laptop}): ", end="")
        for i in range(laptop):
            print("*", end="")
        print()

        print(f"Phone ({phone}): ", end="")
        for i in range(phone):
            print("*", end="")
        print()

        print(f"Tablet ({tablet}): ", end="")
        for i in range(tablet):
            print("*", end="")
        print()

    # =====================================
    # 2. NHẬP KHO
    # =====================================
    elif choice == 2:

        print("\n----- NHẬP KHO -----")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn sản phẩm: "))

        qty = int(input("Nhập số lượng cần thêm: "))

        # Validation số âm
        while qty < 0:
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            qty = int(input("Nhập lại số lượng: "))

        if product == 1:
            laptop += qty
            print("Nhập Laptop thành công!")

        elif product == 2:
            phone += qty
            print("Nhập Phone thành công!")

        elif product == 3:
            tablet += qty
            print("Nhập Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    # =====================================
    # 3. XUẤT KHO
    # =====================================
    elif choice == 3:

        print("\n----- XUẤT KHO -----")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = int(input("Chọn sản phẩm: "))

        qty = int(input("Nhập số lượng cần xuất: "))

        # Validation số âm
        while qty < 0:
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            qty = int(input("Nhập lại số lượng: "))

        # Xuất Laptop
        if product == 1:
            if qty > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= qty
                print("Xuất Laptop thành công!")

        # Xuất Phone
        elif product == 2:
            if qty > phone:
                print("Không đủ hàng!")
            else:
                phone -= qty
                print("Xuất Phone thành công!")

        # Xuất Tablet
        elif product == 3:
            if qty > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= qty
                print("Xuất Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    # =====================================
    # 4. CẢNH BÁO TỒN KHO THẤP
    # =====================================
    elif choice == 4:

        print("\n========== CẢNH BÁO TỒN KHO ==========")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    # =====================================
    # 5. THOÁT
    # =====================================
    elif choice == 5:
        print("Đã thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")