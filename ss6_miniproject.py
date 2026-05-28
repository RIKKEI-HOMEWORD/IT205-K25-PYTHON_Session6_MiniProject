# ==================================
# HỆ THỐNG QUẢN LÝ KHO
# ==================================

# Khởi tạo tồn kho
qty_laptop = 0
qty_phone = 0
qty_tablet = 0

# ==============================
# MENU CHÍNH
# ==============================
while True:

    print("\n====== MENU QUẢN LÝ KHO ======")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("================================")

    menu_choice = input("Nhập lựa chọn: ")

    # ==========================
    # XEM BÁO CÁO TỒN KHO
    # ==========================
    if menu_choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop ({qty_laptop}): ", end="")
        for i in range(qty_laptop):
            print("*", end="")
        print()

        print(f"Phone ({qty_phone}): ", end="")
        for i in range(qty_phone):
            print("*", end="")
        print()

        print(f"Tablet ({qty_tablet}): ", end="")
        for i in range(qty_tablet):
            print("*", end="")
        print()

    # ==========================
    # NHẬP KHO
    # ==========================
    elif menu_choice == "2":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input(
            "Chọn sản phẩm cần nhập: "
        )

        # Validation số lượng
        while True:

            quantity = input(
                "Nhập số lượng cần thêm: "
            )

            if quantity.isdigit():

                quantity = int(quantity)

                if quantity >= 0:
                    break

            print(
                "Số lượng không hợp lệ, "
                "vui lòng nhập lại!"
            )

        # Cộng tồn kho
        if product_choice == "1":

            qty_laptop += quantity
            print("Nhập kho Laptop thành công!")

        elif product_choice == "2":

            qty_phone += quantity
            print("Nhập kho Phone thành công!")

        elif product_choice == "3":

            qty_tablet += quantity
            print("Nhập kho Tablet thành công!")

        else:

            print("Sản phẩm không hợp lệ!")

    # ==========================
    # XUẤT KHO
    # ==========================
    elif menu_choice == "3":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product_choice = input(
            "Chọn sản phẩm cần xuất: "
        )

        # Validation số lượng
        while True:

            quantity = input(
                "Nhập số lượng cần xuất: "
            )

            if quantity.isdigit():

                quantity = int(quantity)

                if quantity >= 0:
                    break

            print(
                "Số lượng không hợp lệ, "
                "vui lòng nhập lại!"
            )

        # Xuất kho Laptop
        if product_choice == "1":

            if quantity > qty_laptop:

                print("Không đủ hàng!")

            else:

                qty_laptop -= quantity
                print("Xuất kho Laptop thành công!")

        # Xuất kho Phone
        elif product_choice == "2":

            if quantity > qty_phone:

                print("Không đủ hàng!")

            else:

                qty_phone -= quantity
                print("Xuất kho Phone thành công!")

        # Xuất kho Tablet
        elif product_choice == "3":

            if quantity > qty_tablet:

                print("Không đủ hàng!")

            else:

                qty_tablet -= quantity
                print("Xuất kho Tablet thành công!")

        else:

            print("Sản phẩm không hợp lệ!")

    # ==========================
    # CẢNH BÁO TỒN KHO THẤP
    # ==========================
    elif menu_choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if qty_laptop < 10:
            print(
                f"[CẢNH BÁO] Laptop sắp hết "
                f"(Chỉ còn {qty_laptop} sản phẩm)"
            )

        if qty_phone < 10:
            print(
                f"[CẢNH BÁO] Phone sắp hết "
                f"(Chỉ còn {qty_phone} sản phẩm)"
            )

        if qty_tablet < 10:
            print(
                f"[CẢNH BÁO] Tablet sắp hết "
                f"(Chỉ còn {qty_tablet} sản phẩm)"
            )

    # ==========================
    # THOÁT CHƯƠNG TRÌNH
    # ==========================
    elif menu_choice == "5":

        print("Cảm ơn đã sử dụng chương trình!")
        break

    # ==========================
    # MENU KHÔNG HỢP LỆ
    # ==========================
    else:

        print("Lựa chọn không hợp lệ!")