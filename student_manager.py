
import json
import re
from datetime import datetime

class StudentManager:
    def __init__(self, data_file='data/students.json'):
        self.data_file = data_file
        self.students = self._load_students()

    # Tải dữ liệu sinh viên từ file JSON
    def _load_students(self):
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            return []
        except json.JSONDecodeError:
            return [] # Trả về danh sách rỗng nếu file JSON bị lỗi

    # Lưu dữ liệu sinh viên vào file JSON
    def _save_students(self):
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.students, f, indent=4, ensure_ascii=False)

    # Đăng nhập
    def login(self, username, password):
        if not username or not password:
            return False, "Tên đăng nhập hoặc mật khẩu không được để trống"
        if username == "admin" and password == "123456":
            return True, "Đăng nhập thành công"
        else:
            return False, "Tên đăng nhập hoặc mật khẩu không đúng"

    # Thêm sinh viên
    def add_student(self, ma_sv, ho_ten, ngay_sinh, lop, email):
        # Validate dữ liệu đầu vào
        if not ma_sv:
            return False, "Mã sinh viên không được để trống"
        if any(s['ma_sv'] == ma_sv for s in self.students):
            return False, "Mã sinh viên đã tồn tại"
        if not ho_ten:
            return False, "Họ tên không được để trống"
        
        try:
            datetime.strptime(ngay_sinh, '%d/%m/%Y')
        except ValueError:
            return False, "Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ"
        
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            return False, "Email sai format (thiếu @ hoặc domain)"

        student = {
            "ma_sv": ma_sv,
            "ho_ten": ho_ten,
            "ngay_sinh": ngay_sinh,
            "lop": lop,
            "email": email
        }
        self.students.append(student)
        self._save_students()
        return True, "Thêm sinh viên thành công"

    # Cập nhật sinh viên
    def update_student(self, ma_sv, ho_ten, ngay_sinh, lop, email):
        student_found = False
        for student in self.students:
            if student['ma_sv'] == ma_sv:
                student_found = True
                # Áp dụng validate tương tự như thêm sinh viên
                if not ho_ten:
                    return False, "Họ tên không được để trống"
                try:
                    datetime.strptime(ngay_sinh, '%d/%m/%Y')
                except ValueError:
                    return False, "Ngày sinh sai format dd/mm/yyyy hoặc ngày không hợp lệ"
                if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                    return False, "Email sai format (thiếu @ hoặc domain)"
                
                student['ho_ten'] = ho_ten
                student['ngay_sinh'] = ngay_sinh
                student['lop'] = lop
                student['email'] = email
                self._save_students()
                return True, "Cập nhật thông tin thành công"
        if not student_found:
            return False, "Không tìm thấy sinh viên để cập nhật"

    # Xóa sinh viên
    def delete_student(self, ma_sv):
        initial_len = len(self.students)
        self.students = [s for s in self.students if s['ma_sv'] != ma_sv]
        if len(self.students) == initial_len:
            return False, "Không tìm thấy sinh viên để xóa"
        self._save_students()
        return True, "Xóa sinh viên thành công"

    # Tìm kiếm sinh viên
    def search_student(self, keyword):
        if not keyword:
            return False, "Vui lòng nhập từ khóa tìm kiếm"

        results = []
        keyword_lower = keyword.lower()
        for student in self.students:
            if keyword_lower == student['ma_sv'].lower() or keyword_lower in student['ho_ten'].lower():
                results.append(student)
        if not results:
            return False, "Không tìm thấy sinh viên"
        return True, results
    
    # Xem tất cả sinh viên
    def get_all_students(self):
        return self.students
