## Analyze.py
import pandas as pd
from pathlib import Path

DATA_PATH = Path("data/processed/lfs_clean.csv")
OUTPUT_DIR = Path("outputs/tables")

# Five major regional labour markets selected for Research Question 2
KEY_STATES = [
    "W.P. Kuala Lumpur",
    "Johor",
    "Pulau Pinang",
]

def analyse(clean_path: Path = DATA_PATH, tables_dir: Path = OUTPUT_DIR):
    """Generate four summary CSV tables answering Research Questions 1 and 2."""
    if not clean_path.exists():
        raise FileNotFoundError(f"Cleaned dataset not found at {clean_path}. Run src/clean.py first.")

    df = pd.read_csv(clean_path)

    # ==============================================
    # TABLE 1
    # STATISTIC SUMMARY
    # ==============================================    

    state_sex_summary = (
        df.groupby(["state", "sex", "sex_label"], as_index=False)
        .agg(
            years_count=("year", "count"),
            median_u_rate=("u_rate", "median"),
            median_p_rate=("p_rate", "median"),
            median_ep_ratio=("ep_ratio", "median"),
        )
        .round(2)
    )
    state_sex_summary.to_csv(
                OUTPUT_DIR / "state_sex_summary.csv",
                index=False
    )
    # ==============================================
    # TABLE 2
    # STATE If_unemplyed AND GENDER GAP
    # ==============================================

    state_ranking = (
        df.groupby("state", as_index=False)
        .agg(
            overall_median_u_rate=("u_rate", "median"),
        )
        .sort_values("overall_median_u_rate")
        .round(2)
    )

    pivoted_u = state_sex_summary.pivot(index="state", columns="sex_label", values="median_u_rate").reset_index()
    pivoted_u = pivoted_u.rename(columns={"Female": "female_median_u_rate", "Male": "male_median_u_rate"})

    pivoted_p = state_sex_summary.pivot(index="state", columns="sex_label", values="median_p_rate").reset_index()
    pivoted_p = pivoted_p.rename(columns={"Female": "female_median_p_rate", "Male": "male_median_p_rate"})

    state_gender_gaps = (
        state_ranking.merge(pivoted_u, on="state")
        .merge(pivoted_p, on="state")
    )
    state_gender_gaps["u_rate_gap_f_minus_m"] = (
        state_gender_gaps["female_median_u_rate"] - state_gender_gaps["male_median_u_rate"]
    )
    state_gender_gaps["p_rate_gap_m_minus_f"] = (
        state_gender_gaps["male_median_p_rate"] - state_gender_gaps["female_median_p_rate"]
    )
    state_gender_gaps = (
        state_gender_gaps.sort_values("overall_median_u_rate", ascending=True)
        .round(2)
        .reset_index(drop=True)
    )
    state_gender_gaps.to_csv(
            OUTPUT_DIR / "state_gender_gap.csv",
            index=False
    )

    # ==============================================
    # TABLE 3
    # ANNUAL MEDIANS
    # ==============================================

    annual_medians = (
        df.groupby(["year","sex", "sex_label"])
        .agg(
            median_u_rate=("u_rate", "median"),
            median_p_rate=("p_rate", "median"),
            median_ep_ratio=("ep_ratio", "median")
        )
        .reset_index()
        .round(2)
    )

    annual_medians.to_csv(
        OUTPUT_DIR / "annual_medians.csv",
        index=False
    )

    # ==============================================
    # TABLE 4
    # KEY STATE ANALYSIS
    # ==============================================

    three_key_state = (
    df[df["state"].isin(KEY_STATES)][
        ["state", "sex", "sex_label", "year", "u_rate", "p_rate", "ep_ratio", "lf", "lf_unemployed"]
    ]
    .sort_values(["state", "sex_label", "year"])
    .round(2)
    .reset_index(drop=True)
    )

    three_key_state.to_csv(
        OUTPUT_DIR / "three_key_state.csv",
        index=False
    )

    print("Analysis completed")


analyse(DATA_PATH, OUTPUT_DIR)
