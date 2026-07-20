import csv
import random
from datetime import datetime, timedelta
from pathlib import Path
from faker import Faker

fake = Faker()

OUTPUT_DIR = Path("data/raw_orders")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

PRODUCTS = [
    "Laptop",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Phone",
    "Tablet",
    "Camera",
    "Headphones",
    "Speaker",
    "Printer"
]

ROWS_PER_FILE = 100
NUM_FILES = 5


def generate_row():
    return {
        "order_id": f"ORD{random.randint(100000,999999)}",
        "customer_id": f"CUST{random.randint(1000,9999)}",
        "product_name": random.choice(PRODUCTS),
        "item_price": round(random.uniform(50, 2000), 2),
        "quantity": random.randint(1, 5),
        "order_date": fake.date_time_between(
            start_date="-30d",
            end_date="now"
        ).strftime("%Y-%m-%d %H:%M:%S")
    }


def inject_bad_data(row):
    chance = random.randint(1, 100)

    if chance <= 5:
        row["item_price"] = -50

    elif chance <= 10:
        row["order_id"] = ""

    elif chance <= 15:
        row["quantity"] = -2

    elif chance <= 20:
        row["order_date"] = "INVALID_DATE"

    return row


for i in range(NUM_FILES):

    date = (datetime.today() - timedelta(days=i)).strftime("%Y%m%d")

    file_path = OUTPUT_DIR / f"orders_{date}.csv"

    with open(file_path, "w", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=[
                "order_id",
                "customer_id",
                "product_name",
                "item_price",
                "quantity",
                "order_date"
            ]
        )

        writer.writeheader()

        for _ in range(ROWS_PER_FILE):
            row = generate_row()
            row = inject_bad_data(row)
            writer.writerow(row)

print("Data generation completed.")
