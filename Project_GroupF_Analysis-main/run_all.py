"""Run the full data science pipeline from raw data to rendered Quarto dashboard."""

import argparse
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW_DATA = ROOT / "data" / "raw" / "lfs_state_sex.csv"
DASHBOARD_QMD = ROOT / "product" / "dashboard.qmd"
DASHBOARD_HTML = ROOT / "product" / "dashboard.html"

PIPELINE_STEPS = [
    ("1. Check raw data", ROOT / "src" / "load_check.py"),
    ("2. Clean data", ROOT / "src" / "clean.py"),
    ("3. Analyse data", ROOT / "src" / "analyse.py"),
    ("4. Generate figures", ROOT / "src" / "visualise.py"),
]


def run_step(label: str, script_path: Path) -> None:
    """Execute one Python pipeline script and stop immediately if it fails."""
    print(f"\n=== {label} ({script_path.relative_to(ROOT)}) ===", flush=True)
    result = subprocess.run([sys.executable, str(script_path)], cwd=ROOT)
    if result.returncode != 0:
        sys.exit(f"Pipeline stopped at: {label}")


def render_dashboard() -> None:
    """Render product/dashboard.qmd into a self-contained HTML dashboard."""
    print(f"\n=== 5. Render dashboard ({DASHBOARD_QMD.relative_to(ROOT)}) ===", flush=True)
    try:
        result = subprocess.run(
            ["quarto", "render", str(DASHBOARD_QMD)],
            cwd=ROOT,
        )
    except FileNotFoundError:
        sys.exit(
            "Error: 'quarto' command not found. Install Quarto (https://quarto.org/docs/get-started/) "
            "or run with --no-render to skip HTML generation."
        )
    if result.returncode != 0:
        sys.exit("Pipeline stopped: Quarto failed to render product/dashboard.qmd.")


def main() -> None:
    """Parse CLI flags and run all pipeline stages in order."""
    parser = argparse.ArgumentParser(description="Rebuild the STISK2023 project from raw data.")
    parser.add_argument(
        "--no-render",
        action="store_true",
        help="Run data checks, cleaning, analysis, and figures without rendering Quarto HTML.",
    )
    parser.add_argument(
        "--fetch",
        action="store_true",
        help="Re-download raw data via fetch_data.py before running the pipeline.",
    )
    args = parser.parse_args()

    start_time = time.perf_counter()

    fetch_script = ROOT / "fetch_data.py"
    if (args.fetch or not RAW_DATA.exists()) and fetch_script.exists():
        run_step("0. Fetch raw data", fetch_script)

    if not RAW_DATA.exists():
        sys.exit(f"Missing raw dataset: {RAW_DATA.relative_to(ROOT)}. Run fetch_data.py first.")

    for label, script_path in PIPELINE_STEPS:
        run_step(label, script_path)

    if not args.no_render:
        render_dashboard()
        print(f"\nDone! Output ready at: {DASHBOARD_HTML.relative_to(ROOT)}")
    else:
        print("\nDone! (--no-render used; skipped Quarto HTML rendering)")

    elapsed = time.perf_counter() - start_time
    print(f"Total runtime: {elapsed:.1f} seconds")


if __name__ == "__main__":
    main()