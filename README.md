
# Hệ thống Quản lý Sinh viên (Console App - Python)

## 1. Yêu cầu

- Python 3.x

## 2. Cài đặt và Chạy chương trình

1.  **Clone repository (nếu có):**

    ```bash
    git clone <URL_REPOSITORY>
    cd Manager_Student_test_case_project
    ```

2.  **Chạy ứng dụng:**

    ```bash
    python main.py
    ```

    Chương trình sẽ yêu cầu bạn đăng nhập với username `admin` và password `123456` trước khi vào menu chính.

## 3. Cấu trúc Project

-   `main.py`: Điểm chạy chương trình, chứa menu và luồng xử lý chính.
-   `student_manager.py`: Chứa class `StudentManager` với toàn bộ logic nghiệp vụ (thêm, sửa, xóa, tìm kiếm, đăng nhập, tải/lưu dữ liệu).
-   `data/students.json`: File JSON để lưu trữ dữ liệu sinh viên. Sẽ được tạo tự động nếu chưa tồn tại.
-   `TESTCASES.md`: File chứa các test case chi tiết cho từng chức năng.
-   `README.md`: File hướng dẫn cài đặt và chạy chương trình.


