scores = [7.5, 8.0, 6.5, 9.0, 5.5, 8.5, 7.0, 9.5]
avg = sum(scores) / len(scores)
print("Điểm trung bình của danh sách:", avg)
print("Điểm lớn nhất:", max(scores))
print("Điểm nhỏ nhất:", min(scores))
print("SX tăng dần:", sorted(scores))

dem = 0
for score in scores:
    if score >= 8:
        dem += 1
print("Số lượng điểm >= 8:", dem)

diem = []
for score in scores:
    if score >= 7:
        diem.append(score)
print("Các điểm >= 7:", diem)