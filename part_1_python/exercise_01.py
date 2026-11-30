tên = "Thảo Nguyên"
tuổi = 19
chiều_cao = 1.56
cân_nặng = 51
print("Tên:", tên, "| Kiểu dữ liệu:", type(tên))
print("Tuổi:", tuổi, "| Kiểu dữ liệu:", type(tuổi))
print("Chiều cao:", chiều_cao, "| Kiểu dữ liệu:", type(chiều_cao))
print("Cân nặng:", cân_nặng, "| Kiểu dữ liệu:", type(cân_nặng))

BMI = cân_nặng / (chiều_cao ** 2)
print("Chỉ số BMI:", round(BMI, 2))