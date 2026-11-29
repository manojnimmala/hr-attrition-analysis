"""Step 2: Load the cleaned CSV into a SQLite database table called `employees`.

Run from the project root:  python src/02_load_sql.py
"""
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean" / "hr_clean.csv"
DB = ROOT / "data" / "hr.db"


def main() -> None:
    df = pd.read_csv(CLEAN)
    with sqlite3.connect(DB) as conn:
        df.to_sql("employees", conn, if_exists="replace", index=False)
        count = conn.execute("SELECT COUNT(*) FROM employees").fetchone()[0]
    print(f"Loaded {count} rows into table 'employees' in {DB.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
