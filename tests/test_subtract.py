import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from subtract import subtract


def test_subtract_positive():
    assert subtract(10, 3) == 7

def test_subtract_negative():
    assert subtract(-1, -4) == 3

def test_subtract_zero():
    assert subtract(5, 0) == 5
