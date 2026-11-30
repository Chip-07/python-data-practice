import pandas as pd

data = {"id": ["SV01", "SV02", "SV03", "SV04"],
        "name": ["An", "Binh", "Cuong", "Dung"],
        "age": [20, None, 21, 22],
        "score": [8, 7, None, 9]
}
df = pd.DataFrame(data)

data2 = {"id": ["SV01", "SV02", "SV04", "SV05"],
        "major": ["CNTT", "Kinh tế", "AI", "Cơ khí"],
}
df2 = pd.DataFrame(data2)

inner = pd.merge(df, df2, on='id', how='inner')
left = pd.merge(df, df2, on='id', how='left')
outer = pd.merge(df, df2, on='id', how='outer')
print(inner)
print(left)
print(outer)