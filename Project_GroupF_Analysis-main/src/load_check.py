## Check dataset
import sys
import pandas as pd
from pathlib import Path
RAW_PATH = Path("data/raw/lfs_state_sex.csv")
COLS = ["state", "sex", "date", "lf", "lf_employed", "lf_unemployed",
        "lf_outside", "p_rate", "u_rate", "ep_ratio"]

df = pd.read_csv(RAW_PATH)
def check_dataset(df):
    """Run raw data checks, print PASS/FAIL, and stop the pipeline if any check fails."""
    if not set(COLS) >= set(df.columns):
        results = {"Required columns present": False}
    else:
        rate = pd.to_numeric(df["u_rate"], errors="coerce")
        year = pd.to_datetime(df["date"], errors="coerce").dt.year

        results = {
            "Required columns present": True,
            "No missing values": bool(df[COLS].notna().all().all()),
            "No duplicate rows": not df.duplicated(["state", "sex", "date"]).any(),
            "u_rate between 0 and 100": bool(rate.between(0, 100).all()),
            "Years between 1982 and 2025": bool(year.between(1982, 2025).all()),
            "sex is both/female/male": set(df["sex"].str.strip().str.lower()) <= {"both","female", "male"},
            "16 states": df["state"].str.strip().nunique() == 16,
        }

    for name, ok in results.items():
        print("PASS" if ok else "FAIL", name)

    if not all(results.values()):
        sys.exit("Checks failed - pipeline stopped.")

check_dataset(df)