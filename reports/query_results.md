# Query Results

## overall_attrition

|   employees |   left_company |   attrition_pct |
|------------:|---------------:|----------------:|
|        1470 |            237 |            16.1 |

## by_department

| Department             |   employees |   left_company |   attrition_pct |
|:-----------------------|------------:|---------------:|----------------:|
| Sales                  |         446 |             92 |            20.6 |
| Human Resources        |          63 |             12 |            19   |
| Research & Development |         961 |            133 |            13.8 |

## top_job_roles

| JobRole               |   employees |   left_company |   attrition_pct |
|:----------------------|------------:|---------------:|----------------:|
| Sales Representative  |          83 |             33 |            39.8 |
| Laboratory Technician |         259 |             62 |            23.9 |
| Human Resources       |          52 |             12 |            23.1 |
| Sales Executive       |         326 |             57 |            17.5 |
| Research Scientist    |         292 |             47 |            16.1 |

## by_overtime

| OverTime   |   employees |   left_company |   attrition_pct |
|:-----------|------------:|---------------:|----------------:|
| Yes        |         416 |            127 |            30.5 |
| No         |        1054 |            110 |            10.4 |

## income_left_vs_stayed

| Attrition   |   employees |   avg_monthly_income |   min_income |   max_income |
|:------------|------------:|---------------------:|-------------:|-------------:|
| No          |        1233 |                 6833 |         1051 |        19999 |
| Yes         |         237 |                 4787 |         1009 |        19859 |

## by_tenure

| tenure_group   |   employees |   attrition_pct |
|:---------------|------------:|----------------:|
| 0-2 years      |         342 |            29.8 |
| 3-5 years      |         434 |            13.8 |
| 6-10 years     |         448 |            12.3 |
| 10+ years      |         246 |             8.1 |

## by_job_satisfaction

|   JobSatisfaction |   employees |   attrition_pct |
|------------------:|------------:|----------------:|
|                 1 |         289 |            22.8 |
|                 2 |         280 |            16.4 |
|                 3 |         442 |            16.5 |
|                 4 |         459 |            11.3 |

## by_business_travel

| BusinessTravel    |   employees |   attrition_pct |
|:------------------|------------:|----------------:|
| Travel_Frequently |         277 |            24.9 |
| Travel_Rarely     |        1043 |            15   |
| Non-Travel        |         150 |             8   |

## overtime_and_low_level

| employee_group     |   employees |   attrition_pct |
|:-------------------|------------:|----------------:|
| Overtime + Level 1 |         156 |            52.6 |
| Everyone else      |        1314 |            11.8 |
