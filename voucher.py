"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada.

Mỗi voucher là một list: [mã voucher, giá trị (nghìn đồng)]. Voucher được phát từ nhiều máy chủ nên một mã có thể bị phát nhiều lần.
"""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Có sẵn. Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Có sẵn. Lô giả lập n voucher, khoảng 1% số mã bị phát trùng."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm một voucher vào cuối lô (mã trùng vẫn được phát), trả về voucher. Lỗi (lô giữ nguyên):
    "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ", "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"."""
    code = code_text.strip().upper()
    valid_code = len(code) == 8 and code.startswith("LZ")
    for ch in code:
        if not (ch.isascii() and ch.isalnum()):
            valid_code = False
    if not valid_code:
        raise ValueError("Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ")
    text = value_text.strip()
    if not text.isdecimal() or int(text) not in VALUES:
        raise ValueError("Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)")
    voucher = [code, int(text)]
    vouchers.append(voucher)  
    return voucher


def total_value(vouchers):
    """Tổng giá trị lô (nghìn đồng)."""
    total = 0
    for v in vouchers:
        total += v[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1. List bộ (mã, số lần xuất hiện) của các mã xuất hiện từ 2 lần, xếp tăng dần theo mã;
    không làm đổi vouchers."""
    result = []
    for i in range(len(vouchers)):
        code = vouchers[i][0]
        count = 0
        seen_before = False
        for j in range(len(vouchers)): 
            if vouchers[j][0] == code:
                count += 1
                if j < i:
                    seen_before = True  
        if count >= 2 and not seen_before:
            result.append((code, count))
    result.sort() 
    return result


def find_duplicates_v2(vouchers):
    """Giải pháp 2: cùng đầu ra với giải pháp 1, cách làm khác và nhanh hơn rõ rệt khi lô lớn."""
    codes = []
    for v in vouchers:
        codes.append(v[0])
    codes.sort() 
    result = []
    i = 0
    while i < len(codes):
        j = i
        while j < len(codes) and codes[j] == codes[i]:  # đi hết một đoạn mã giống nhau
            j += 1
        if j - i >= 2:
            result.append((codes[i], j - i))
        i = j
    return result


def benchmark(sizes, number=1):
    """Với từng n trong sizes, trên make_big_vouchers(n): đo bằng timeit một lần mỗi giải pháp (ms).
    Trả về list bộ (n, ms giải pháp 1, ms giải pháp 2)."""
    rows = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        ms_v1 = timeit.timeit(lambda: find_duplicates_v1(vouchers), number=number) / number * 1000
        ms_v2 = timeit.timeit(lambda: find_duplicates_v2(vouchers), number=number) / number * 1000
        rows.append((n, ms_v1, ms_v2))
    return rows