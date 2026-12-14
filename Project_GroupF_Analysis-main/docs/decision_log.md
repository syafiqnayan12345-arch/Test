# Decision Log(Project_Group_F)

Owner: Aisya (Cleaning lead). Every cleaning decision is made in code (`src/clean.py`).


## Cleaning decisions

| # | Date | Decision | Rows before → after | Reason | Code |
|---|------|----------|---------------------|--------|------|
| 1 | 2026-12-11 | Strip extra spaces and lower-case `sex`; tidy `state` | 1908 → 1908 | Typos in text would split one group into two | `clean.clean` |
| 2 | 2026-12-11 | Convert `date` to datetime, add `year` | 1908 → 1908 | Needed for sorting, trends and statistics | `clean.clean` |
| 3 | 2026-12-11 | Drop duplicate (state, sex, date) rows | 1908 → 1908 | One row = one state, one sex group, one year. No duplicates found | `clean.clean` |
| 4 | 2026-12-11 | Drop rows with missing `u_rate` | 1908 → 1908 | A rate that is missing cannot be used. None missing | `clean.clean` |
| 5 | 2026-12-11 | Keep only years 2010–2025 (`year >= 2010`) | 1908 → 765 | Research questions cover 2010–2025; raw data starts in 1982 | `clean.clean` |
| 6 | 2026-12-11 | Reshape to wide (one column per sex group) | 765 → 255 | To compare male vs female; 255 = rows where sex is `both`, checked with `assert` | `clean.reshape_wide` |

## Data checks (src/load_check.py)

| # | Check | Result on raw data |
|---|-------|--------------------|
| 1 | Required columns present | PASS |
| 2 | No missing values | PASS |
| 3 | No duplicate (state, sex, date) | PASS |
| 4 | `u_rate` between 0 and 100 | PASS |
| 5 | Years between 1982 and 2025 (raw data) | PASS |
| 6 | `sex` only has both / female / male | PASS |
| 7 | 16 states | PASS |

## Notes for other members

- `sex` has three groups (both / female / male). Any statistic across states must filter to ONE group
  (usually `both`), otherwise the three groups are mixed together.
- Raw data is 1982–2025. After cleaning we keep 2010–2025 only (765 rows = 255 state-year pairs × 3 sex groups).
- W.P. Putrajaya starts in 2011 (no 2010 data), so it has 15 years while all other states have 16.
  Mention this in the report when comparing states.
- No duplicates and no missing `u_rate` were found, so those two steps removed 0 rows.
- All 10 columns (state, sex, date, lf, lf_employed, lf_unemployed, lf_outside, p_rate, u_rate, ep_ratio) have no missing values in the raw data.

## Feedback received and what we did

| Checkpoint | Feedback | Our action |
|------------|----------|------------|
| C1 | | |
| C2 | | |
| C3 | | |