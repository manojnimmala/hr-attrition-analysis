"""Step 3: Run every query in sql/analysis.sql, save the results, and draw charts.

Run from the project root:  python src/03_run_analysis.py
"""
import sqlite3
from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save charts to files without opening a window
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "hr.db"
SQL_FILE = ROOT / "sql" / "analysis.sql"
RESULTS = ROOT / "reports" / "query_results.md"
CHARTS = ROOT / "charts"


def load_queries(path: Path) -> dict:
    """Split analysis.sql into {name: query} using the '-- name:' markers."""
    queries, name, buf = {}, None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("-- name:"):
            if name:
                queries[name] = "\n".join(buf)
            name, buf = line.split(":", 1)[1].strip(), []
        elif name:
            buf.append(line)
    if name:
        queries[name] = "\n".join(buf)
    return queries


def bar_chart(df, x, y, title, filename, color="#4C72B0"):
    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(df[x].astype(str), df[y], color=color)
    ax.bar_label(bars, fmt="%.1f%%", padding=3)
    ax.set_title(title)
    ax.set_ylabel("Attrition rate (%)")
    ax.set_ylim(0, max(df[y]) * 1.25)
    ax.spines[["top", "right"]].set_visible(False)
    plt.xticks(rotation=15, ha="right")
    plt.tight_layout()
    fig.savefig(CHARTS / filename, dpi=150)
    plt.close(fig)


def main() -> None:
    CHARTS.mkdir(exist_ok=True)
    results = {}
    out = ["# Query Results", ""]
    with sqlite3.connect(DB) as conn:
        for name, sql in load_queries(SQL_FILE).items():
            df = pd.read_sql_query(sql, conn)
            results[name] = df
            out += [f"## {name}", "", df.to_markdown(index=False), ""]
    RESULTS.write_text("\n".join(out), encoding="utf-8")
    print("\n".join(out))

    bar_chart(results["by_department"], "Department", "attrition_pct",
              "Attrition rate by department", "01_attrition_by_department.png")
    bar_chart(results["top_job_roles"], "JobRole", "attrition_pct",
              "Top 5 job roles by attrition rate", "02_top_job_roles.png")
    bar_chart(results["by_overtime"], "OverTime", "attrition_pct",
              "Attrition rate: overtime vs no overtime", "03_attrition_by_overtime.png", "#DD8452")
    bar_chart(results["by_tenure"], "tenure_group", "attrition_pct",
              "Attrition rate by years at company", "04_attrition_by_tenure.png", "#55A868")

    inc = results["income_left_vs_stayed"]
    fig, ax = plt.subplots(figsize=(6, 4))
    bars = ax.bar(inc["Attrition"].map({"No": "Stayed", "Yes": "Left"}), inc["avg_monthly_income"],
                  color=["#4C72B0", "#C44E52"])
    ax.bar_label(bars, fmt="%.0f", padding=3)
    ax.set_title("Average monthly income: stayed vs left")
    ax.set_ylabel("Average monthly income")
    ax.spines[["top", "right"]].set_visible(False)
    plt.tight_layout()
    fig.savefig(CHARTS / "05_income_left_vs_stayed.png", dpi=150)
    plt.close(fig)
    print(f"\nCharts saved to {CHARTS.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
