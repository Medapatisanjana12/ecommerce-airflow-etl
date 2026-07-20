import logging
from pathlib import Path
from datetime import datetime

import pandas as pd

from etl_scripts.db import get_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

DATA_PATH = Path("data/raw_orders")


def ingest_raw_data():
    conn = get_connection()
    cursor = conn.cursor()

    files = sorted(DATA_PATH.glob("*.csv"))

    logging.info(f"Found {len(files)} files")

    total = 0

    sql = """
    INSERT INTO raw_orders
    (
        order_id,
        customer_id,
        product_name,
        item_price,
        quantity,
        order_date,
        load_timestamp
    )
    VALUES
    (
        %s,%s,%s,%s,%s,%s,%s
    )
    ON DUPLICATE KEY UPDATE

        customer_id=VALUES(customer_id),
        product_name=VALUES(product_name),
        item_price=VALUES(item_price),
        quantity=VALUES(quantity),
        order_date=VALUES(order_date),
        load_timestamp=VALUES(load_timestamp);
    """

    for file in files:

        logging.info(f"Reading {file.name}")

        df = pd.read_csv(file)

        for _, row in df.iterrows():

            cursor.execute(
                sql,
                (
                    row["order_id"],
                    row["customer_id"],
                    row["product_name"],
                    row["item_price"],
                    row["quantity"],
                    row["order_date"],
                    datetime.utcnow()
                )
            )

            total += 1

    conn.commit()

    cursor.close()
    conn.close()

    logging.info(f"{total} records processed")


if __name__ == "__main__":
    ingest_raw_data()
