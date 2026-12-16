from app.rules import HELPERS


def _f():
    assert 'calculate_refund_amount' in HELPERS, 'helper calculate_refund_amount is not registered'
    return HELPERS['calculate_refund_amount']['fn']


def test_calculate_refund_amount_example_0():
    assert _f()(**{'item_price': 10000, 'is_missing_parts': False, 'is_halden_error': True}) == 10000

def test_calculate_refund_amount_example_1():
    assert _f()(**{'item_price': 10000, 'is_missing_parts': False, 'is_halden_error': False}) == 9200

def test_calculate_refund_amount_example_2():
    assert _f()(**{'item_price': 10000, 'is_missing_parts': True, 'is_halden_error': True}) == 8500

def test_calculate_refund_amount_example_3():
    assert _f()(**{'item_price': 10000, 'is_missing_parts': True, 'is_halden_error': False}) == 7700


# --- examiner's edge cases ---
def test_full_refund_when_halden_error():
    assert _f()(item_price=12345, is_missing_parts=False, is_halden_error=True) == 12345


def test_label_fee_applied_without_missing_parts():
    # Example from the contract
    assert _f()(item_price=10000, is_missing_parts=False, is_halden_error=False) == 9200
    # Boundary: price exactly equal to the label fee
    assert _f()(item_price=800, is_missing_parts=False, is_halden_error=False) == 0
    # Just above the label fee
    assert _f()(item_price=801, is_missing_parts=False, is_halden_error=False) == 1
    # Price lower than the label fee should not go negative
    assert _f()(item_price=500, is_missing_parts=False, is_halden_error=False) == 0


def test_missing_parts_deduction_without_label_fee():
    # Example from the contract
    assert _f()(item_price=10000, is_missing_parts=True, is_halden_error=True) == 8500
    # Small price where 15% deduction is still an integer
    assert _f()(item_price=100, is_missing_parts=True, is_halden_error=True) == 85
    # Zero price
    assert _f()(item_price=0, is_missing_parts=True, is_halden_error=True) == 0


def test_missing_parts_and_label_fee_combined():
    # Example from the contract
    assert _f()(item_price=10000, is_missing_parts=True, is_halden_error=False) == 7700
    # Price where missing‑parts deduction leaves exactly the label fee
    # 800 (label fee) / 0.85 = 941.176..., using 941 cents gives 941*0.85 = 799 (floor) → result 0
    assert _f()(item_price=941, is_missing_parts=True, is_halden_error=False) == 0
    # Small price where both deductions would exceed the amount
    assert _f()(item_price=100, is_missing_parts=True, is_halden_error=False) == 0


def test_zero_price_returns_zero():
    assert _f()(item_price=0, is_missing_parts=False, is_halden_error=False) == 0
    assert _f()(item_price=0, is_missing_parts=True, is_halden_error=False) == 0
    assert _f()(item_price=0, is_missing_parts=False, is_halden_error=True) == 0
    assert _f()(item_price=0, is_missing_parts=True, is_halden_error=True) == 0


def test_large_price_without_approval_logic():
    # Price well above the $250 approval threshold; function should still compute the amount
    assert _f()(item_price=30000, is_missing_parts=False, is_halden_error=False) == 29200
    assert _f()(item_price=30000, is_missing_parts=True, is_halden_error=False) == 27400
    assert _f()(item_price=30000, is_missing_parts=False, is_halden_error=True) == 30000
    assert _f()(item_price=30000, is_missing_parts=True, is_halden_error=True) == 25500
