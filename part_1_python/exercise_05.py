def dtb(student):
    return sum(student["scores"]) / len(student["scores"])

student = {"name": "Chip",    
           "age": 19,  
           "scores": [8.0, 8.5, 9.25]}
print("Tên:", student["name"])
avg = sum(student["scores"]) / len(student["scores"])
print("Điểm trung bình:", avg)
student["major"] = "Công nghệ thông tin"
print(student)
student["age"] += 1
print("Tuổi sau khi tăng:", student["age"])
dtb_score = dtb(student)
print("Điểm trung bình (sử dụng hàm dtb):", dtb_score)