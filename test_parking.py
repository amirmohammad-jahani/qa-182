from parking import *

def test_parking_fee():
    assert parking_fee(4) == 364  # noemal case
    assert parking_fee(2) == 0  #boundary
    assert parking_fee(3) == 182  #boundary
    assert parking_fee(6) == 728  #boundary
    assert parking_fee(7) == 910  #boundary
    assert parking_fee(8) == 910  #boundary
    assert parking_fee(0) == 0  #special case


def test_is_valid():
    assert is_valid_code("12345678") == False
    assert is_valid_code("123456789") == True
    assert is_valid_code("1234567891234") == True
    assert is_valid_code("12345678912345") == False
    assert is_valid_code("") == False
    assert is_valid_code(" ") == False
    

def test_member_discount():
    assert member_discount(6) == 10
    assert member_discount(5) == 0
    assert member_discount(3) == 0
    assert member_discount(11) == 10
