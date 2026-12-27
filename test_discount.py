from parking import member_discount_114


def test_member_discount_114():
    assert test_member_discount_114(6) == 10 
    assert test_member_discount_114(1) == 0
    assert test_member_discount_114(10) == 10
    assert test_member_discount_114(5) == 0

