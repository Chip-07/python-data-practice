tong = 0
tongchan = 0
print("Số nguyên từ 1 đến 100: ")
for i in range (1, 101):
    print(i, end=" ")
    tong += i
    if i % 2 == 0:
        tongchan += i
print("\nTổng các số nguyên từ 1 đến 100 là:", tong)
print("Tổng các số chẵn từ 1 đến 100 là:", tongchan)

n = int(input("Nhập bảng cửu chương bạn muốn in: "))
for i in range(1, 11):
    print(n, "x", i, "=", n * i)