import random

patient_name = input("Nhập tên bệnh nhân: ")
gender = input("Nhập giới tính: ")
birth_year_raw = input("Nhập năm sinh: ")
phone = input("Nhập số điện thoại: ")
email = input("Nhập email: ")
symptom = input("Nhập triệu chứng ban đầu: ")
cost_raw = input("Nhập chi phí khám: ")

birth_year = int(birth_year_raw.strip())
cost = float(cost_raw.strip())

random_suffix = random.randint(100, 999)
patient_code = f"BN{birth_year}{random_suffix}"

print("\n--- THỂ BỆNH NHÂN ---")
print(f"Mã BN      : {patient_code}")
print()
print(f"Tên        : {patient_name} ({type(patient_name).__name__})")
print(f"Giới tính  : {gender} ({type(gender).__name__})")
print(f"Năm sinh   : {birth_year} ({type(birth_year).__name__})")
print(f"Điện thoại : {phone} ({type(phone).__name__})")
print(f"Email      : {email} ({type(email).__name__})")
print(f"Triệu chứng: {symptom} ({type(symptom).__name__})")
print(f"Chi phí    : {cost} VND ({type(cost).__name__})")