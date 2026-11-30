import pandas as pd

df = pd.read_csv('part_3_pandas/students.csv')
df["class"] = ["A", "A", "B", "B", "A", "B", "A"]
subject = ['math', 'physics', 'programming']
print(df.groupby('class')[subject].mean())

print(df.groupby('class')['programming'].max())

print(df.groupby('class')['Name'].count())

print(df.groupby('class')[subject].mean().mean(axis=1))