import json
from datetime import datetime

import pandas as pd

from etl_scripts.db import get_connection
from etl_scripts.data_validation import validate_record
def calculate_total_order_value(item_price, quantity):
    return float(item_price) * int(quantity)


def transform_and_validate_data():
    """
    Reads records from raw_orders,
    validates them,
    stores invalid records in error_records,
    returns a DataFrame of valid records.
    """

    conn = get_connection()

    raw_df = pd.read_sql(
        "SELECT * FROM raw_orders",
        conn
    )

    valid_rows = []

    cursor = conn.cursor()

    for _, row in raw_df.iterrows():

        record = row.to_dict()

        is_valid, error = validate_record(record)

        if is_valid:

            record["total_order_value"] = (
                float(record["item_price"])
                * int(record["quantity"])
            )

            record["processed_timestamp"] = datetime.now()

            valid_rows.append(record)

        else:

            cursor.execute(
                """
                INSERT INTO error_records
                (
                    source_data,
                    error_message,
                    detected_at
                )
                VALUES (%s,%s,%s)
                """,
                (
                    json.dumps(record, default=str),
                    error,
                    datetime.now(),
                ),
            )

    conn.commit()

    cursor.close()

    conn.close()

    return pd.DataFrame(valid_rows)
