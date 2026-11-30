import numpy as np
arr = np.arange(1, 21)
m1 = np.zeros((3, 3))
m2 = np.ones((4, 4))
arr2 = np.arange(2, 51, 2)

print(f"[a1] Shape: {arr.shape}, Kích thước: {arr.size}, Số chiều: {arr.ndim}, Kiểu dữ liệu: {arr.dtype}")
print(f"[m1] Shape: {m1.shape}, Kích thước: {m1.size}, Số chiều: {m1.ndim}, Kiểu dữ liệu: {m1.dtype}")
print(f"[m2] Shape: {m2.shape}, Kích thước: {m2.size}, Số chiều: {m2.ndim}, Kiểu dữ liệu: {m2.dtype}")
print(f"[a2] Shape: {arr2.shape}, Kích thước: {arr2.size}, Số chiều: {arr2.ndim}, Kiểu dữ liệu: {arr2.dtype}")