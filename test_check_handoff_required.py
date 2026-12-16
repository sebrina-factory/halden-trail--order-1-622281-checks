from app.rules import HELPERS


def _f():
    assert 'check_handoff_required' in HELPERS, 'helper check_handoff_required is not registered'
    return HELPERS['check_handoff_required']['fn']


def test_check_handoff_required_example_0():
    assert _f()(**{'is_safety_incident': False, 'is_legal_threat': False, 'is_payment_dispute': False, 'returns_in_90_days': 2}) == False

def test_check_handoff_required_example_1():
    assert _f()(**{'is_safety_incident': True, 'is_legal_threat': False, 'is_payment_dispute': False, 'returns_in_90_days': 0}) == True

def test_check_handoff_required_example_2():
    assert _f()(**{'is_safety_incident': False, 'is_legal_threat': False, 'is_payment_dispute': False, 'returns_in_90_days': 4}) == True


# --- examiner's edge cases ---
def test_all_false_zero_returns():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=0) is False


def test_safety_incident_triggers():
    _f = check_handoff_required
    assert _f(is_safety_incident=True,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=0) is True


def test_legal_threat_triggers():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=True,
              is_payment_dispute=False,
              returns_in_90_days=0) is True


def test_payment_dispute_triggers():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=True,
              returns_in_90_days=0) is True


def test_returns_below_threshold():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=2) is False


def test_returns_at_exact_threshold():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=3) is False


def test_returns_just_above_threshold():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=4) is True


def test_negative_returns_is_not_trigger():
    _f = check_handoff_required
    assert _f(is_safety_incident=False,
              is_legal_threat=False,
              is_payment_dispute=False,
              returns_in_90_days=-1) is False


def test_multiple_flags_one_true():
    _f = check_handoff_required
    assert _f(is_safety_incident=True,
              is_legal_threat=True,
              is_payment_dispute=False,
              returns_in_90_days=0) is True


def test_multiple_flags_all_true_and_high_returns():
    _f = check_handoff_required
    assert _f(is_safety_incident=True,
              is_legal_threat=True,
              is_payment_dispute=True,
              returns_in_90_days=10) is True
