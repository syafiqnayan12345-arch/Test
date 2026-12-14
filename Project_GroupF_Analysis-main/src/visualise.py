"""Generate all five figures using separate modular methods and save them."""

from pathlib import Path
import pandas as pd              # To read and handle the CSV data
import matplotlib.pyplot as plt  # To build, customize, and save the charts
import seaborn as sns            # To style and draw modern charts

# Set input and output folder paths
TABLES_DIR = Path("outputs/tables")
FIGURES_DIR = Path("outputs/figures")


def plot_fig1_state_unemployment_ranking(annual_state_medians: pd.DataFrame, out_dir: Path) -> None:
    """Figure 1: Horizontal bar chart of median unemployment rate by state."""
    sns.reset_defaults()

    # Use 'u_rate' if available, otherwise fall back to 'overall_median_u_rate'
    rate_col = "u_rate" if "u_rate" in annual_state_medians.columns else "overall_median_u_rate"

    # 1. Create the figure and axis
    fig, ax = plt.subplots(figsize=(10, 8))

    # 2. Draw the horizontal bar chart
    ax.barh(
        annual_state_medians["state"],
        annual_state_medians[rate_col],
        color="#16a085"
    )

    # 3. Add value labels next to each bar
    for i, value in enumerate(annual_state_medians[rate_col]):
        ax.text(
            value + 0.05,
            i,
            f"{value:.2f}",
            va="center"
        )

    # 4. Add chart title and x-axis label
    plt.title(
        "Putrajaya Recorded the Lowest Median Unemployment Rate While Sabah Recorded the Highest"
    )
    plt.xlabel("Median Unemployment Rate (%)")

    # 5. Adjust layout and save the chart
    plt.tight_layout()
    plt.savefig(out_dir / "fig1_state_unemployment_ranking.png", dpi=300)
    plt.close()


def plot_fig2_participation_rate(annual_df: pd.DataFrame, out_dir: Path) -> None:
    """Figure 2: Labour Force Participation Rate by Sex (2010–2025)."""
    df = annual_df.copy()

    # 1. Set a clean background style for the chart
    sns.set_theme(style="whitegrid")

    # 2. Create a wider figure so all 16 year labels have plenty of space
    plt.figure(figsize=(13, 5.5))

    # 3. Draw the multi-line chart for Labour Force Participation Rate by sex
    sns.lineplot(
        data=df,
        x="year",                # Horizontal axis: Year (2010 to 2025)
        y="median_p_rate",       # Vertical axis: Median participation rate (%)
        hue="sex_label",         # Separate lines and colors for Male and Female
        palette={"Male": "#1f77b4", "Female": "#e377c2"},  # Clear colors for each sex
        marker="o",              # Add dots on every year
        linewidth=2.5            # Make the lines slightly thicker
    )

    # 4. Loop through every row in the dataset to add a value label on every dot
    for index, row in df.iterrows():
        plt.text(
            x=row["year"],
            y=row["median_p_rate"] + 1.2,      # Place text slightly above each dot
            s=f"{row['median_p_rate']:.1f}%",  # Format number to 1 decimal place
            ha="center",                       # Center the text horizontally on the dot
            fontsize=8.5,                      # Keep font size neat so labels do not overlap
            fontweight="bold",
            color="#333333"
        )

    # 5. Add chart title, axis labels, and place legend in empty bottom-right space
    plt.title("Labour Force Participation Rate by Sex (2010–2025)", fontsize=14, fontweight="bold")
    plt.xlabel("Year", fontsize=11)
    plt.ylabel("Participation Rate (%)", fontsize=11)
    plt.legend(title="Sex", loc="lower right")

    # 6. Show every year on the x-axis and adjust the y-axis range
    plt.xticks(df["year"].unique(), rotation=45)
    plt.ylim(35, 90)

    # 7. Adjust layout and save the chart
    plt.tight_layout()
    plt.savefig(out_dir / "fig2_participation_rate_by_sex.png", dpi=300)
    plt.close()


def plot_fig3_state_gender_gap(gaps_df: pd.DataFrame, out_dir: Path) -> None:
    """Figure 3: Median Unemployment Rate by State and Sex (Dumbbell Plot)."""
    # Reset seaborn theme so whitegrid from Figure 2 does not alter this chart's grid
    sns.reset_defaults()

    # 1. Reverse the row order so Melaka appears at the top and Sabah at the bottom
    df = gaps_df.iloc[::-1]

    # 2. Create the figure (width=10.5, height=6.8 inches)
    plt.figure(figsize=(10.5, 6.8))

    # 3. Draw the grey horizontal line connecting Male and Female rates for each state
    plt.hlines(
        y=df["state"],
        xmin=df["male_median_u_rate"],
        xmax=df["female_median_u_rate"],
        color="grey",
        alpha=0.8,
        linewidth=2,
        zorder=1   # Put the line behind the markers
    )

    # 4. Plot Male markers (blue circle)
    plt.scatter(
        df["male_median_u_rate"],
        df["state"],
        color="#0072B2",          # Blue color
        marker="o",               # Circle shape
        s=95,                     # Marker size
        label="Male (circle)",
        zorder=2                  # Put the markers on top of the line
    )

    # 5. Plot Female markers (orange square)
    plt.scatter(
        df["female_median_u_rate"],
        df["state"],
        color="#D55E00",          # Orange color
        marker="s",               # Square shape
        s=95,                     # Marker size
        label="Female (square)",
        zorder=2                  # Put the markers on top of the line
    )

    # 6. Add value labels next to every marker without overlapping
    for index, row in df.iterrows():
        male_val = row["male_median_u_rate"]
        female_val = row["female_median_u_rate"]

        if male_val <= female_val:
            # Male is on the left, Female is on the right
            plt.text(male_val - 0.14, row["state"], f"{male_val:.2f}%", va="center", ha="right", fontsize=8.5, color="#0072B2", fontweight="bold")
            plt.text(female_val + 0.14, row["state"], f"{female_val:.2f}%", va="center", ha="left", fontsize=8.5, color="#D55E00", fontweight="bold")
        else:
            # Female is on the left, Male is on the right (for W.P. Kuala Lumpur & W.P. Labuan)
            plt.text(female_val - 0.14, row["state"], f"{female_val:.2f}%", va="center", ha="right", fontsize=8.5, color="#D55E00", fontweight="bold")
            plt.text(male_val + 0.14, row["state"], f"{male_val:.2f}%", va="center", ha="left", fontsize=8.5, color="#0072B2", fontweight="bold")

    # 7. Add title, legend, x-axis label, and vertical grid lines
    plt.title(
        "Female Median Unemployment Exceeded Male Rates in Most Malaysian States",
        loc="left",
        fontsize=12,
        fontweight="bold",
        pad=28
    )
    plt.legend(
        frameon=False,            # Remove the box around the legend
        ncol=2,                   # Place legend items side by side
        loc="upper left",
        bbox_to_anchor=(0, 1.06), # Position legend right below the title
        fontsize=10
    )
    plt.xlabel("Median Unemployment Rate, 2010–2025 (%)", fontsize=10.5, fontweight="bold")
    plt.xlim(0, 8.6)
    plt.grid(axis="x", linestyle=":", alpha=0.5)

    # 8. Remove the top and right borders for a cleaner look
    sns.despine()

    # 9. Adjust spacing and save the chart
    plt.tight_layout()
    plt.savefig(out_dir / "fig3_state_gender_gap.png", dpi=300)
    plt.close()


def plot_fig4_unemployment_rate(annual_df: pd.DataFrame, out_dir: Path) -> None:
    """Figure 4: Labour Force Unemployment Rate by Sex (2010–2025)."""
    df = annual_df.copy()

    # 1. Set a clean background style for the chart
    sns.set_theme(style="whitegrid")

    # 2. Create a wider figure so all 16 year labels have plenty of space
    plt.figure(figsize=(13, 5.5))

    # 3. Draw the multi-line chart for Unemployment Rate by sex
    sns.lineplot(
        data=df,
        x="year",                # Horizontal axis: Year (2010 to 2025)
        y="median_u_rate",       # Vertical axis: Median unemployment rate (%)
        hue="sex_label",         # Separate lines and colors for Male and Female
        palette={"Male": "#e82b86", "Female": "#7cb342"},  # Clear colors for each sex
        marker="o",              # Add dots on every year
        linewidth=2.5            # Make the lines slightly thicker
    )

    # 4. Add a value label on every dot without overlapping
    for index, row in df.iterrows():
        # Put Female labels slightly above the dot, and Male labels slightly below
        offset = 0.13 if row["sex_label"] == "Female" else -0.22
        plt.text(
            x=row["year"],
            y=row["median_u_rate"] + offset,
            s=f"{row['median_u_rate']:.1f}%",  # Use single quotes inside the f-string
            ha="center",
            fontsize=8.5,
            fontweight="bold",
            color="#333333"
        )

    # 5. Add chart title, axis labels, and legend
    plt.title("Labour Force Unemployment Rate by Sex (2010–2025)", fontsize=14, fontweight="bold")
    plt.xlabel("Year", fontsize=11)
    plt.ylabel("Unemployment Rate (%)", fontsize=11)
    plt.legend(title="Sex", loc="upper left")

    # 6. Show every year on the x-axis and set the y-axis range to match u_rate (2.35% - 4.40%)
    plt.xticks(df["year"].unique(), rotation=45)
    plt.ylim(1.5, 5.2)

    # 7. Adjust layout and save the chart
    plt.tight_layout()
    plt.savefig(out_dir / "fig4_unemployment_rate_by_sex.png", dpi=300)
    plt.close()


def plot_fig5_female_participation_vs_ep_ratio(three_states_df: pd.DataFrame, out_dir: Path) -> None:
    """Figure 5: Female Participation (p_rate) vs. Overall EP Ratio across 3 key states (2010–2025)."""
    df = three_states_df.copy()

    # 1. Calculate Overall Employment-to-Population Ratio (ep_ratio) for both sexes combined
    # Working-age population = lf / (p_rate / 100), Employed = lf - lf_unemployed
    df["working_age_pop"] = df["lf"] / (df["p_rate"] / 100)
    df["employed"] = df["lf"] - df["lf_unemployed"]

    overall = df.groupby(["state", "year"], as_index=False)[["employed", "working_age_pop"]].sum()
    overall["overall_ep_ratio"] = (overall["employed"] / overall["working_age_pop"]) * 100

    # 2. Get Female p_rate and combine with Overall ep_ratio
    female = df[df["sex_label"] == "Female"][["state", "year", "p_rate"]]
    data = overall.merge(female, on=["state", "year"])

    # 3. Set a clean style and create 3 wider side-by-side panels so all 16 years fit clearly
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 3, figsize=(17, 5.5), sharey=True)

    states = ["W.P. Kuala Lumpur", "Johor", "Pulau Pinang"]
    all_years = sorted(data["year"].unique())  # Get every year from 2010 to 2025

    # 4. Loop through each state and draw the two solid lines
    for ax, state_name in zip(axes, states):
        sub = data[data["state"] == state_name].sort_values("year")

        # Shade the past decade (2015–2025) gently in the background
        ax.axvspan(2015, 2025, color="#f0f4f8", alpha=0.8, zorder=0)

        # Line 1: Overall EP Ratio (Both Sexes Combined)
        ax.plot(
            sub["year"], sub["overall_ep_ratio"],
            color="#0072B2", marker="D", markersize=4.5, linewidth=2.3,
            label="Overall EP Ratio (Both Sexes)"
        )

        # Line 2: Female Participation Rate (p_rate)
        ax.plot(
            sub["year"], sub["p_rate"],
            color="#D55E00", marker="o", markersize=4.5, linewidth=2.3,
            label="Female Participation Rate (p_rate)"
        )

        # Set panel title, show every year from 2010 to 2025 rotated at 45 degrees, and y-axis range
        ax.set_title(state_name, fontsize=12, fontweight="bold")
        ax.set_xlabel("Year", fontsize=10)
        ax.set_xticks(all_years)
        ax.set_xticklabels(all_years, rotation=45, fontsize=8.5)
        ax.set_ylim(38, 80)

    # 5. Add shared y-axis label, main title, and top legend
    axes[0].set_ylabel("Rate / Ratio (%)", fontsize=11, fontweight="bold")
    fig.suptitle(
        "Female Participation (p_rate) vs. Overall Employment-to-Population Ratio (ep_ratio), 2010–2025",
        fontsize=13, fontweight="bold", y=1.02
    )
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.96), ncol=2, frameon=False, fontsize=10)

    # 6. Adjust spacing and save the chart into out_dir
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    plt.savefig(out_dir / "fig5_female_participation_vs_ep_ratio.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def build_all_figures(tables_dir: Path = TABLES_DIR, figures_dir: Path = FIGURES_DIR) -> int:
    """Load summary tables and generate all five PNG figures."""
    figures_dir.mkdir(parents=True, exist_ok=True)

    annual_df = pd.read_csv(tables_dir / "annual_medians.csv")
    gaps_df = pd.read_csv(tables_dir / "state_gender_gap.csv")
    three_states_df = pd.read_csv(tables_dir / "three_key_state.csv")

    # Load annual_state_medians.csv if present, otherwise use gaps_df
    state_medians_path = tables_dir / "annual_state_medians.csv"
    annual_state_medians = pd.read_csv(state_medians_path) if state_medians_path.exists() else gaps_df

    plot_fig1_state_unemployment_ranking(annual_state_medians, figures_dir)
    plot_fig2_participation_rate(annual_df, figures_dir)
    plot_fig3_state_gender_gap(gaps_df, figures_dir)
    plot_fig4_unemployment_rate(annual_df, figures_dir)
    plot_fig5_female_participation_vs_ep_ratio(three_states_df, figures_dir)

    count = 5
    print(f"figures saved {count}")
    return count


if __name__ == "__main__":
    build_all_figures()