import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. EXTRACT: Load the 6-month sales CSV
df = pd.read_csv("data/raw_sales.csv")

# 2. CLEAN: Remove duplicates, fill missing amounts, and extract Month
df = df.drop_duplicates()
df["amount"] = df["amount"].fillna(df.groupby("product")["amount"].transform("median"))
df["order_month"] = pd.to_datetime(df["order_date"]).dt.strftime("%Y-%m")

# 3. LOAD: Save clean data into SQLite
conn = sqlite3.connect("sales.db")
df.to_sql("clean_sales", conn, if_exists="replace", index=False)

# 4. ANALYZE WITH SQL: Monthly Revenue Trend + Month-over-Month Change (LAG)
monthly_query = """
WITH monthly_totals AS (
    SELECT 
        order_month,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(amount) AS revenue
    FROM clean_sales
    GROUP BY order_month
)
SELECT 
    order_month,
    total_orders,
    revenue,
    revenue - LAG(revenue, 1) OVER (ORDER BY order_month) AS mom_change
FROM monthly_totals
ORDER BY order_month;
"""
monthly_report = pd.read_sql_query(monthly_query, conn)
conn.close()

# 5. EXPORT & VISUALIZE: Save CSV report + Line Chart
monthly_report.to_csv("output/monthly_report.csv", index=False)

plt.figure(figsize=(8, 4))
plt.plot(monthly_report["order_month"], monthly_report["revenue"], marker="o", color="#2b5c8f")
plt.title("6-Month Retail Revenue Trend (Jun – Nov 2026)")
plt.xlabel("Month")
plt.ylabel("Revenue (INR)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.savefig("output/monthly_trend.png")
plt.show()