FREE_HOURS = 2
RATE = 182
DAILY_CAP = RATE * 5
MIN_LEN = 9
MAX_LEN = MIN_LEN + 4

def parking_fee(hours):
    """function parking return fee
    input : hours
    output : fee
    182"""
    if hours <= FREE_HOURS:
        return 0
    fee = RATE * (hours - FREE_HOURS)
    if fee > DAILY_CAP:
        fee = DAILY_CAP
    return fee


def is_valid_code(code):
    """function is_valid_code return
    input : code
    output : False & True
    182"""
    if len(code) < MIN_LEN:
        return False
    
    if len(code) > MAX_LEN:
        return False
    
    if " " in code:
        return False
    return True

def member_discount(visit):
    """funtion member_discount return discont price
    input : visit
    output : dicount price
    182"""
    if visit >= 6:
        return 10
    else:
        return 0
