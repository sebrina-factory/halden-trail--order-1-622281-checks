from app.rules import HELPERS


def _f():
    assert 'requires_manual_approval' in HELPERS, 'helper requires_manual_approval is not registered'
    return HELPERS['requires_manual_approval']['fn']


def test_requires_manual_approval_example_0():
    assert _f()(**{'amount_cents': 24999}) == False

def test_requires_manual_approval_example_1():
    assert _f()(**{'amount_cents': 25000}) == True

def test_requires_manual_approval_example_2():
    assert _f()(**{'amount_cents': 30000}) == True


# --- examiner's edge cases ---
def test_zero_amount_returns_false():
    assert _f(amount_cents=0) is False


def test_one_cent_below_limit_returns_false():
    assert _f(amount_cents=1) is False


def test_just_below_limit_returns_false():
    # 1 cent less than $250.00
    assert _f(amount_cents=24_999) is False


def test_exact_limit_returns_true():
    # Exactly $250.00
    assert _f(amount_cents=25_000) is True


def test_just_above_limit_returns_true():
    # 1 cent more than $250.00
    assert _f(amount_cents=25_001) is True


def test_large_amount_always_requires_approval():
    assert _f(amount_cents=1_000_000) is True


def test_negative_amount_returns_false():
    # Negative amounts are not expected to require approval
    assert _f(amount_cents=-1) is False
