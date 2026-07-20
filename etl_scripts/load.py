from datetime import datetime
import logging

from etl_scripts.transform_logic import transform_data
from etl_scripts.db import get_connection

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


def load_fact_data_incrementally():
    df = transform_data()

    conn = get_connection()
    cursor = conn.cursor()

    sql = """
    INSERT INTO fact_orders
    (
        order_id,
        customer_id,
        product_name,
        total_order_value,
        order_date,
        processed_timestamp
    )
    VALUES
    (
        %s,%s,%s,%s,%s,%s
    )
    ON DUPLICATE KEY UPDATE

        customer_id=VALUES(customer_id),
        product_name=VALUES(product_name),
        total_order_value=VALUES(total_order_value),
        order_date=VALUES(order_date),
        processed_timestamp=VALUES(processed_timestamp);
    """

    count = 0

    for _, row in df.iterrows():

        cursor.execute(
            sql,
            (
                row["order_id"],
                row["customer_id"],
                row["product_name"],
                row["total_order_value"],
                row["order_date"],
                datetime.now()
            )
        )

        count += 1

    conn.commit()

    cursor.close()
    conn.close()

    logging.info(f"{count} records loaded into fact_orders")


if __name__ == "__main__":
    load_data()
