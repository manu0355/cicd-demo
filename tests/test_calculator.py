import pytest

from app.calculator import add, divide, multiply, power, square_root, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5.0


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(5, 0)


def test_power():
    assert power(2, 3) == 8


def test_square_root():
    assert square_root(9) == 3.0


def test_square_root_negative():
    with pytest.raises(ValueError, match="Cannot take square root of negative"):
        square_root(-1)
