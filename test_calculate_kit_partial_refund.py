from app.rules import HELPERS


def _f():
    assert 'calculate_kit_partial_refund' in HELPERS, 'helper calculate_kit_partial_refund is not registered'
    return HELPERS['calculate_kit_partial_refund']['fn']


def test_calculate_kit_partial_refund_example_0():
    assert _f()(**{'kit_price': 10000, 'part_list_price': 2000, 'total_kit_list_price': 5000}) == 4000

def test_calculate_kit_partial_refund_example_1():
    assert _f()(**{'kit_price': 50000, 'part_list_price': 10000, 'total_kit_list_price': 20000}) == 25000


# --- examiner's edge cases ---
def test_refund_zero_kit_price():
    _f = lambda: calculate_kit_partial_refund
    assert _f()(kit_price=0, part_list_price=12345, total_kit_list_price=67890) == 0


def test_refund_zero_part_list_price():
    _f = lambda: calculate_kit_partial_refund
    assert _f()(kit_price=5000, part_list_price=0, total_kit_list_price=10000) == 0


def test_refund_full_kit_when_part_equals_total():
    _f = lambda: calculate_kit_partial_refund
    kit_price = 25000
    part = 8000
    total = 8000
    assert _f()(kit_price=kit_price, part_list_price=part, total_kit_list_price=total) == kit_price


def test_refund_just_below_total():
    _f = lambda: calculate_kit_partial_refund
    kit_price = 30000
    total = 10000
    part = total - 1  # 9999
    expected = (kit_price * part) // total
    assert _f()(kit_price=kit_price, part_list_price=part, total_kit_list_price=total) == expected


def test_refund_just_above_total():
    _f = lambda: calculate_kit_partial_refund
    kit_price = 30000
    total = 10000
    part = total + 1  # 10001
    expected = (kit_price * part) // total
    assert _f()(kit_price=kit_price, part_list_price=part, total_kit_list_price=total) == expected


def test_refund_division_by_zero_raises():
    _f = lambda: calculate_kit_partial_refund
    try:
        _f()(kit_price=1000, part_list_price=500, total_kit_list_price=0)
    except ZeroDivisionError:
        pass
    else:
        assert False, "Expected ZeroDivisionError when total_kit_list_price is zero"


def test_refund_large_numbers_boundary():
    _f = lambda: calculate_kit_partial_refund
    kit_price = 2_147_483_647  # max 32‑bit signed int
    part = 1_000_000_000
    total = 1_000_000_001
    expected = (kit_price * part) // total
    assert _f()(kit_price=kit_price, part_list_price=part, total_kit_list_price=total) == expected


def test_refund_example_one():
    _f = lambda: calculate_kit_partial_refund
    assert _f()(kit_price=10000, part_list_price=2000, total_kit_list_price=5000) == 4000


def test_refund_example_two():
    _f = lambda: calculate_kit_partial_refund
    assert _f()(kit_price=50000, part_list_price=10000, total_kit_list_price=20000) == 25000
