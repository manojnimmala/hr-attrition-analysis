# Data Quality Report

Source file: `data/raw/hr_employee_attrition.csv`

- Rows loaded: **1470**, columns: **35**
- Columns with missing values: **0**
- Duplicate rows: **0**; duplicate EmployeeNumber values: **0**
- `Attrition` values outside ['No', 'Yes']: **0**
- `OverTime` values outside ['No', 'Yes']: **0**
- `Gender` values outside ['Female', 'Male']: **0**
- Values outside expected ranges (10 columns checked): **0**
- Constant columns removed: **EmployeeCount, Over18, StandardHours**

Rows after cleaning: **1470**, columns: **33** (added `AttritionFlag`: 1 = left, 0 = stayed).
