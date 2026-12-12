import csv
import sqlite3

def run_etl():
    seen_ids = set()
    clean_rows = []

    with open("data/raw_sales.csv", mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            order_id = row["order_id"].strip()
            amount = row["amount"].strip()

            # Skip duplicate order IDs or missing amounts
            if not order_id or order_id in seen_ids or not amount:
                continue

            seen_ids.add(order_id)
            clean_rows.append((
                int(order_id),
                row["order_date"].strip(),
                row["customer_name"].strip(),
                row["category"].strip(),
                float(amount)
            ))

    conn = sqlite3.connect("sales.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM orders")
    cursor.executemany("""
        INSERT INTO orders (order_id, order_date, customer_name, category, amount)
        VALUES (?, ?, ?, ?, ?)
    """, clean_rows)
    conn.commit()
    conn.close()
    print(f"Loaded {len(clean_rows)} clean records into database.")

if __name__ == "__main__":
    run_etl()