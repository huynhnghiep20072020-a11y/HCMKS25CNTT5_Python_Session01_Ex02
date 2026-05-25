# Phân tích lỗi (Bug Analysis)
# Dò luồng thực thi của chương trình (Trace code):
#
# Dòng 2-3 (Nhập liệu): Chương trình hiển thị thông điệp yêu cầu nhập tên và cân nặng. Người dùng nhập 65.5 vào biến weight.
#
# Dòng 5-7 (Xuất liệu): Chương trình in ra tên và cân nặng. Lúc này, chuỗi ký tự "65.5" và số thực 65.5 khi in ra màn hình Console trông hoàn toàn giống hệt nhau. Bằng mắt thường, điều dưỡng viên sẽ thấy kết quả hiển thị rất chính xác.
#
# Dòng 9-10 (Kiểm tra): Dòng code của Trưởng nhóm IT dùng hàm type(weight) đã vạch trần sự thật: dữ liệu đang nằm trong RAM máy tính không phải là một con số để tính toán, mà là một đoạn văn bản (<class 'str'>).
#
# Giải thích đặc điểm của hàm input() trong Python:
#
# Hàm input() trong Python được thiết kế với một nguyên tắc bất di bất dịch: Nó luôn luôn đọc mọi thứ người dùng gõ từ bàn phím dưới dạng một chuỗi văn bản (string - str), bất kể bạn có gõ số nguyên, số thập phân hay các ký tự đặc biệt.
#
# Nguyên nhân gốc rễ:
#
# Nguyên nhân trực tiếp khiến số liệu bị lưu dưới dạng chuỗi là do lập trình viên trước đó chỉ gọi hàm input() đơn thuần để lấy dữ liệu mà quên mất bước ép kiểu (Type Casting). Hệ thống nhận được chuỗi "65.5" và cứ thế gán thẳng vào biến weight. Về sau, nếu đem biến weight này đi chia cho bình phương chiều cao để tính BMI, Python sẽ lập tức báo lỗi (TypeError) vì không thể thực hiện phép toán số học lên một đoạn văn bản.


print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")

# SỬA LỖI TẠI ĐÂY: Áp dụng ép kiểu (Type Casting) sang float
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("\n--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# Kiểm tra lại kiểu dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))