from etl_scripts.transform_logic import calculate_total_order_value


def test_total_order_value():
    assert calculate_total_order_value(100, 2) == 200


def test_decimal_price():
    assert calculate_total_order_value(199.99, 3) == 599.97


def test_zero_quantity():
    assert calculate_total_order_value(100, 0) == 0


def test_float_price():
    assert calculate_total_order_value(49.50, 4) == 198.0
