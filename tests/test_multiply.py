import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from multiply import multiply


def test_multiply_positive():
    assert multiply(4, 5) == 20

def test_multiply_by_zero():
    assert multiply(7, 0) == 0

def test_multiply_negative():
    assert multiply(-2, 3) == -6
