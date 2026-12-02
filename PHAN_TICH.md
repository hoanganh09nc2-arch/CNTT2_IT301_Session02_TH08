# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | lựa chọn 1/2 | danh sách đánh số (theo bảng hoặc xếp hạng) | `Chưa có nhân viên nào.`; `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | lựa chọn 1/2; mã; doanh số (chuỗi) | `Đã cập nhật: ...` hoặc `Đã xóa <mã> - <tên>. Còn k nhân viên.` | `Lỗi: Không có nhân viên <MÃ>`; `Lỗi: Doanh số phải là số nguyên dương` |
| 3 | không nhập | `Cao nhất: ...` và `Thấp nhất: ...` | `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | lựa chọn 1/2; ngưỡng KPI (chuỗi) | `Đạt KPI 100 triệu: 2/5 nhân viên.` hoặc `Doanh số trung bình: 104,0 triệu.` | `Lỗi: Ngưỡng KPI phải là số nguyên dương`; `Chưa có nhân viên nào.` |
| Menu chính, menu phụ | lựa chọn (chuỗi) | chạy chức năng; 5 thì thoát | menu phụ: `Lựa chọn không hợp lệ.`; menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Tạo bảng mẫu, rồi lặp: in menu, đọc lựa chọn. Chức năng 1, 3, 4 báo `Chưa có nhân viên nào.` khi bảng rỗng; chức năng 2 gọi hàm nghiệp vụ và bắt `ValueError` để in `Lỗi: ...`. Lựa chọn 5 in lời tạm biệt và thoát, lựa chọn khác báo sai và hỏi lại.

## 3. Xếp hạng: sort() hay sorted()

`sort()` sắp xếp tại chỗ, đổi bảng gốc, bộ nhớ phụ O(1). `sorted()` tạo list mới, bảng gốc giữ nguyên, bộ nhớ phụ O(n). Chọn `sorted()` vì bảng gốc dùng để chấm công, không được đổi thứ tự.

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | O(n) | O(1) |
| Sắp xếp rồi lấy đầu, cuối | O(n log n) | O(n) (với `sorted`) |