
# File: main.py
"""Chương trình quản lý mẫu in hóa đơn Sapo."""

from mau_in import (
    make_templates,
    clean,
    check_template,
    is_balanced,
    add_template
)


def show_menu():
    """Hiển thị menu chính."""
    print()
    print("===== SAPO - MẪU IN HÓA ĐƠN =====")
    print("1. Xem các mẫu in")
    print("2. Thêm mẫu in")
    print("3. Kiểm tra một mẫu")
    print("4. Thoát")


def show_templates(templates):
    """Hiển thị danh sách mẫu in."""
    if not templates:
        print("Không có mẫu in.")
        return

    for index, template in enumerate(templates, start=1):
        print(f"{index}. {template}")


def input_template():
    """Nhập và làm sạch nội dung mẫu."""
    text = input("Mẫu in: ")
    return clean(text)


def check_template_menu():
    """Menu phụ kiểm tra mẫu in."""
    print("1. Chỉ báo đúng/sai  2. Chi tiết lỗi")

    choice = input("Chọn cách kiểm tra: ")

    if choice not in ("1", "2"):
        print("Lựa chọn không hợp lệ.")
        return

    text = input("Mẫu in: ")
    text = clean(text)

    if choice == "1":
        if is_balanced(text):
            print("Hợp lệ")
        else:
            print("Không hợp lệ")

    else:
        error = check_template(text)

        if error is None:
            print("Hợp lệ")
        else:
            print(error)


def main():
    """Vòng lặp menu chính."""
    templates = make_templates()

    while True:
        show_menu()

        choice = input("Chọn chức năng (1-4): ")

        try:
            if choice == "1":
                show_templates(templates)

            elif choice == "2":
                text = input_template()
                add_template(templates, text)

                print(f"Đã thêm mẫu {len(templates)}.")

            elif choice == "3":
                check_template_menu()

            elif choice == "4":
                print("Đã lưu các mẫu in. Tạm biệt!")
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
