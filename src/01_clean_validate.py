"""Step 1: Load the raw HR data, run data-quality checks, clean it, and write a data-quality report.

Run from the project root:  python src/01_clean_validate.py
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "hr_employee_attrition.csv"
CLEAN = ROOT / "data" / "clean" / "hr_clean.csv"
REPORT = ROOT / "reports" / "data_quality_report.md"

# Expected value ranges used for validation (from the dataset's data dictionary)
RANGE_CHECKS = {
    "Age": (18, 65),
    "Education": (1, 5),
    "EnvironmentSatisfaction": (1, 4),
    "JobInvolvement": (1, 4),
    "JobLevel": (1, 5),
    "JobSatisfaction": (1, 4),
    "PerformanceRating": (1, 4),
    "RelationshipSatisfaction": (1, 4),
    "WorkLifeBalance": (1, 4),
    "MonthlyIncome": (1, None),
}
ALLOWED_VALUES = {
    "Attrition": {"Yes", "No"},
    "OverTime": {"Yes", "No"},
    "Gender": {"Male", "Female"},
}


def main() -> None:
    # encoding="utf-8-sig" removes the hidden BOM character at the start of the file
    df = pd.read_csv(RAW, encoding="utf-8-sig")
    lines = ["# Data Quality Report", "", f"Source file: `{RAW.relative_to(ROOT)}`", ""]
    lines.append(f"- Rows loaded: **{len(df)}**, columns: **{df.shape[1]}**")

    # 1. Missing values
    missing = df.isna().sum()
    missing = missing[missing > 0]
    lines.append(f"- Columns with missing values: **{len(missing)}**"
                 + ("" if missing.empty else f" ({', '.join(missing.index)})"))

    # 2. Duplicates: full-row duplicates and duplicate employee IDs
    dup_rows = int(df.duplicated().sum())
    dup_ids = int(df["EmployeeNumber"].duplicated().sum())
    lines.append(f"- Duplicate rows: **{dup_rows}**; duplicate EmployeeNumber values: **{dup_ids}**")

    # 3. Allowed-value checks for Yes/No style columns
    for col, allowed in ALLOWED_VALUES.items():
        bad = int((~df[col].isin(allowed)).sum())
        lines.append(f"- `{col}` values outside {sorted(allowed)}: **{bad}**")

    # 4. Range checks for numeric columns
    range_issues = 0
    for col, (lo, hi) in RANGE_CHECKS.items():
        bad = df[col] < lo
        if hi is not None:
            bad |= df[col] > hi
        range_issues += int(bad.sum())
    lines.append(f"- Values outside expected ranges ({len(RANGE_CHECKS)} columns checked): **{range_issues}**")

    # 5. Constant columns carry no information -> remove them
    constant_cols = [c for c in df.columns if df[c].nunique() == 1]
    lines.append(f"- Constant columns removed: **{', '.join(constant_cols)}**")

    clean = df.drop(columns=constant_cols).drop_duplicates()
    # Helper column: 1 = left the company, 0 = stayed (makes SQL averages easy)
    clean["AttritionFlag"] = (clean["Attrition"] == "Yes").astype(int)

    lines += ["", f"Rows after cleaning: **{len(clean)}**, columns: **{clean.shape[1]}** "
              "(added `AttritionFlag`: 1 = left, 0 = stayed).", ""]

    CLEAN.parent.mkdir(parents=True, exist_ok=True)
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(CLEAN, index=False)
    REPORT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
