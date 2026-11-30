import pandas as pd

data = {"name": ["An", "Binh", "Cuong", "Dung"],
        "age": [20, None, 21, 22],
        "score": [8, 7, None, 9]
}
df = pd.DataFrame(data)
print(df.isna())
print(df.isna().sum())

df2 = df.copy()
df2['age'] = df2["age"].fillna(df2["age"].mean())
df2['score'] = df2["score"].fillna(df2["score"].mean())
print(df2)

df3 = df.dropna().copy()
print(df3)