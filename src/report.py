import os
import sqlite3
from openpyxl import Workbook

def generate_report():
    os.makedirs("output", exist_ok=True)
    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            category,
            COUNT(order_id) AS total_orders,
            SUM(amount) AS total_revenue,
            ROUND(AVG(amount), 2) AS avg_order_value
        FROM orders
        GROUP BY category
        ORDER BY total_revenue DESC
    """)
    rows = cursor.fetchall()
    conn.close()

    wb = Workbook()
    ws = wb.active
    ws.title = "Sales Summary"

    headers = ["Category", "Total Orders", "Total Revenue", "Avg Order Value"]
    ws.append(headers)
    print(f"{headers[0]:<15} {headers[1]:<14} {headers[2]:<15} {headers[3]}")
    print("-" * 60)

    for row in rows:
        ws.append(list(row))
        print(f"{row[0]:<15} {row[1]:<14} {row[2]:<15.2f} {row[3]:.2f}")

    output_path = "output/sales_summary.xlsx"
    wb.save(output_path)
    print(f"\nReport saved to {output_path}")

if __name__ == "__main__":
    generate_report()