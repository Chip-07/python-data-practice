dshs = [
    {"ten": "A", "diem": 9.0},
    {"ten": "B", "diem": 8.0},
    {"ten": "C", "diem": 9.5},
    {"ten": "D", "diem": 7.0},
    {"ten": "E", "diem": 10.0},
]

print("Danh sach:")
for i, hs in enumerate(dshs, start=1):
    print(f"{i}. Tên: {hs["ten"]} - Điểm: {hs['diem']}")

maxdiem = dshs[0]
for hs in dshs:
    if maxdiem['diem'] < hs["diem"]:
        maxdiem = hs
print("Học sinh có số điểm cao nhất:", maxdiem['ten'], f"với {maxdiem['diem']} điểm")

tong = 0
for hs in dshs:
    tong += hs["diem"]
avg = tong / len(dshs)
print("Điểm trung bình cả lớp:", avg)

print("\nHọc sinh được 8 điểm trở lên:")
for hs in dshs:
    if hs["diem"] >= 8:    
        print(f"Tên: {hs["ten"]} - Điểm: {hs['diem']}")