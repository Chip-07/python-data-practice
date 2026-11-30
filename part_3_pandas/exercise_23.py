import pandas as pd
import numpy as np

hs = pd.read_csv('part_3_pandas/students.csv')
hs['average'] = (hs['math'] + hs['physics'] + hs['programming'])/3
print(np.round(hs['average'], 2))
hs['result'] = hs['average'].apply(lambda x: 'Pass' if x >= 5 else 'Fail')
print(hs['result'])

print("Danh sách theo đtb giảm dần:\n", hs.sort_values(by='average', ascending=False))
print(f"Sinh viên có đtb cao nhất {hs['average'].max()} điểm là:\n{hs[hs['average'] == hs['average'].max()][['Name', 'average', 'result']].to_string(index=False)}")

print(f"Số sinh viên pass/fail: {hs['result'].value_counts()}")