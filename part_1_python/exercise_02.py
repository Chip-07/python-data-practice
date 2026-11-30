điểm = float(input("Nhập điểm của bạn: "))
if điểm > 10 or điểm < 0:
    print("Điểm không hợp lệ.")
elif điểm >= 8:
    print("Xếp loại: Giỏi")
elif điểm >= 6.5:
    print("Xếp loại: Khá")
elif điểm >= 5:
    print("Xếp loại: Trung bình")
else:
    print("Xếp loại: Yếu")