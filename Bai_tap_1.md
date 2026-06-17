# Bài tập 1: Lý thuyết Kiểm thử Phần mềm

## 1. So sánh, phân biệt giữa Unit Test vs Integration Test vs System Test

Dưới đây là phần so sánh và phân biệt chi tiết giữa ba mức độ kiểm thử cốt lõi dưới dạng gạch đầu dòng:

### Unit Test (Kiểm thử đơn vị)
- **Định nghĩa**: Là việc kiểm thử các thành phần hoặc đơn vị mã nguồn nhỏ nhất có thể hoạt động độc lập trong hệ thống như một hàm, một phương thức hay một lớp cụ thể.
- **Đối tượng kiểm thử**: Các đoạn mã nguồn riêng lẻ, ví dụ như hàm `login()` hay hàm `add_student()` trong lớp `StudentManager`.
- **Người thực hiện**: Do chính Lập trình viên (Developer) viết và thực thi trực tiếp trong quá trình viết code.
- **Môi trường thực hiện**: Thường chạy ngay trên môi trường phát triển cục bộ (Local), sử dụng Mock hoặc Stub để giả lập các thành phần phụ thuộc bên ngoài (như database, file, API, network).
- **Kỹ thuật kiểm thử**: Chủ yếu áp dụng kỹ thuật Kiểm thử hộp trắng (White-box testing), tức là kiểm thử dựa trên việc hiểu rõ cấu trúc logic và từng dòng code bên trong.
- **Thời điểm thực hiện**: Được tiến hành rất sớm, ngay trong giai đoạn lập trình (Coding phase).
- **Chi phí phát hiện và sửa lỗi**: Thấp nhất trong tất cả các mức độ kiểm thử, do lỗi được tìm thấy và khắc phục ngay khi vừa mới được viết ra.

### Integration Test (Kiểm thử tích hợp)
- **Định nghĩa**: Là việc kiểm thử sự tương tác, kết hợp và giao tiếp thông tin giữa các module, thành phần hoặc phân hệ khác nhau trong hệ thống sau khi chúng đã vượt qua bước Unit Test.
- **Đối tượng kiểm thử**: Luồng dữ liệu và sự tương thích giữa các module với nhau, ví dụ như sự phối hợp giữa file giao diện `main.py` với lớp nghiệp vụ `student_manager.py`, hoặc việc lưu trữ/đọc dữ liệu thực tế từ hệ thống đến file dữ liệu `students.json`.
- **Người thực hiện**: Thường do Lập trình viên phụ trách tích hợp hoặc Chuyên viên kiểm thử phần mềm (Tester/QA) thực hiện.
- **Môi trường thực hiện**: Môi trường kiểm thử có tích hợp một số dịch vụ thực tế hoặc sử dụng các cơ sở dữ liệu giả lập (Sandbox/Staging).
- **Kỹ thuật kiểm thử**: Sự kết hợp giữa Kiểm thử hộp đen (Black-box) và Kiểm thử hộp xám (Gray-box) để kiểm tra các giao diện lập trình và truyền nhận tham số.
- **Thời điểm thực hiện**: Tiến hành sau khi các thành phần đơn lẻ đã hoàn thành Unit Test và bắt đầu được ghép nối lại với nhau.
- **Chi phí phát hiện và sửa lỗi**: Ở mức trung bình, việc cô lập lỗi tương tác phức tạp hơn so với lỗi đơn vị nhưng vẫn dễ xử lý hơn lỗi hệ thống.

### System Test (Kiểm thử hệ thống)
- **Định nghĩa**: Là việc tiến hành kiểm thử trên toàn bộ hệ thống phần mềm đã được tích hợp đầy đủ và hoàn chỉnh, nhằm đánh giá khả năng vận hành tổng thể xem có đáp ứng đúng các yêu cầu về mặt nghiệp vụ và kỹ thuật đã đề ra ban đầu hay không.
- **Đối tượng kiểm thử**: Toàn bộ hệ thống ứng dụng từ đầu đến cuối (End-to-End), bao gồm tất cả các luồng chức năng, giao diện người dùng, tính bảo mật, hiệu năng hoạt động, độ tin cậy và khả năng cài đặt.
- **Người thực hiện**: Được đảm nhiệm bởi đội ngũ Chuyên viên kiểm thử độc lập (Tester/QA team) nhằm đảm bảo tính khách quan tối đa.
- **Môi trường thực hiện**: Phải thực hiện trên môi trường test hoàn chỉnh (như Staging hoặc UAT), được thiết lập cấu hình tương đồng hoàn toàn với môi trường vận hành thực tế (Production).
- **Kỹ thuật kiểm thử**: Sử dụng chủ yếu kỹ thuật Kiểm thử hộp đen (Black-box testing), tập trung hoàn toàn vào chức năng, giao diện và luồng trải nghiệm của người dùng cuối mà không quan tâm đến mã nguồn bên trong.
- **Thời điểm thực hiện**: Được triển khai sau khi quá trình tích hợp tất cả các module hoàn tất và trước khi sản phẩm được đưa vào giai đoạn nghiệm thu bàn giao.
- **Chi phí phát hiện và sửa lỗi**: Cao nhất, do lỗi phát hiện muộn thường phức tạp, đòi hỏi phải tìm kiếm nguyên nhân từ nhiều module khác nhau và có thể ảnh hưởng đến thiết kế cấu trúc ban đầu của ứng dụng.

---

## 2. Acceptance Testing (Kiểm thử chấp nhận) là gì?

### Khái niệm
- Acceptance Testing (Kiểm thử chấp nhận) là mức độ kiểm thử phần mềm cuối cùng trong quy trình phát triển, được thực hiện sau khi hệ thống đã vượt qua giai đoạn Kiểm thử hệ thống (System Testing) và trước khi chính thức bàn giao sản phẩm cho khách hàng hoặc đưa vào vận hành thực tế.
- Mục tiêu cốt lõi của kiểm thử chấp nhận là đánh giá xem toàn bộ hệ thống phần mềm có đáp ứng đầy đủ các tiêu chí chấp nhận (Acceptance Criteria), các yêu cầu nghiệp vụ thực tế của doanh nghiệp và mong muốn của người dùng cuối hay không, từ đó giúp khách hàng đưa ra quyết định có nghiệm thu và sử dụng sản phẩm hay không.

### Các loại Acceptance Testing phổ biến
- **User Acceptance Testing (UAT - Kiểm thử chấp nhận bởi người dùng)**: Được thực hiện trực tiếp bởi khách hàng hoặc nhóm người dùng cuối nhằm xác minh xem phần mềm có hỗ trợ tốt và phù hợp với quy trình nghiệp vụ hàng ngày của họ hay không.
- **Operational Acceptance Testing (OAT - Kiểm thử chấp nhận vận hành)**: Được thực hiện bởi đội ngũ quản trị hoặc vận hành hệ thống nhằm đảm bảo các yếu tố kỹ thuật phi chức năng hoạt động tốt, bao gồm quy trình sao lưu/khôi phục dữ liệu, tính bảo mật, khả năng phục hồi sau sự cố và tính bảo trì của hệ thống.
- **Contract and Regulation Acceptance Testing (Kiểm thử chấp nhận theo hợp đồng và quy định)**: Xác minh sản phẩm có tuân thủ đúng các điều khoản, thỏa thuận đã ký kết trong hợp đồng cũng như các quy định pháp luật, tiêu chuẩn bắt buộc của chính phủ hay ngành nghề (như tiêu chuẩn bảo mật, quyền riêng tư dữ liệu).
- **Alpha Testing (Kiểm thử Alpha)**: Được thực hiện bởi người dùng nội bộ của tổ chức phát triển hoặc một nhóm khách hàng được mời trải nghiệm sản phẩm ngay tại môi trường phát triển của nhà sản xuất.
- **Beta Testing (Kiểm thử Beta)**: Phát hành phiên bản dùng thử cho một số lượng lớn người dùng thực tế bên ngoài tự do trải nghiệm trên môi trường thật của họ, giúp thu thập các phản hồi thực tế về lỗi và trải nghiệm sử dụng trước khi sản phẩm được tung ra chính thức.

### Vai trò và Ý nghĩa
- Là cơ sở pháp lý và kỹ thuật quan trọng nhất để khách hàng ký biên bản nghiệm thu, bàn giao sản phẩm và tiến hành thanh toán hợp đồng.
- Giúp giảm thiểu tối đa rủi ro bàn giao một sản phẩm không đúng với mong đợi thực tế hoặc không thể sử dụng được trong thực tiễn công việc của khách hàng.
- Nâng cao mức độ tin cậy và sự hài lòng của khách hàng đối với chất lượng của sản phẩm phần mềm trước khi đưa vào vận hành thực tế.
