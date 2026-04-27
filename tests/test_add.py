import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from add import add


def test_add_positive():
    assert add(2, 3) == 5

def test_add_negative():
    assert add(-1, -4) == -5

def test_add_zero():
    assert add(0, 5) == 5
