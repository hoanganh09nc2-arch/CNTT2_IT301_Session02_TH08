"""Chương trình menu dòng lệnh kiểm tra voucher Lazada. Chạy: python main.py"""
from voucher import make_vouchers, issue, total_value, find_duplicates_v1, find_duplicates_v2, benchmark

SIZES = (1000, 2000, 4000)
INVALID_SUB = "Lựa chọn không hợp lệ."


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm tổng giá trị; 2 k voucher phát gần nhất (mới nhất trước)."""
    if len(vouchers) == 0:
        print("Lô voucher đang trống.")
        return
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()
    if choice == "1":
        for number, v in enumerate(vouchers, 1):
            print(f"{number}. {v[0]} | {v[1]}k")
        print(f"Tổng: {len(vouchers)} voucher, giá trị {total_value(vouchers)}k")
    elif choice == "2":
        k_text = input("Số voucher: ").strip()
        if not k_text.isdecimal() or int(k_text) == 0:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        k = int(k_text)
        i = len(vouchers) - 1
        shown = 0
        while i >= 0 and shown < k:
            print(f"{vouchers[i][0]} | {vouchers[i][1]}k")
            i -= 1
            shown += 1
    else:
        print(INVALID_SUB)


def add_menu(vouchers):
    """Chức năng 2: hỏi mã và giá trị, phát voucher; in kết quả hoặc "Lỗi: <thông báo>"."""
    code_text = input("Mã voucher: ")
    value_text = input("Giá trị (nghìn đồng): ")
    try:
        v = issue(vouchers, code_text, value_text)
        print(f"Đã phát {v[0]} trị giá {v[1]}k. Lô có {len(vouchers)} voucher.")
    except ValueError as error:
        print(f"Lỗi: {error}")


def duplicate_menu(vouchers):
    """Chức năng 3, menu phụ: chọn giải pháp; in "Mã trùng: <mã> (<k> lần), ..." hoặc "Không có mã trùng."."""
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        found = find_duplicates_v1(vouchers)
    elif choice == "2":
        found = find_duplicates_v2(vouchers)
    else:
        print(INVALID_SUB)
        return
    if len(found) == 0:
        print("Không có mã trùng.")
    else:
        parts = []
        for code, times in found:
            parts.append(f"{code} ({times} lần)")
        print("Mã trùng: " + ", ".join(parts))


def format_ms(ms, previous_ms):
    """Thời gian (ms) một chữ số thập phân, kèm hệ số tăng so với dòng trước nếu có."""
    if previous_ms:
        return f"{ms:.1f} (x{ms / previous_ms:.1f})"
    return f"{ms:.1f}"


def benchmark_menu():
    """Chức năng 4: in bảng thời gian hai giải pháp với n = 1.000, 2.000, 4.000."""
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_v1 = None
    previous_v2 = None
    for n, ms_v1, ms_v2 in benchmark(SIZES):
        print(f"{n} | {format_ms(ms_v1, previous_v1)} | {format_ms(ms_v2, previous_v2)}")
        previous_v1 = ms_v1
        previous_v2 = ms_v2


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    vouchers = make_vouchers()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:  
            break
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            add_menu(vouchers)
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()