import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

DATA_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"


def run_pipeline(
    source: str = DATA_URL,
    db_path: str = "tips.db",
    xlsx_path: str = "capstone_report.xlsx",
    chart_path: str = "daily_tips.png",
) -> dict:
    # 1. Extract & Clean (Pandas)
    df = pd.read_csv(source).dropna()
    df["tip_pct"] = ((df["tip"] / df["total_bill"]) * 100).round(2)

    # 2. Load into SQLite & Run SQL Analytics
    conn = sqlite3.connect(db_path)
    df.to_sql("tips", conn, if_exists="replace", index=False)

    sql = """
        SELECT
            day,
            COUNT(*) AS total_orders,
            ROUND(SUM(total_bill), 2) AS total_revenue,
            ROUND(AVG(tip_pct), 2) AS avg_tip_pct,
            RANK() OVER (ORDER BY SUM(total_bill) DESC) AS revenue_rank
        FROM tips
        GROUP BY day;
    """
    summary = pd.read_sql_query(sql, conn)
    conn.close()

    # 3. Export Excel & Chart
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned_Data", index=False)
        summary.to_excel(writer, sheet_name="Daily_Summary", index=False)

    summary.plot(x="day", y="total_revenue", kind="bar", color="teal", title="Revenue by Day")
    plt.ylabel("Revenue ($)")
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    return {
        "rows": int(len(df)),
        "total_revenue": float(summary["total_revenue"].sum()),
        "top_day": str(summary.iloc[0]["day"]),
    }


if __name__ == "__main__":
    print("Capstone KPIs:", run_pipeline())
