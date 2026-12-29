"""Chương trình menu dòng lệnh nhập lô mã đơn Ahamove. Chạy: python main.py"""
from nhap_lo import make_stock, parse_batch, first_duplicate, import_batch, position_of


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - NHẬP LÔ MÃ ĐƠN =====")
    print("1. Xem các mã đã nhập")
    print("2. Kiểm tra lô")
    print("3. Nhập lô")
    print("4. Tra một mã")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>". Giữ tập known và từ điển positions song song với list stock."""
    stock = make_stock()
    known = set(stock)
    positions = {code: index for index, code in enumerate(stock, 1)}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            for index, code in enumerate(stock, 1):
                print(f"{index}. {code}")
            print(f"Có {len(stock)} mã")

        elif choice == "2":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            duplicate = first_duplicate(codes)
            if duplicate is None:
                print(f"Lô {len(codes)} mã: không có mã lặp")
            else:
                first, repeated = duplicate
                print(
                    f"Lô {len(codes)} mã: mã thứ {repeated} lặp lại "
                    f"mã thứ {first} ({codes[repeated - 1]})"
                )

        elif choice == "3":
            text = input("Các mã (cách nhau bởi dấu phẩy): ")
            try:
                codes = parse_batch(text)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            added, skipped = import_batch(stock, known, codes)
            print(f"Đã nhập {added} mã, bỏ {len(skipped)} mã trùng")
            if skipped:
                print("Mã bị bỏ: " + ", ".join(skipped))
            positions = {code: index for index, code in enumerate(stock, 1)}

        elif choice == "4":
            text = input("Mã cần tra: ")
            try:
                position = position_of(positions, text)
            except ValueError as error:
                print("Lỗi: " + str(error))
                continue
            code = text.strip().upper()
            if position is None:
                print(f"Chưa có mã {code}")
            else:
                print(f"Mã {code} ở vị trí {position}")

        elif choice == "5":
            print(f"Hệ thống có {len(stock)} mã. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
