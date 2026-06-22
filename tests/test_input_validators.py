import pytest
from app.input_validators import validate_number, validate_operation, validate_inputs
from app.exceptions import InvalidInputError, InvalidOperationError

@pytest.mark.parametrize("value, expected", [
    ("3", 3.0),
    ("3.14", 3.14),
    ("-5", -5.0),
    ("0", 0.0),
    ("100", 100.0),
])
def test_validate_number_valid(value, expected):
    assert validate_number(value) == expected

@pytest.mark.parametrize("value", [
    "abc",
    "",
    "one",
    "1.2.3",
    None,
])
def test_validate_number_invalid(value):
    with pytest.raises(InvalidInputError):
        validate_number(value)

@pytest.mark.parametrize("op", [
    "add", "subtract", "multiply", "divide", "power", "root"
])
def test_validate_operation_valid(op):
    assert validate_operation(op) == op

@pytest.mark.parametrize("op", [
    "squareroot", "mod", "log", "", "ADD", "Divide"
])
def test_validate_operation_invalid(op):
    with pytest.raises(InvalidOperationError):
        validate_operation(op)

def test_validate_inputs_returns_correct_types():
    op, a, b = validate_inputs("add", "3", "4")
    assert op == "add"
    assert a == 3.0
    assert b == 4.0

def test_validate_inputs_invalid_operation():
    with pytest.raises(InvalidOperationError):
        validate_inputs("mod", "3", "4")

def test_validate_inputs_invalid_number():
    with pytest.raises(InvalidInputError):
        validate_inputs("add", "abc", "4")