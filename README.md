# HR Employee Attrition Analysis

Why do employees leave? This project cleans and validates 1,470 employee records from the
IBM HR Analytics dataset, loads them into a SQL database, and uses SQL and Python to find
the factors linked to attrition (employees leaving the company).

**Tools:** Python (pandas, matplotlib), SQL (SQLite), Markdown reports

## Key findings

| # | Finding |
|---|---------|
| 1 | **16.1%** of employees left the company (237 of 1,470). |
| 2 | Employees who work **overtime** left at **30.5%**, about **3 times** the rate of those who don't (**10.4%**). |
| 3 | **Entry-level (Job Level 1) employees working overtime** are the highest-risk group: **52.6%** left, vs **11.8%** of everyone else. |
| 4 | **New joiners** leave most: **29.8%** attrition in the first 0–2 years, falling to **8.1%** after 10+ years. |
| 5 | **Sales Representatives** have the highest attrition of any role (**39.8%**); Sales is the highest department (**20.6%**). |
| 6 | Employees who left earned about **30% less** on average (4,787 vs 6,833 monthly income). |
| 7 | **Frequent business travellers** left at **24.9%** vs **8.0%** for non-travellers; low job satisfaction (score 1) shows **22.8%** vs **11.3%** for the highest score. |

## Charts

| | |
|---|---|
| ![Overtime](charts/03_attrition_by_overtime.png) | ![Tenure](charts/04_attrition_by_tenure.png) |
| ![Department](charts/01_attrition_by_department.png) | ![Job roles](charts/02_top_job_roles.png) |
| ![Income](charts/05_income_left_vs_stayed.png) | |

## Project steps

1. **Clean and validate** (`src/01_clean_validate.py`)
   Checks for missing values, duplicate rows, duplicate employee IDs, allowed values
   (Yes/No columns) and value ranges; removes 3 constant columns that carry no information;
   adds an `AttritionFlag` (1 = left, 0 = stayed). Output: `reports/data_quality_report.md`.
2. **Load into SQL** (`src/02_load_sql.py`)
   Loads the clean data into a SQLite table called `employees`.
3. **Analyse with SQL** (`sql/analysis.sql`)
   9 queries using `GROUP BY`, aggregations (`COUNT`, `SUM`, `AVG`), `CASE WHEN` grouping,
   `ORDER BY` and `LIMIT`.
4. **Report and visualise** (`src/03_run_analysis.py`)
   Runs every query, saves the results to `reports/query_results.md`, and draws the charts.

## How to run

```bash
pip install -r requirements.txt
python src/01_clean_validate.py
python src/02_load_sql.py
python src/03_run_analysis.py
```

## Recommendations (based on the findings)

- Review overtime load for entry-level staff, the group with more than half leaving.
- Strengthen onboarding and check-ins in the first two years.
- Look at pay and travel load for Sales Representatives.

## Dataset

IBM HR Analytics Employee Attrition & Performance (fictional data created by IBM data
scientists), downloaded from IBM's public repository:
https://github.com/IBM/employee-attrition-aif360
