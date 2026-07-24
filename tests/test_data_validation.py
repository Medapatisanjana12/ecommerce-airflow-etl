from etl_scripts.data_validation import validate_record


def test_valid_record():
    record = {
        "order_id": "ORD001",
        "item_price": 100,
        "quantity": 2,
        "order_date": "2026-07-20 10:00:00"
    }

    valid, error = validate_record(record)

    assert valid is True
    assert error == ""


def test_missing_order_id():
    record = {
        "order_id": "",
        "item_price": 100,
        "quantity": 2,
        "order_date": "2026-07-20 10:00:00"
    }

    valid, error = validate_record(record)

    assert valid is False
    assert error == "Missing order_id"


def test_negative_price():
    record = {
        "order_id": "ORD001",
        "item_price": -50,
        "quantity": 2,
        "order_date": "2026-07-20 10:00:00"
    }

    valid, error = validate_record(record)

    assert valid is False
    assert error == "Invalid item_price"


def test_invalid_quantity():
    record = {
        "order_id": "ORD001",
        "item_price": 100,
        "quantity": 0,
        "order_date": "2026-07-20 10:00:00"
    }

    valid, error = validate_record(record)

    assert valid is False
    assert error == "Invalid quantity"


def test_invalid_date():
    record = {
        "order_id": "ORD001",
        "item_price": 100,
        "quantity": 2,
        "order_date": "INVALID_DATE"
    }

    valid, error = validate_record(record)

    assert valid is False
    assert error == "Invalid order_date"
