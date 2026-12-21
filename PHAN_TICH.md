# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Tạo đơn | Số điện thoại (str), danh sách thuốc (str) | `Đã tạo đơn DT0004.` | Số điện thoại sai: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; dòng thuốc sai: `Dòng thuốc sai dạng: <phần sai>`; thuốc trùng: `Thuốc lặp trong đơn: <MÃ>` |
| Tra cứu danh sách đơn | Số điện thoại (str), lựa chọn 1 | `Các đơn: DT0001, DT0003` | `Khách <số> chưa có đơn` |
| Tra cứu thuốc mua nhiều nhất | Số điện thoại (str), lựa chọn 2 | `Mua nhiều nhất: VITC (4)` | `Khách <số> chưa có đơn` |
| Hủy đơn | Mã đơn (str) | `Đã hủy đơn của khách 0912345678.` | `Không có đơn <MÃ>` |
| Thoát | Lựa chọn 4 | `Đang lưu 3 đơn. Tạm biệt!` | Lựa chọn ngoài 1–4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

### a. Tạo đơn thuốc

1. Nhập số điện thoại và danh sách thuốc.
2. Xóa khoảng trắng ở đầu, cuối và khoảng trắng trong số điện thoại.
3. Kiểm tra số điện thoại có đúng 10 chữ số và bắt đầu bằng số 0.
4. Tách danh sách thuốc theo dấu phẩy.
5. Kiểm tra từng dòng thuốc:
   - Mã thuốc gồm 2–8 chữ cái hoặc chữ số.
   - Số lượng từ 1 đến 10.
   - Mã thuốc không được trùng nhau, không phân biệt chữ hoa và chữ thường.
6. Nếu có lỗi, thông báo lỗi và không tạo đơn.
7. Nếu dữ liệu hợp lệ, tạo mã đơn tiếp theo, lưu đơn vào `orders` và thêm mã đơn vào `by_phone`.
8. Tăng số thứ tự đơn lên 1.

### b. Tra cứu theo khách

1. Nhập số điện thoại khách hàng.
2. Tìm danh sách mã đơn trong `by_phone`.
3. Nếu khách chưa có đơn, thông báo lỗi.
4. Nếu chọn 1, hiển thị danh sách mã đơn theo thứ tự tạo.
5. Nếu chọn 2, duyệt các đơn của khách, cộng số lượng từng loại thuốc và tìm thuốc có tổng số lượng lớn nhất.
6. Nếu có nhiều thuốc bằng số lượng, chọn thuốc xuất hiện trước.

### c. Hủy đơn

1. Nhập mã đơn cần hủy.
2. Chuẩn hóa mã đơn thành chữ in hoa và bỏ khoảng trắng ở đầu, cuối.
3. Kiểm tra mã đơn có tồn tại trong `orders` hay không.
4. Nếu không tồn tại, thông báo `Không có đơn <MÃ>`.
5. Nếu tồn tại, lấy số điện thoại của khách và xóa đơn khỏi `orders`.
6. Xóa mã đơn khỏi danh sách tương ứng trong `by_phone`.
7. Nếu khách không còn đơn nào, xóa số điện thoại khỏi `by_phone`.

### d. Thoát chương trình

- Khi người dùng chọn 4, hiển thị số đơn còn lại và kết thúc vòng lặp menu.

## 3. Hai dict sau từng thao tác

Ban đầu, `make_book()` tạo 3 đơn mẫu:

| Thao tác | orders | by_phone |
|---|---|---|
| Tạo đơn DT0001 | `DT0001: (0912345678, PARA x2, VITC x1)` | `0912345678: [DT0001]` |
| Tạo đơn DT0002 | Thêm `DT0002: (0987654321, AMOX x1)` | Thêm `0987654321: [DT0002]` |
| Tạo đơn DT0003 | Thêm `DT0003: (0912345678, VITC x3)` | `0912345678: [DT0001, DT0003]`; `0987654321: [DT0002]` |
| Tạo đơn lỗi | Không thay đổi | Không thay đổi |
| Hủy DT0003 | Xóa `DT0003` | `0912345678: [DT0001]`; `0987654321: [DT0002]` |
| Hủy DT0001 | Xóa `DT0001` | Xóa `0912345678`; còn `0987654321: [DT0002]` |

**Giải thích:**

- `orders` dùng mã đơn làm khóa để tìm và quản lý thông tin đơn thuốc.
- `by_phone` dùng số điện thoại làm khóa, giá trị là danh sách mã đơn của khách.
- Khi tạo hoặc hủy đơn, phải cập nhật cả hai dict để dữ liệu luôn đồng bộ.

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

### a. Thời điểm tạo mã đơn

Mã đơn chỉ được tạo sau khi kiểm tra số điện thoại và toàn bộ danh sách thuốc hợp lệ.

Ví dụ:

- Đơn hợp lệ đầu tiên nhận mã `DT0001`.
- Nếu đơn tiếp theo có thuốc sai định dạng, đơn bị từ chối và mã tiếp theo vẫn chưa tăng.
- Đơn hợp lệ sau đó nhận mã tiếp theo, không bị nhảy số.

Làm như vậy giúp tránh mất mã đơn và không lưu những đơn có dữ liệu không hợp lệ.

### b. Độ phức tạp Big-O

| Thao tác | Độ phức tạp trung bình | Giải thích |
|---|---|---|
| Thêm đơn vào `orders` | O(1) | Thêm một phần tử vào dict |
| Thêm mã đơn vào `by_phone` | O(1) | Truy cập dict và thêm vào danh sách |
| Tra danh sách đơn theo khách | O(1 + k) | Truy cập dict O(1), sao chép danh sách có k đơn O(k) |
| Tìm thuốc mua nhiều nhất | O(k × m) | Duyệt k đơn của khách, mỗi đơn có tối đa m loại thuốc |
| Hủy đơn | O(k) | Tìm và xóa mã đơn trong danh sách có k đơn của khách |

Trong đó:
- `k` là số đơn của một khách hàng.
- `m` là số loại thuốc trong một đơn.

**So sánh:** Nếu duyệt toàn bộ `orders` để tìm đơn của một khách thì độ phức tạp là O(n), với n là tổng số đơn. Sử dụng `by_phone` giúp tra trực tiếp theo số điện thoại, không cần duyệt toàn bộ 30.000 đơn.

Vì vậy, cấu trúc hai dict giúp chương trình quản lý đơn thuốc và tra cứu theo khách hiệu quả hơn.