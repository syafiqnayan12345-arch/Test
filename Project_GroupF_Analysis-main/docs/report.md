## Figure 1: State Unemployment Ranking

### Research Question

Which states recorded the highest and lowest unemployment rates?

### Findings

The analysis shows clear differences in unemployment rates across Malaysian states.

W.P. Putrajaya recorded the lowest median unemployment rate at 1.20%, while Sabah recorded the highest median unemployment rate at 5.80%.

These findings indicate that labour market conditions vary across different regions of Malaysia.

### Conclusion

States such as Sabah and W.P. Labuan recorded relatively higher unemployment rates, while W.P. Putrajaya, Melaka, and Pulau Pinang recorded lower unemployment rates.

## Data Cleaning and Quality Checks

### Raw data

The raw file `lfs_state_sex.csv` has 1,908 rows and 10 columns: `state`, `sex`, `date`, `lf`,
`lf_employed`, `lf_unemployed`, `lf_outside`, `p_rate`, `u_rate` and `ep_ratio`. Each row describes
one state, one sex group (`both`, `male` or `female`) and one year. The raw data covers 1982–2025.
W.P. Labuan starts in 1992 and W.P. Putrajaya starts in 2011.

### Data checks

Seven checks run on the raw data before any cleaning (`src/load_check.py`). If any check fails,
the pipeline stops. All seven checks passed:

1. All 10 required columns are present.
2. No missing values in any of the 10 columns.
3. No duplicate (state, sex, date) rows.
4. `u_rate` is between 0 and 100.
5. All years are between 1982 and 2025.
6. `sex` contains only `both`, `male` and `female`.
7. There are 16 distinct states and federal territories.

### Cleaning steps

All cleaning is done in code (`src/clean.py`) and each decision is recorded in
`docs/decision_log.md`.

| Step | Action | Rows before → after cleaning |
|------|--------|---------------------|
| 1 | Remove extra spaces and lower-case `sex`; tidy `state` | 1,908 → 1,908 |
| 2 | Convert `date` to datetime and add a `year` column | 1,908 → 1,908 |
| 3 | Drop duplicate (state, sex, date) rows | 1,908 → 1,908 |
| 4 | Drop rows with missing `u_rate` | 1,908 → 1,908 |
| 5 | Keep only 2010–2025 | 1,908 → 765 |
| 6 | Reshape to wide format (one column per sex group) | 765 → 255 |

No duplicates or missing values were found, so steps 3 and 4 removed no rows. Step 5 was applied
because the research questions cover 2010–2025. The 765 rows that remain are 255 state-year pairs
× 3 sex groups. After the reshape, the number of rows was checked against the number of `both`
rows (255) with an `assert`.

### Notes for analysis

- Statistics across states must use a single sex group (usually `both`). Mixing `both`, `male` and
  `female` in one median does not describe any real group.
- After filtering, every state has 16 years (2010–2025), except W.P. Putrajaya, which has 15
  (2011–2025).

## Figure 2: Male and Female Unemployment Rates

### Research question

How wide is the gap between male and female unemployment rates, and how did it change from 2010 to 2025?

### Method

For each year, the median `u_rate` across states was calculated separately for `male` and `female`
(using the cleaned and reshaped data). The median is not weighted by state population, so it is not
the national unemployment rate.

### Findings

Female unemployment was higher than male unemployment in every year from 2010 to 2025. The gap was
between 0.15 and 0.90 percentage points. It was largest in 2010 and 2016 (0.90) and smallest in 2023
(0.15). From 2010 to 2019 the average gap was about 0.7 percentage points.

Both rates rose sharply in 2020–2021. The male rate went from 2.75% in 2019 to 4.00% in 2020, and the
female rate from 3.40% to 4.35%. Because the male rate rose by more (1.25 vs 0.95 percentage points),
the gap narrowed to 0.35 in 2020. After 2021 both rates fell, and in 2025 they were at their lowest
level of the period (male 2.35%, female 2.90%).

### Conclusion

Women had a higher median unemployment rate than men in every year of the period, but the gap was
smaller during and after the 2020–2021 increase than in the years before it. The data show what
happened, not why, so these results should not be read as causes.

### Limitations

- The median across states treats every state equally, regardless of its population.
- W.P. Putrajaya is included from 2011 only.
- The data are survey estimates, so small differences (for example 0.15 percentage points) should be
  read with care.

## Additional Analysis

# State Volatility Analysis

A volatility analysis was conducted to examine the stability of unemployment rates and labour force participation across Malaysian states.

States with larger standard deviations experienced greater fluctuations over the study period, while states with lower standard deviations demonstrated more stable labour market conditions.

The results provide additional insight beyond median unemployment rankings and help identify states with more consistent labour market performance between 2010 and 2025.