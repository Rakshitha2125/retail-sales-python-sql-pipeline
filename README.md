# 6-Month Retail Sales ETL & Trend Analysis (Python + SQL)

An end-to-end Data Analyst portfolio project that ingests 6 months of retail sales transactions (June–November 2026), automates data cleaning in Python, stores structured tables in SQLite, and executes SQL window functions (`CTE`, `LAG`) to track month-over-month revenue growth.

![6-Month Retail Revenue Trend](output/monthly_trend.png)

## Key Insights
* **Observation Period:** 515 raw transactions across 4 categories (Electronics, Furniture, Clothing, Groceries) from June to November 2026.
* **Data Cleaning:** Removed duplicate records and imputed missing transaction amounts using product-level medians.
* **Revenue Trend:** Revenue dipped in July (~₹16.3 Lakhs) before rebounding sharply in August (~₹21.5 Lakhs) and growing for four consecutive months to peak above **₹24.2 Lakhs** in November.

## Tech Stack & Structure
* **Python (`pandas`, `matplotlib`):** Data cleaning, date parsing, and automated chart export.
* **SQL (`sqlite3`):** Relational storage (`sales.db`), Common Table Expressions (`CTE`), and `LAG()` window functions.
* **How to Run:**
  ```bash
  pip install pandas matplotlib
  python src/etl.py
  python src/report.py