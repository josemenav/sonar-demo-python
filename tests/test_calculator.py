import pytest
from app.calculator import add, divide, average

def test_add():
    assert add(2, 3) == 5

def test_divide_ok():
    assert divide(10, 2) == 5

def test_average():
    assert average([2, 4, 6]) == 4

# Test intencional para mostrar bug:
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)
