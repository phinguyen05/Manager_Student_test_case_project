
from student_manager import StudentManager
import os

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def login_menu(manager):
    while True:
        clear_screen()
        print("\n--- ĐĂNG NHẬP ---")
        username = input("Tên đăng nhập: ")
        password = input("Mật khẩu: ")
        success, message = manager.login(username, password)
        print(message)
        if success:
            input("Nhấn Enter để tiếp tục...")
            return True
        else:
            input("Nhấn Enter để thử lại...")

def main_menu(manager):
    while True:
        clear_screen()
        print("\n--- MENU CHÍNH ---")
        print("1. Thêm sinh viên")
        print("2. Tìm kiếm sinh viên")
        print("3. Cập nhật sinh viên")
        print("4. Xóa sinh viên")
        print("5. Xem tất cả sinh viên")
        print("6. Thoát")

        choice = input("Chọn chức năng (1-6): ")

        if choice == "1":
            clear_screen()
            print("\n--- THÊM SINH VIÊN ---")
            ma_sv = input("Mã SV: ")
            ho_ten = input("Họ tên: ")
            ngay_sinh = input("Ngày sinh (dd/mm/yyyy): ")
            lop = input("Lớp: ")
            email = input("Email: ")
            success, message = manager.add_student(ma_sv, ho_ten, ngay_sinh, lop, email)
            print(message)
            input("Nhấn Enter để tiếp tục...")
        elif choice == "2":
            clear_screen()
            print("\n--- TÌM KIẾM SINH VIÊN ---")
            keyword = input("Nhập Mã SV hoặc Họ tên để tìm kiếm: ")
            success, results = manager.search_student(keyword)
            if success:
                if results:
                    print("\n--- KẾT QUẢ TÌM KIẾM ---")
                    for student in results:
                        print(f"Mã SV: {student["ma_sv"]}")
                        print(f"Họ tên: {student["ho_ten"]}")
                        print(f"Ngày sinh: {student["ngay_sinh"]}")
                        print(f"Lớp: {student["lop"]}")
                        print(f"Email: {student["email"]}")
                        print("----------------------")
                else:
                    print("Không tìm thấy sinh viên")
            else:
                print(results)
            input("Nhấn Enter để tiếp tục...")
        elif choice == "3":
            clear_screen()
            print("\n--- CẬP NHẬT SINH VIÊN ---")
            ma_sv = input("Nhập Mã SV cần cập nhật: ")
            student_to_update = None
            for s in manager.students:
                if s["ma_sv"] == ma_sv:
                    student_to_update = s
                    break
            
            if student_to_update:
                print(f"Thông tin hiện tại của SV {ma_sv}:")
                print(f"Họ tên: {student_to_update["ho_ten"]}")
                print(f"Ngày sinh: {student_to_update["ngay_sinh"]}")
                print(f"Lớp: {student_to_update["lop"]}")
                print(f"Email: {student_to_update["email"]}")

                print("\nNhập thông tin mới (để trống nếu không muốn thay đổi):")
                ho_ten = input(f"Họ tên (hiện tại: {student_to_update["ho_ten"]}) : ") or student_to_update["ho_ten"]
                ngay_sinh = input(f"Ngày sinh (hiện tại: {student_to_update["ngay_sinh"]}) : ") or student_to_update["ngay_sinh"]
                lop = input(f"Lớp (hiện tại: {student_to_update["lop"]}) : ") or student_to_update["lop"]
                email = input(f"Email (hiện tại: {student_to_update["email"]}) : ") or student_to_update["email"]
                
                success, message = manager.update_student(ma_sv, ho_ten, ngay_sinh, lop, email)
                print(message)
            else:
                print("Không tìm thấy sinh viên để cập nhật")
            input("Nhấn Enter để tiếp tục...")

        elif choice == "4":
            clear_screen()
            print("\n--- XÓA SINH VIÊN ---")
            ma_sv = input("Nhập Mã SV cần xóa: ")
            student_to_delete = None
            for s in manager.students:
                if s["ma_sv"] == ma_sv:
                    student_to_delete = s
                    break
            
            if student_to_delete:
                confirm = input(f"Bạn có chắc chắn muốn xóa sinh viên {student_to_delete["ho_ten"]} (y/n)? ").lower()
                if confirm == "y":
                    success, message = manager.delete_student(ma_sv)
                    print(message)
                else:
                    print("Đã hủy xóa")
            else:
                print("Không tìm thấy sinh viên để xóa")
            input("Nhấn Enter để tiếp tục...")
        elif choice == "5":
            clear_screen()
            print("\n--- DANH SÁCH TẤT CẢ SINH VIÊN ---")
            all_students = manager.get_all_students()
            if all_students:
                for student in all_students:
                    print(f"Mã SV: {student["ma_sv"]}")
                    print(f"Họ tên: {student["ho_ten"]}")
                    print(f"Ngày sinh: {student["ngay_sinh"]}")
                    print(f"Lớp: {student["lop"]}")
                    print(f"Email: {student["email"]}")
                    print("----------------------")
            else:
                print("Danh sách sinh viên trống.")
            input("Nhấn Enter để tiếp tục...")
        elif choice == "6":
            print("Thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
            input("Nhấn Enter để tiếp tục...")

if __name__ == "__main__":
    manager = StudentManager()
    if login_menu(manager):
        main_menu(manager)
