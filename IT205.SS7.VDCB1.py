# PHÂN TÍCH LỖI CHƯƠNG TRÌNH
# 1. Vì sao student_name.strip() không làm thay đổi trực tiếp biến student_name?
# - Trong Python, chuỗi (string) có tính bất biến (immutable).
# - Điều này có nghĩa là sau khi chuỗi được tạo ra, nội dung của chuỗi không thể bị thay đổi trực tiếp.
# - Phương thức .strip() không chỉnh sửa chuỗi gốc, mà chỉ tạo ra một chuỗi mới đã được xóa khoảng trắng.
# - Vì lập trình viên không gán lại kết quả nên student_name vẫn giữ nguyên giá trị ban đầu.
# Ví dụ: student_name.strip()
# -> Chỉ tạo chuỗi mới nhưng không lưu lại.
# Đúng phải là: student_name = student_name.strip()
# 2. Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A"?
# - Phương thức .title() cũng hoạt động tương tự.
# - Nó trả về một chuỗi mới với chữ cái đầu mỗi từ được viết hoa.
# - Tuy nhiên kết quả không được gán lại cho biến student_name,nên dữ liệu ban đầu không thay đổi.
# 3. Vì sao student_code.upper() không làm mã học viên chuyển thành chữ hoa?
# - .upper() trả về một chuỗi mới viết hoa toàn bộ ký tự.
# - Nhưng chương trình chỉ gọi phương thức mà không lưu kết quả.
# - Vì vậy student_code vẫn giữ nguyên:
# "  rk-001-python  "
# 4. Vì sao email.lower() không làm email chuyển thành chữ thường?
# - .lower() cũng trả về chuỗi mới đã chuyển thành chữ thường.
# - Do không gán lại nên biến email không thay đổi giá trị ban đầu.
# 5. Muốn các phương thức xử lý chuỗi có hiệu lực cần làm gì?
# - Cần gán lại kết quả sau khi gọi phương thức xử lý chuỗi.
# - Vì các phương thức string trong Python không thay đổi trực tiếp chuỗi gốc.
# Ví dụ đúng:
# student_name = student_name.strip().title()
# student_code = student_code.strip().upper()
# email = email.strip().lower()
# Khi đó dữ liệu mới sẽ được lưu lại vào biến và hiển thị đúng theo yêu cầu chuẩn hóa.

# Triển khai code
student_name = "  nguYEn vAn a "
student_code = "  rk-001-python  "
email = "  student01@gamil.com  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Dữ liệu đã được chuẩn hóa:")
print(f"Họ tên: {student_name}")
print(f"Mã học viên: {student_code}")
print(f"Email: {email}")