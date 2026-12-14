# Phân tích và thiết kế: mẫu in Sapo

## 1. Input / Output

| Chức năng    | Dữ liệu nhập                            | Kết quả khi hợp lệ                  | Trường hợp lỗi |
|--------------|-----------------------------------------|-------------------------------------|-----------------|
| Xem mẫu in   | Không                                   | Hiển thị danh sách mẫu in           | Không có mẫu in |
| Thêm mẫu in  | Nội dung mẫu (`str`)                    |Thêm mẫu mới, thông báo đã thêm    |Mẫu rỗng, dài hơn 200 ký tự hoặc sai ngoặc
| Kiểm tra mẫu | Nội dung (`str`), cách kiểm tra (`str`) |`Hợp lệ`                           |`Không hợp lệ` hoặc thông báo lỗi chi tiết
| Thoát        | Lựa chọn (`str`)                        | Đã lưu các mẫu in. Tạm biệt!        | Không có |
| Menu chính   | Lựa chọn (`str`)                        | Thực hiện chức năng tương ứng       | Lựa chọn không hợp lệ |
| Menu phụ     | Lựa chọn (`str`)                        | Kiểm tra đúng/sai hoặc chi tiết lỗi | Lựa chọn không hợp lệ |

### Các trường hợp kiểm tra dữ liệu

- Các cặp ngoặc `()`, `[]`, `{}` phải đóng đúng cặp và đúng thứ tự.
- Ngoặc nằm trong nháy kép `"..."` không được kiểm tra.
- Ngoặc đóng không có ngoặc mở phải báo vị trí.
- Ngoặc đóng không khớp phải báo vị trí ngoặc đóng và ngoặc mở.
- Nháy kép chưa đóng phải báo vị trí dấu nháy mở.
- Nếu còn nhiều ngoặc mở, báo ngoặc mở gần cuối nhất.
- Mẫu trống hoặc dài hơn 200 ký tự báo `Mẫu in phải có từ 1 đến 200 ký tự`.
- Nhập sai lựa chọn menu phải thông báo lỗi và quay lại menu.
- Mẫu không hợp lệ không được thêm vào danh sách.

## 2. Luồng chương trình

1. Khởi tạo danh sách mẫu in bằng `make_templates()` với 3 mẫu có sẵn.
2. Hiển thị menu chính gồm 4 chức năng.
3. Nhận lựa chọn từ người dùng:
   - **Chức năng 1:** Duyệt danh sách và hiển thị các mẫu in.
   - **Chức năng 2:** Nhập nội dung mẫu, gọi `clean()` để loại bỏ khoảng trắng và kiểm tra độ dài, sau đó gọi `add_template()` để kiểm tra và thêm mẫu hợp lệ.
   - **Chức năng 3:** Hiển thị menu phụ:
     - Chọn 1: Gọi `is_balanced()` để kiểm tra và in `Hợp lệ` hoặc `Không hợp lệ`.
     - Chọn 2: Gọi `check_template()` để lấy và in thông báo lỗi chi tiết.
   - **Chức năng 4:** In thông báo thoát và kết thúc chương trình.
4. Trong hàm `check_template()`:
   - Khởi tạo `LinkedStack` để lưu ngoặc mở và vị trí.
   - Duyệt từng ký tự từ trái sang phải.
   - Gặp dấu nháy kép thì thay đổi trạng thái trong/ngoài văn bản nguyên văn.
   - Nếu đang trong nháy kép thì bỏ qua các dấu ngoặc.
   - Gặp ngoặc mở thì đưa ký tự và vị trí vào Stack.
   - Gặp ngoặc đóng thì kiểm tra Stack và đối chiếu cặp ngoặc.
   - Kết thúc chuỗi, kiểm tra nháy kép và ngoặc mở còn lại.
5. Nếu dữ liệu không hợp lệ, bắt lỗi và in thông báo.
6. Quay lại menu chính cho đến khi người dùng chọn thoát.

## 3. Chạy tay check_template

### 3.1. Mẫu `Giảm (10%]`

| Mẫu        | Ký tự (vị trí) | Ngăn xếp (đáy -> đỉnh) | Kết luận |
|------------|----------------|------------------------|-----------|
| Giảm (10%] | `(` (6)        | `[('(', 6)]`           | Ngoặc mở, đưa vào Stack |
| Giảm (10%] | `]` (10)       | `[('(', 6)]`           | Không khớp với `(` tại vị trí 6 |

**Kết quả:**

`Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`

## 4. Big-O, bộ nhớ

| Thao tác           | Độ phức tạp | Giải thích |
|--------------------|-------------|------------|
| `push()`           | O(1)        | Thêm node vào đầu danh sách liên kết |
| `pop()`            | O(1)        | Xóa node đầu danh sách |
| `peek()`           | O(1)        | Xem phần tử đầu, không xóa |
| `is_empty()`       | O(1)        | Kiểm tra head có bằng None |
| `size()`           | O(1)        | Trả về biến _size |
| `check_template()` | O(n)        | Duyệt chuỗi một lần |
| `is_balanced()`    | O(n)        | Gọi check_template() |
| `clean()`          | O(n)        | Loại bỏ khoảng trắng hai đầu chuỗi |
| `add_template()`   | O(n)        | Làm sạch và kiểm tra mẫu trước khi thêm |

**Giải thích:**

- `push()` và `pop()` đều thao tác tại head nên có độ phức tạp O(1).
- `check_template()` duyệt từng ký tự đúng một lần, mỗi thao tác Stack đều O(1), do đó có độ phức tạp O(n).
- Chỉ đếm số lượng ngoặc mở và đóng là không đủ vì không kiểm tra được thứ tự và loại ngoặc tương ứng. Ví dụ `([)]` có số ngoặc mở và đóng bằng nhau nhưng vẫn sai.
- LinkedStack hoạt động theo nguyên tắc LIFO (vào sau, ra trước).

**Bộ nhớ:**

- Stack lưu các ngoặc mở chưa được đóng.
- Trường hợp tốt nhất: O(1) khi không có ngoặc mở.
- Trường hợp xấu nhất: O(n) khi toàn bộ chuỗi là ngoặc mở.
- Bộ nhớ phụ tối đa tỷ lệ thuận với độ dài mẫu in.

## 5. Kết luận

Sử dụng LinkedStack giúp kiểm tra chính xác các cặp ngoặc và thứ tự đóng mở trong mẫu in Sapo. Thuật toán có thời gian O(n), bộ nhớ phụ O(n) trong trường hợp xấu nhất.

Cách triển khai này giúp phát hiện lỗi ngay tại vị trí đầu tiên, bỏ qua ngoặc nằm trong văn bản nháy kép và hạn chế việc mẫu in sai được thêm vào hệ thống.