from datetime import datetime


def validate_record(record):
    """
    Validate a single order record.
    Returns (True, "") if valid, otherwise (False, error_message).
    """

    if not record["order_id"] or str(record["order_id"]).strip() == "":
        return False, "Missing order_id"

    if record["item_price"] is None or float(record["item_price"]) <= 0:
        return False, "Invalid item_price"

    if record["quantity"] is None or int(record["quantity"]) <= 0:
        return False, "Invalid quantity"

    try:
        datetime.strptime(str(record["order_date"]), "%Y-%m-%d %H:%M:%S")
    except Exception:
        return False, "Invalid order_date"

    return True, ""
