import pytest

from simplecalc import Calculator, add, divide, multiply, power, subtract


def test_operations_basic():
    assert add(2, 3) == 5
    assert subtract(10, 4) == 6
    assert multiply(3, 5) == 15
    assert power(2, 3) == 8
    with pytest.raises(ValueError):
        divide(1, 0)


def test_calculate_expression():
    calc = Calculator()
    assert calc.calculate("2 + 3 * 4") == 14.0
    assert calc.calculate("-2 + (3 ** 2)") == 7.0
    assert calc.calculate("10 / 4") == 2.5


def test_invalid_and_unsafe_expressions():
    calc = Calculator()
    with pytest.raises(ValueError):
        calc.calculate("")
    with pytest.raises(ValueError):
        calc.calculate("2 +")
    with pytest.raises(ValueError):
        calc.calculate("abs(-1)")  # function calls are not allowed


def test_division_by_zero_in_expression():
    calc = Calculator()
    with pytest.raises(ValueError):
        calc.calculate("10 / 0")
