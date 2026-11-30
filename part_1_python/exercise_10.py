dssv = []
def themsv(masv, ten, diem):
    for sv in dssv:
        if sv['mssv'] == masv:
            print("Mã số sinh viên đã tồn tại, không thể thêm vào danh sách!")
            return
    dssv.append({"mssv": masv, 'ten': ten, 'avg': diem})
    print(f"Đã thêm sinh viên {masv} vào danh sách.")
def xoasv(masv):
    for sv in dssv:
        if sv['mssv'] == masv:
            dssv.remove(sv)
            print(f"Đã xoá sinh viên có mã số sinh viên {masv}.")
            return
    print(f"Không có sinh viên {masv} trong danh sách.")
def timsv(ten):
    timthay = False
    for sv in dssv:
        if ten.lower() in sv['ten'].lower():
            print(f"Tìm thấy {sv['ten']} - mssv: {sv['mssv']} - Điểm TB: {sv['avg']}")
            timthay = True
    if not timthay:
        print(f"Không tìm thấy {ten} trong danh sách.")
def hienthi():
    print("Danh sach sinh viên:")
    for i, sv in enumerate(dssv, start=1):
        print(f"{i}. Mã số sinh viên: {sv['mssv']} - Họ tên: {sv["ten"]} - Điểm trung bình: {sv['avg']}")
    if len(dssv) == 0:
        print("Danh sách trống!")

while True:
    print("\nCHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN")
    print("1. Thêm sinh viên")
    print('2. Xoá sinh viên')
    print('3. Tìm kiếm sinh viên')
    print('4. Hiển thị danh sách')
    print('5. Thoát chương trình')
    luachon = input("Nhập lựa chọn: ")
    if luachon == '1':
        masv = input("Nhập mã số sinh viên muốn thêm: ")
        ten = input("Nhập họ tên sinh viên: ")
        avg = input("Nhập điểm trung bình sinh viên: ")
        themsv(masv, ten, avg)
    elif luachon == '2':
        masv = input("Nhập mã số sinh viên muốn xoá: ")
        xoasv(masv)
    elif luachon == '3':
        ten = input("Nhập tên sinh viên muốn tìm: ")
        timsv(ten)
    elif luachon == '4':
        hienthi()
    elif luachon == '5':
        print("Đã thoát chương trình!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại.")