
"""Chương trình menu dòng lệnh quầy check-in Vietjet. Chạy: python main.py"""

from check_in import (
    make_passengers,
    format_passenger,
    normalize_code,
    parse_count,
    first_k,
    last_k,
    find_linear,
    find_early_stop,
    check_in,
    baggage_stats,
    BAGGAGE_LIMIT
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET VJ123 - QUẦY CHECK-IN =====")
    print("1. Xem danh sách hành khách")
    print("2. Check-in hành khách")
    print("3. Tra cứu mã đặt chỗ")
    print("4. Thống kê hành lý")
    print("5. Thoát")


def print_list(passengers):
    """In mỗi hành khách một dòng '<số thứ tự>. <thông tin>'."""
    for index, passenger in enumerate(passengers, 1):
        print(f"{index}. {format_passenger(passenger)}")


def view_menu(passengers):
    """Chức năng 1, menu phụ: 1 toàn bộ, 2 k người đầu, 3 k người cuối (hỏi k)."""
    print("1. Toàn bộ  2.  người đầu  3.  người cuối")

    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        print_list(passengers)
        print(f"Tổng: {len(passengers)} hành khách")

    elif choice == "2" or choice == "3":
        try:
            k_text = input("Số hành khách: ")
            k = parse_count(k_text)

            if choice == "2":
                result = first_k(passengers, k)
            else:
                result = last_k(passengers, k)

            print_list(result)

        except ValueError as error:
            print(f"Lỗi: {error}")

    else:
        print("Lựa chọn không hợp lệ.")


def checkin_menu(passengers):
    """Chức năng 2: hỏi mã, họ tên, hành lý; in vị trí trong danh sách hoặc "Lỗi: <thông báo>"."""
    code = input("Mã đặt chỗ: ")
    name = input("Họ tên: ")
    kg_text = input("Hành lý (kg): ")

    try:
        position = check_in(passengers, code, name, kg_text)
        code = normalize_code(code)

        print(
            f"Đã check-in {code} ở vị trí "
            f"{position}/{len(passengers)}."
        )

    except ValueError as error:
        print(f"Lỗi: {error}")


def find_menu(passengers):
    """Chức năng 3, menu phụ: 1 tìm tuần tự, 2 tìm có dừng sớm; in kết quả kèm số lần so sánh."""
    print("1. Tìm tuần tự  2. Tìm có dừng sớm")

    choice = input("Chọn cách tìm: ").strip()

    if choice != "1" and choice != "2":
        print("Lựa chọn không hợp lệ.")
        return

    code = input("Mã đặt chỗ: ")

    try:
        code = normalize_code(code)

        if choice == "1":
            passenger, count = find_linear(passengers, code)

            if passenger is not None:
                print(
                    f"Tìm tuần tự: {format_passenger(passenger)} "
                    f"(so sánh {count} mã)."
                )
            else:
                print(
                    f"Tìm tuần tự: không có {code} "
                    f"(so sánh {count} mã)."
                )

        else:
            passenger, count = find_early_stop(passengers, code)

            if passenger is not None:
                print(
                    f"Tìm có dừng sớm: {format_passenger(passenger)} "
                    f"(so sánh {count} mã)."
                )
            else:
                print(
                    f"Tìm có dừng sớm: không có {code} "
                    f"(so sánh {count} mã)."
                )

    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    passengers = make_passengers()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            view_menu(passengers)

        elif choice == "2":
            checkin_menu(passengers)

        elif choice == "3":
            find_menu(passengers)

        elif choice == "4":
            total_kg, over_limit = baggage_stats(passengers)

            print(
                f"Tổng hành lý: {total_kg} kg. "
                f"Vượt {BAGGAGE_LIMIT} kg: {over_limit} hành khách."
            )

        elif choice == "5":
            print("Đóng quầy check-in. Chúc chuyến bay tốt đẹp!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
