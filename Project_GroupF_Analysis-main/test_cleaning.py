from pathlib import Path
import pandas as pd
from src import load_check, clean

csv_path = Path(__file__).parent / "data" / "raw" / "lfs_state_sex.csv"
df = pd.read_csv(csv_path)
load_check.stop_if_failed(load_check.check_raw(df))

df_clean, log = clean.clean(df)
for step in log:
    print(step)
print(df_clean.dtypes)
print(clean.reshape_wide(df_clean).shape)

print(df_clean["year"].min(), df_clean["year"].max())
print(df_clean.groupby("state", observed=True)["year"].min())

print(df_clean.groupby("state", observed=True)["year"].agg(["min", "max", "nunique"]))