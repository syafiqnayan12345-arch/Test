# Proposal: Comparison of Unemployment Rates and Labour Force Participation Gaps by State and Sex in Malaysia (2010–2025)

## User and Decision
- **Target user:** Final-year public university students in Malaysia (both male and female graduates).
- **Decision:** Identify target states that offer lower unemployment rates and stable labour force participation across sexes before submitting first-job applications.

## Research Questions
1. Which states recorded the lowest and highest median unemployment rates (`u_rate`) between 2010 and 2025, and how wide is the gap between male (`male`) and female (`female`) workers?
2. How have labour force participation rates (`p_rate`) and unemployed rate (`u_rate`) changed by sex from 2010 to 2025 and To what extent has increased female labor force participation driven overall changes in (`ep_ratio`) across key Malaysian states over the past decade?

## Product Choice
- **Option B:** Graph page (`product/graphs.qmd`)

## Team Roles (Project_Group_F)
- **Data lead:** Nurul Athirah Binti Mohd Rozali (Owns Stage 2: `fetch_data.py` & `docs/data_card.md`; Reviews Cleaning)
- **Cleaning lead:** Nur Hidayatul Aisya binti Jusoh(Owns Stage 3: `src/load_check.py`, `src/clean.py` & `docs/decision_log.md`; Reviews Data Card & Checks)
- **Analysis lead:** Sharifah Zulaikha binti Syed Zafrol Rizal (Owns Stage 4: `src/analyse.py`; Reviews Graphs)
- **Graphs lead:** Muhammad Syafiq bin Azharul Nayan (Owns Stage 5: `src/visualise.py` & `docs/graph_checklist.md`; Reviews Analysis)
- **Product lead:** Member 5 (Owns Stage 6: `product/graphs.qmd`, `run_all.py` & `README.md`; Reviews Full Fresh Run)