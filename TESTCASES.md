
# TEST CASES

## 1. Đăng nhập

| TC   | Input            | Kết quả mong đợi        |
|------|------------------|-------------------------|
| TC01 | admin / 123456   | Đăng nhập thành công   |
| TC02 | admin / 12345    | Tên đăng nhập hoặc mật khẩu không đúng |
| TC03 | admin / (rỗng)   | Tên đăng nhập hoặc mật khẩu không được để trống |
| TC04 | Admin1 / 123456  | Tên đăng nhập hoặc mật khẩu không đúng |
| TC05 | (rỗng) / 123456  | Tên đăng nhập hoặc mật khẩu không được để trống |

## 2. Thêm sinh viên

| TC   | Input (Mã SV, Họ tên, Ngày sinh, Lớp, Email) | Kết quả mong đợi                         |
|------|-----------------------------------------------|------------------------------------------|
| TC01 | SV001, Nguyễn Văn A, 01/01/2000, CNTT1, an@example.com | Thêm sinh viên thành công                |
| TC02 | SV001, Trần Thị B, 02/02/2001, KTPM2, binh@example.com | Mã sinh viên đã tồn tại                  |
| TC03 | , Lê Văn C, 03/03/2002, ĐTVT3, cuong@example.com | Mã sinh viên không được để trống         |
| TC04 | SV002, , 04/04/2003, CNTT1, duc@example.com | Họ tên không được để trống               |
| TC05 | SV003, Phạm Thị E, 31/02/2004, KTPM2, em@example.com | Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ |
| TC06 | SV004, Hoàng Văn F, 05/05/2005, ĐTVT3, f@example | Email sai format (thiếu @ hoặc domain)   |

## 3. Cập nhật sinh viên

| TC   | Input (Mã SV cần sửa, Họ tên, Ngày sinh, Lớp, Email) | Kết quả mong đợi                         |
|------|-------------------------------------------------------|------------------------------------------|
| TC01 | SV001, Nguyễn Văn An, 01/01/2000, CNTT1, an.nguyen@example.com | Cập nhật thông tin thành công            |
| TC02 | SV999, , , , | Không tìm thấy sinh viên để cập nhật    |
| TC03 | SV001, , 01/01/2000, CNTT1, an.nguyen@example.com | Họ tên không được để trống               |
| TC04 | SV001, Nguyễn Văn An, 30/02/2000, CNTT1, an.nguyen@example.com | Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ |
| TC05 | SV001, Nguyễn Văn An, 01/01/2000, CNTT1, an.nguyen@example | Email sai format (thiếu @ hoặc domain)   |

## 4. Xóa sinh viên

| TC   | Input (Mã SV cần xóa, Xác nhận) | Kết quả mong đợi              |
|------|---------------------------------|-------------------------------|
| TC01 | SV001, y                      | Xóa sinh viên thành công      |
| TC02 | SV999, y                      | Không tìm thấy sinh viên để xóa |
| TC03 | SV002, n                      | Đã hủy xóa                    |
| TC04 | SV003, Yes                    | Đã hủy xóa                    |
| TC05 | SV004, Y                      | Xóa sinh viên thành công      |

## 5. Tìm kiếm sinh viên

| TC   | Input (Từ khóa)     | Kết quả mong đợi                               |
|------|---------------------|------------------------------------------------|
| TC01 | SV001               | Hiển thị thông tin SV001                      |
| TC02 | Nguyễn Văn          | Hiển thị thông tin các sinh viên có họ tên chứa "Nguyễn Văn" |
| TC03 | sv001               | Hiển thị thông tin SV001                      |
| TC04 | abcxyz              | Không tìm thấy sinh viên                       |
| TC05 | (rỗng)              | Vui lòng nhập từ khóa tìm kiếm                 |
