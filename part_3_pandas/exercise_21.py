import pandas as pd

hs = pd.read_csv('part_3_pandas/students.csv')
print(hs.head())
print(hs.tail(3))

print("Số hàng:", hs.shape[0])
print("Số cột:", hs.shape[1])

hs.info()
print(hs.describe())