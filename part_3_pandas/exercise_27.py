from pathlib import Path
import pandas as pd

folder = Path(__file__).resolve().parent
(folder / "diem1.csv").write_text("Name,score\nAn,8\nBinh,7\n")
(folder / "diem2.csv").write_text("Name,score\nBinh,7\nCuong,9\n")
(folder / "diem3.csv").write_text("Name,score\nDung,6\nLan,10\n")

df = pd.concat([pd.read_csv(folder / f"diem{i}.csv") for i in range(1, 4)])
df = df.drop_duplicates().reset_index(drop=True)
df.to_csv(folder / "merged.csv", index=False)