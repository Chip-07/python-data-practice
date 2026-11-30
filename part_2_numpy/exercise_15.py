import numpy as np

a = np.round(np.random.uniform(0, 100.0, size = 1000), 4)
print(a)
print("Trung bình:", np.mean(a))
print("Phương sai:", np.var(a))
print("Số giá trị lớn hơn 50:", np.sum(a > 50))
print("10 số lớn nhất:", np.sort(a)[::-1][:10])

b = np.round(np.random.uniform(0, 100.0, size = 10000), 4).reshape(100, 100)
print(b)