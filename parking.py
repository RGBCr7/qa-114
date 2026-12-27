FREE_HOURS=2 
RATE = 4
DAILY_CAP =RATE * 5
MIN_LEN =9
MAX_LEN = MIN_LEN + 4


def parking_fee_114(hours):
    """"get hours and return pay number -114"""
    if hours<= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee


def is_valid_code_114(code):
    """"get string of code and check number of character"""
    if len(code) < MIN_LEN:
        return False
    if len(code) > MAX_LEN:
        return False
    if " " in code:
        return False
    return True


def member_discount_114(visits):
    """"get number of visit and them show precent of offer"""
    if visits< 6:
        return 0
    return 10

