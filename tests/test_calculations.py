import pytest
from app.calculation import Calculation
from app.exceptions import DivisionByZeroError, InvalidOperationError

@pytest.mark.parametrize("op, a, b, expected", [
    ("add", 3, 4, 7),
    ("subtract", 10, 3, 7),
    ("multiply", 3, 4, 12),
    ("divide", 10, 2, 5),
    ("power", 2, 3, 8),
    ("root", 4, 2, 2),
])
def test_perform_returns_correct_result(op, a, b, expected):
    calc = Calculation(op, a, b)
    assert calc.perform() == expected

def test_perform_stores_result():
    calc = Calculation("add", 1, 2)
    calc.perform()
    assert calc.result == 3

def test_perform_stores_timestamp():
    calc = Calculation("add", 1, 2)
    calc.perform()
    assert calc.timestamp is not None

def test_to_dict_returns_correct_keys():
    calc = Calculation("add", 1, 2)
    calc.perform()
    d = calc.to_dict()
    assert set(d.keys()) == {"operation", "operand_a", "operand_b", "result", "timestamp"}

def test_to_dict_returns_correct_values():
    calc = Calculation("add", 1, 2)
    calc.perform()
    d = calc.to_dict()
    assert d["operation"] == "add"
    assert d["operand_a"] == 1
    assert d["operand_b"] == 2
    assert d["result"] == 3

def test_division_by_zero_raises():
    calc = Calculation("divide", 5, 0)
    with pytest.raises(DivisionByZeroError):
        calc.perform()

def test_invalid_operation_raises():
    calc = Calculation("squareroot", 4, 2)
    with pytest.raises(InvalidOperationError):
        calc.perform()