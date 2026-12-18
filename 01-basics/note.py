# PYTHON STUDY NOTES - BRO CODE (MỤC 1 - 12)

# --- 1. BIẾN & KIỂU DỮ LIỆU ---
# 4 kiểu cơ bản: int (số nguyên), float (số thực), str (chuỗi), bool (True/False)
name = "Nam"
age = 19
gpa = 3.0
is_student = True   # True/False viết hoa chữ cái đầu

print(type(name), type(age), type(gpa), type(is_student))

# Ép kiểu (typecasting): int(), float(), str(), bool()
# input() luôn trả về str, muốn tính toán phải ép kiểu:
# num = int(input("Enter a number: "))
print(int("5") + 1)    # 6
print(bool(""))        # False (chuỗi rỗng và số 0 đều là False)
print(bool("False"))   # True (chuỗi không rỗng là True, kể cả khi nội dung là chữ "False")

# In chuỗi với f-string:
print(f"Hello {name}, age: {age}")


# --- 2. TOÁN TỬ SỐ HỌC & MODULE MATH ---
import math

x = 3.14
# Hàm có sẵn (built-in):
print(round(x))        # 3 (mặc định làm tròn về số nguyên gần nhất)
print(round(x, 1))     # 3.1 (làm tròn 1 chữ số thập phân)
# Số đuôi .5 áp dụng Banker's rounding (về số chẵn gần nhất):
print(round(2.5))      # 2
print(round(3.5))      # 4
# Số thực lưu trong máy không chính xác tuyệt đối nên có thể ra kết quả bất ngờ:
print(round(2.675, 2)) # 2.67 (không phải 2.68)
print(abs(-4))         # 4
print(pow(2, 3))       # 8
print(max(1, 2, 3), min(1, 2, 3))  # 3 1

# Hàm trong thư viện math:
print(math.pi)         # 3.14159...
print(math.sqrt(9))    # 3.0 (chỉ tính căn bậc 2; căn bậc n dùng x ** (1/n))
print(math.ceil(3.1))  # 4 (làm tròn lên)
print(math.floor(3.9)) # 3 (làm tròn xuống)


# --- 3. CÂU LỆNH ĐIỀU KIỆN (if / elif / else) ---
# Nhớ thụt lề (indentation) cho khối lệnh bên trong
# Toán tử logic:
#   and (và - giống && bên C++)
#   or  (hoặc - giống || bên C++)
#   not (phủ định - giống ! bên C++)
# Lưu ý: ghi đủ điều kiện ở 2 vế (x == 1 or x == 2, không viết x == 1 or 2,
# vì "2" luôn được coi là True nên điều kiện đó luôn đúng).
# Viết gọn hơn: x in (1, 2)

num = 5
is_even = (num % 2 == 0)  # Gán trực tiếp biểu thức so sánh ra True/False

if is_even:
    print("EVEN")
else:
    print("ODD")

# elif dùng khi có từ 3 nhánh trở lên
score = 75
if score >= 80:
    print("A")
elif score >= 60:
    print("B")
else:
    print("C")


# --- 4. BIỂU THỨC ĐIỀU KIỆN RÚT GỌN (TERNARY OPERATOR) ---
# Cú pháp: X if điều_kiện else Y
# Lưu ý: không viết lặp lại phép gán sau else (không viết else result = "ODD")
result = "EVEN" if num % 2 == 0 else "ODD"
print(result)
