transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
transaction = transaction.strip()
parts = transaction.split("|")
student_name = parts[0].title()
code = parts[1].upper()
amount = parts[2]
status = parts[3].lower()
print("Họ Tên:", student_name)
print("Mã học viên:", code)
print("Số tiền:", amount)
print("Trạng thái:", status)
