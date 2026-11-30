import pandas as pd

hs = pd.read_csv('part_3_pandas/students.csv')
print(hs["Name"])
print(hs["math"])
print(hs["physics"])

print("\n3 sinh viên đầu tiên:")
print(hs.head(3))

print("\nSinh viên có điểm math lớn hơn hoặc bằng 8:")
print(hs[hs["math"] >= 8])

print("\nSinh viên có age lớn hơn hoặc bằng 21 và programming lớn hơn hoặc bằng 8:")
print(hs[(hs["age"] >= 21) & (hs['programming'] >= 8)])
print()

print(hs.loc[hs["math"] >= 8, ['Name', 'math']])
print(hs.iloc[:3, :3])