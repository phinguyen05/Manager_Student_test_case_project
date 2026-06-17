
import unittest
from student_manager import StudentManager
import os
import json

class TestStudentManager(unittest.TestCase):
    TEST_DATA_FILE = 'data/test_students.json'

    def setUp(self):
        # Thiết lập môi trường test
        self.manager = StudentManager(self.TEST_DATA_FILE)
        # Đảm bảo file test_students.json rỗng trước mỗi test
        if os.path.exists(self.TEST_DATA_FILE):
            os.remove(self.TEST_DATA_FILE)
        with open(self.TEST_DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump([], f)
        self.manager.students = [] # Reset students trong manager

    def tearDown(self):
        # Dọn dẹp sau khi chạy test
        if os.path.exists(self.TEST_DATA_FILE):
            os.remove(self.TEST_DATA_FILE)

    # Test chức năng Đăng nhập
    def test_login(self):
        # TC01: Đăng nhập thành công
        success, message = self.manager.login("admin", "123456")
        self.assertTrue(success)
        self.assertEqual(message, "Đăng nhập thành công")

        # TC02: Sai mật khẩu
        success, message = self.manager.login("admin", "12345")
        self.assertFalse(success)
        self.assertEqual(message, "Tên đăng nhập hoặc mật khẩu không đúng")

        # TC03: Mật khẩu rỗng
        success, message = self.manager.login("admin", "")
        self.assertFalse(success)
        self.assertEqual(message, "Tên đăng nhập hoặc mật khẩu không được để trống")

        # TC04: Sai tên đăng nhập
        success, message = self.manager.login("Admin1", "123456")
        self.assertFalse(success)
        self.assertEqual(message, "Tên đăng nhập hoặc mật khẩu không đúng")
        
        # TC05: Tên đăng nhập rỗng
        success, message = self.manager.login("", "123456")
        self.assertFalse(success)
        self.assertEqual(message, "Tên đăng nhập hoặc mật khẩu không được để trống")

    # Test chức năng Thêm sinh viên
    def test_add_student(self):
        # TC01: Thêm sinh viên thành công
        success, message = self.manager.add_student("SV001", "Nguyen Van A", "01/01/2000", "CNTT1", "an@example.com")
        self.assertTrue(success)
        self.assertEqual(message, "Thêm sinh viên thành công")
        self.assertEqual(len(self.manager.students), 1)

        # TC02: Mã sinh viên đã tồn tại
        success, message = self.manager.add_student("SV001", "Tran Thi B", "02/02/2001", "KTPM2", "binh@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Mã sinh viên đã tồn tại")
        self.assertEqual(len(self.manager.students), 1) # Vẫn chỉ có 1 sinh viên

        # TC03: Mã sinh viên rỗng
        success, message = self.manager.add_student("", "Le Van C", "03/03/2002", "DTVT3", "cuong@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Mã sinh viên không được để trống")

        # TC04: Họ tên rỗng
        success, message = self.manager.add_student("SV002", "", "04/04/2003", "CNTT1", "duc@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Họ tên không được để trống")

        # TC05: Ngày sinh sai format/không hợp lệ
        success, message = self.manager.add_student("SV003", "Pham Thi E", "31/02/2004", "KTPM2", "em@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ")
        
        # TC06: Email sai format
        success, message = self.manager.add_student("SV004", "Hoang Van F", "05/05/2005", "DTVT3", "f@example")
        self.assertFalse(success)
        self.assertEqual(message, "Email sai format (thiếu @ hoặc domain)")

    # Test chức năng Cập nhật sinh viên
    def test_update_student(self):
        self.manager.add_student("SV001", "Nguyen Van A", "01/01/2000", "CNTT1", "an@example.com")

        # TC01: Cập nhật thành công
        success, message = self.manager.update_student("SV001", "Nguyen Van An", "01/01/2000", "CNTT1", "an.nguyen@example.com")
        self.assertTrue(success)
        self.assertEqual(message, "Cập nhật thông tin thành công")
        updated_student = self.manager.search_student("SV001")[1][0]
        self.assertEqual(updated_student["ho_ten"], "Nguyen Van An")
        self.assertEqual(updated_student["email"], "an.nguyen@example.com")

        # TC02: Mã sinh viên không tồn tại
        success, message = self.manager.update_student("SV999", "Non Existent", "01/01/2000", "CNTT1", "non@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Không tìm thấy sinh viên để cập nhật")

        # TC03: Họ tên rỗng khi cập nhật
        success, message = self.manager.update_student("SV001", "", "01/01/2000", "CNTT1", "an.nguyen@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Họ tên không được để trống")

        # TC04: Ngày sinh sai format/không hợp lệ khi cập nhật
        success, message = self.manager.update_student("SV001", "Nguyen Van An", "30/02/2000", "CNTT1", "an.nguyen@example.com")
        self.assertFalse(success)
        self.assertEqual(message, "Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ")

        # TC05: Email sai format khi cập nhật
        success, message = self.manager.update_student("SV001", "Nguyen Van An", "01/01/2000", "CNTT1", "an.nguyen@example")
        self.assertFalse(success)
        self.assertEqual(message, "Email sai format (thiếu @ hoặc domain)")

    # Test chức năng Xóa sinh viên
    def test_delete_student(self):
        self.manager.add_student("SV001", "Nguyen Van A", "01/01/2000", "CNTT1", "an@example.com")
        self.manager.add_student("SV002", "Tran Thi B", "02/02/2001", "KTPM2", "binh@example.com")

        # TC01: Xóa sinh viên thành công
        success, message = self.manager.delete_student("SV001")
        self.assertTrue(success)
        self.assertEqual(message, "Xóa sinh viên thành công")
        self.assertEqual(len(self.manager.students), 1)
        # Sau khi xóa SV001, tìm kiếm SV001 sẽ không còn
        success, results_message = self.manager.search_student("SV001")
        self.assertFalse(success) # search_student trả về False và thông báo nếu không tìm thấy
        self.assertEqual(results_message, "Không tìm thấy sinh viên")

        # TC02: Mã sinh viên không tồn tại để xóa
        success, message = self.manager.delete_student("SV999")
        self.assertFalse(success)
        self.assertEqual(message, "Không tìm thấy sinh viên để xóa")
        self.assertEqual(len(self.manager.students), 1) # Số lượng sinh viên không đổi

        # TC03: Xóa sinh viên thành công (lưu ý: main.py xử lý xác nhận y/n, ở đây chỉ test logic xóa)
        success, message = self.manager.delete_student("SV002")
        self.assertTrue(success)
        self.assertEqual(message, "Xóa sinh viên thành công")
        self.assertEqual(len(self.manager.students), 0)

    # Test chức năng Tìm kiếm sinh viên
    def test_search_student(self):
        self.manager.add_student("SV001", "Nguyen Van A", "01/01/2000", "CNTT1", "an@example.com")
        self.manager.add_student("SV002", "Tran Thi B", "02/02/2001", "KTPM2", "binh@example.com")
        self.manager.add_student("SV003", "Nguyen Thi C", "03/03/2002", "DTVT3", "cuong@example.com")

        # TC01: Tìm theo Mã SV (khớp chính xác)
        success, results = self.manager.search_student("SV001")
        self.assertTrue(success)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["ma_sv"], "SV001")

        # TC02: Tìm theo Họ tên (chứa từ khóa, không phân biệt hoa thường)
        success, results = self.manager.search_student("Nguyen Van")
        self.assertTrue(success)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["ho_ten"], "Nguyen Van A")

        # TC03: Tìm theo Mã SV (không phân biệt hoa thường)
        success, results = self.manager.search_student("sv002")
        self.assertTrue(success)
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["ma_sv"], "SV002")

        # TC04: Không tìm thấy sinh viên
        success, message = self.manager.search_student("abcxyz")
        self.assertFalse(success)
        self.assertEqual(message, "Không tìm thấy sinh viên")

        # TC05: Từ khóa tìm kiếm rỗng
        success, message = self.manager.search_student("")
        self.assertFalse(success)
        self.assertEqual(message, "Vui lòng nhập từ khóa tìm kiếm")

if __name__ == '__main__':
    unittest.main()


