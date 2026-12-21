
import csv
import sqlite3

INPUT_FILE = "sales.csv"
DATABASE = "sales.db"
REJECTED_FILE = "rejected_records.csv"


def create_database():
    connection = sqlite3.connect(DATABASE)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS sales (
            order_id INTEGER PRIMARY KEY,
            customer TEXT NOT NULL,
            amount REAL NOT NULL
        )
    """)

    connection.commit()
    return connection


def process_data(connection):
    valid_records = []
    rejected_records = []

    with open(INPUT_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                order_id = int(row["order_id"])
                customer = row["customer"].strip()
                amount = float(row["amount"])

                if not customer:
                    raise ValueError("Customer name is empty")

                if amount < 0:
                    raise ValueError("Negative amount")

                valid_records.append(
                    (order_id, customer, amount)
                )

            except (ValueError, TypeError) as error:
                rejected_records.append([
                    row.get("order_id", ""),
                    row.get("customer", ""),
                    row.get("amount", ""),
                    str(error)
                ])

    inserted = 0

    for record in valid_records:
        try:
            connection.execute("""
                INSERT INTO sales
                VALUES (?, ?, ?)
            """, record)
            inserted += 1

        except sqlite3.IntegrityError:
            rejected_records.append([
                record[0], record[1], record[2],
                "Duplicate order ID"
            ])

    connection.commit()

    with open(REJECTED_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Order ID", "Customer", "Amount", "Reason"
        ])
        writer.writerows(rejected_records)

    print("\nETL PIPELINE COMPLETED")
    print("-" * 35)
    print("Valid records inserted:", inserted)
    print("Rejected records:", len(rejected_records))

    cursor = connection.execute(
        "SELECT SUM(amount) FROM sales"
    )
    total = cursor.fetchone()[0] or 0

    print(f"Total sales: Rs. {total:.2f}")
    print("Database:", DATABASE)
    print("Rejected report:", REJECTED_FILE)


def main():
    connection = create_database()
    process_data(connection)
    connection.close()


if __name__ == "__main__":
    main()
