from app.rules import HELPERS


def _f():
    assert 'get_return_eligibility' in HELPERS, 'helper get_return_eligibility is not registered'
    return HELPERS['get_return_eligibility']['fn']


def test_get_return_eligibility_example_0():
    assert _f()(**{'days_since_delivery': 10, 'is_final_sale': False, 'is_defective': False}) == 'full_refund'

def test_get_return_eligibility_example_1():
    assert _f()(**{'days_since_delivery': 45, 'is_final_sale': False, 'is_defective': False}) == 'store_credit_or_exchange'

def test_get_return_eligibility_example_2():
    assert _f()(**{'days_since_delivery': 5, 'is_final_sale': True, 'is_defective': False}) == 'deny'

def test_get_return_eligibility_example_3():
    assert _f()(**{'days_since_delivery': 5, 'is_final_sale': True, 'is_defective': True}) == 'full_refund'


# --- examiner's edge cases ---
def test_full_refund_on_delivery_day():
    # day 0 is delivery day, within the 30‑day window
    assert get_return_eligibility(days_since_delivery=0,
                                  is_final_sale=False,
                                  is_defective=False) == "full_refund"


def test_full_refund_on_last_day_of_window():
    # exactly at the 30‑day limit
    assert get_return_eligibility(days_since_delivery=30,
                                  is_final_sale=False,
                                  is_defective=False) == "full_refund"


def test_store_credit_on_first_day_of_late_window():
    # day 31 is the first day after the full‑refund window
    assert get_return_eligibility(days_since_delivery=31,
                                  is_final_sale=False,
                                  is_defective=False) == "store_credit_or_exchange"


def test_store_credit_on_last_day_of_late_window():
    # day 60 is the last day of the late‑return window
    assert get_return_eligibility(days_since_delivery=60,
                                  is_final_sale=False,
                                  is_defective=False) == "store_credit_or_exchange"


def test_default_deny_one_day_past_late_window():
    # day 61 is outside any defined window – should be denied
    assert get_return_eligibility(days_since_delivery=61,
                                  is_final_sale=False,
                                  is_defective=False) == "deny"


def test_final_sale_denied_when_not_defective():
    # final‑sale item, not defective – always denied regardless of timing
    assert get_return_eligibility(days_since_delivery=5,
                                  is_final_sale=True,
                                  is_defective=False) == "deny"


def test_final_sale_full_refund_when_defective_within_window():
    # final‑sale item that is defective – refund applies (example case)
    assert get_return_eligibility(days_since_delivery=5,
                                  is_final_sale=True,
                                  is_defective=True) == "full_refund"


def test_final_sale_full_refund_when_defective_on_window_boundary():
    # defective final‑sale item on the exact 30‑day limit
    assert get_return_eligibility(days_since_delivery=30,
                                  is_final_sale=True,
                                  is_defective=True) == "full_refund"


def test_final_sale_denied_on_boundary_when_not_defective():
    # final‑sale, non‑defective on the last day of the full‑refund window
    assert get_return_eligibility(days_since_delivery=30,
                                  is_final_sale=True,
                                  is_defective=False) == "deny"


def test_non_final_sale_defective_item_behaves_like_normal():
    # defect status does not change the policy for non‑final‑sale items
    assert get_return_eligibility(days_since_delivery=10,
                                  is_final_sale=False,
                                  is_defective=True) == "full_refund"


def test_negative_days_treated_as_within_window():
    # day before delivery (negative) should still qualify for full refund
    assert get_return_eligibility(days_since_delivery=-1,
                                  is_final_sale=False,
                                  is_defective=False) == "full_refund"
