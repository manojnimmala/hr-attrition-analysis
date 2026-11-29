-- HR Employee Attrition Analysis: SQL queries (SQLite)
-- Each query starts with a "-- name:" line so the Python runner can label the results.

-- name: overall_attrition
-- Overall attrition rate across the company
SELECT COUNT(*) AS employees,
       SUM(AttritionFlag) AS left_company,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees;

-- name: by_department
-- Attrition rate by department
SELECT Department,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS left_company,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY Department
ORDER BY attrition_pct DESC;

-- name: top_job_roles
-- Top 5 job roles with the highest attrition rate
SELECT JobRole,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS left_company,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY JobRole
ORDER BY attrition_pct DESC
LIMIT 5;

-- name: by_overtime
-- Does working overtime affect attrition?
SELECT OverTime,
       COUNT(*) AS employees,
       SUM(AttritionFlag) AS left_company,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY OverTime
ORDER BY attrition_pct DESC;

-- name: income_left_vs_stayed
-- Average and median-style comparison of monthly income: left vs stayed
SELECT Attrition,
       COUNT(*) AS employees,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income,
       MIN(MonthlyIncome) AS min_income,
       MAX(MonthlyIncome) AS max_income
FROM employees
GROUP BY Attrition;

-- name: by_tenure
-- Attrition by years at the company (grouped with CASE WHEN)
SELECT CASE
           WHEN YearsAtCompany <= 2 THEN '0-2 years'
           WHEN YearsAtCompany <= 5 THEN '3-5 years'
           WHEN YearsAtCompany <= 10 THEN '6-10 years'
           ELSE '10+ years'
       END AS tenure_group,
       COUNT(*) AS employees,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY tenure_group
ORDER BY MIN(YearsAtCompany);

-- name: by_job_satisfaction
-- Attrition by job satisfaction score (1 = low, 4 = very high)
SELECT JobSatisfaction,
       COUNT(*) AS employees,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY JobSatisfaction
ORDER BY JobSatisfaction;

-- name: by_business_travel
-- Attrition by business travel frequency
SELECT BusinessTravel,
       COUNT(*) AS employees,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY BusinessTravel
ORDER BY attrition_pct DESC;

-- name: overtime_and_low_level
-- High-risk group: overtime + job level 1 (entry level)
SELECT CASE WHEN OverTime = 'Yes' AND JobLevel = 1 THEN 'Overtime + Level 1'
            ELSE 'Everyone else' END AS employee_group,
       COUNT(*) AS employees,
       ROUND(100.0 * AVG(AttritionFlag), 1) AS attrition_pct
FROM employees
GROUP BY employee_group
ORDER BY attrition_pct DESC;
