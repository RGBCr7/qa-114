from parking import parking_fee_114, is_valid_code_114


def test_free_hours_114():
    assert parking_fee_114(1) == 0  # boundary
    assert parking_fee_114(2) == 0  # boundary
    assert parking_fee_114(3) == 4  # normal


def test_normal_hours_114():
    assert parking_fee_114(4) == 8  # normal


def test_high_hours_114():
    assert parking_fee_114(6) == 16  # boundary
    assert parking_fee_114(5) == 12  # normal
    assert parking_fee_114(7) == 20  # boundary


def test_zero_hours_114():
    assert parking_fee_114(0) == 0  # special


# def test_is_valid_code_114():
#     assert is_valid_code_114(" ") is False
#     assert is_valid_code_114("csadcd1 2") is False
#     assert is_valid_code_114("a1b2c3d4") is False
#     assert is_valid_code_114("1sd") is False
#     assert is_valid_code_114("keyhanrajabalizadeh114") is True