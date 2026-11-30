ds = input("Nhập danh sách số: ").split()
ds = [int(i) for i in ds]
ds.sort(reverse=True)

tim = False
for i in range(1, len(ds)):
    if ds[i] == ds[0]: continue
    tim = True
    print(ds[i])
    break

if tim == False: 
    print("Không có số lớn thứ 2")