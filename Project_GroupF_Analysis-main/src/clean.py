#CleanData.ipynb
from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/lfs_state_sex.csv")
PROCESSED_DIR = Path("data/processed")
CLEAN_PATH = PROCESSED_DIR / "lfs_clean.csv"

START_YEAR = 2010
END_YEAR = 2025


def clean_data(raw_path: Path = RAW_PATH, output_path: Path = CLEAN_PATH):
    df = pd.read_csv(raw_path)
    raw_rows = len(df)

    log = [("start", len(df))]

    #Clean the format
    df["state"] = df["state"].astype(str).str.strip()
    df["sex"] = df["sex"].astype(str).str.strip().str.lower()
    df["year"] = pd.to_datetime(df["date"]).dt.year
    df["state"] = df["state"].astype("category")

    # Know current after remove duplicate
    df = df.drop_duplicates(["state", "sex", "date"])
    log.append(("after drop duplicates", len(df)))

    df = df.dropna(subset=["u_rate"])
    log.append(("after drop missing u_rate", len(df)))

    # Rule 1: Restrict to balanced 2010-2025 study window (16 states, no missing years)
    df_window = df[(df["year"] >= START_YEAR) & (df["year"] <= END_YEAR)].copy()
    dropped_pre_2010 = len(df_window)
    log.append((f"after keep year >= {START_YEAR}", dropped_pre_2010))

    # Rule 2: Exclude aggregate sex == "both" to prevent double counting across sexes
    df_clean = df_window[df_window["sex"].isin(["male", "female"])].copy()
    dropped_both = len(df_clean)
    log.append((f"after remove sex=both", dropped_both))

    # Add readable sex label and sort chronologically by state, sex, and year
    df_clean["sex_label"] = df_clean["sex"].map({"male": "Male", "female": "Female"})
    ordered_cols = [
        "state",
        "sex",
        "sex_label",
        "year",
        "date",
        "lf",
        "lf_employed",
        "lf_unemployed",
        "lf_outside",
        "p_rate",
        "u_rate",
        "ep_ratio",
    ]

    #Clean new dataset
    df_clean = (
            df_clean[ordered_cols]
            .sort_values(["state", "sex", "year"])
            .reset_index(drop=True)
    )

    # Save cleaned dataset to data/processed/
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(output_path, index=False)

    print(f"filtered window ({START_YEAR}-{END_YEAR})  {len(df_window):,} rows (dropped {dropped_pre_2010:,})")
    print(f"cleaned (state x sex x year)  {len(df_clean):,} rows (dropped {dropped_both:,} 'both')")
    return df_clean, log

#Run the data
clean_data(RAW_PATH)