import pytest
from app.operations import OperationFactory, Addition, Subtraction, Multiplication, Division, Power, Root
from app.exceptions import DivisionByZeroError, InvalidOperationError

@pytest.mark.parametrize("op, a, b, expected", [
    ("add", 3, 4, 7),
    ("add", -1, 1, 0),
    ("add", 0, 0, 0),
    ("subtract", 10, 4, 6),
    ("subtract", 0, 5, -5),
    ("multiply", 3, 4, 12),
    ("multiply", 0, 100, 0),
    ("divide", 10, 2, 5),
    ("divide", 9, 3, 3),
    ("power", 2, 3, 8),
    ("power", 5, 0, 1),
    ("root", 27, 3, 3),
    ("root", 4, 2, 2),
])
def test_operations(op, a, b, expected):
    operation = OperationFactory.create(op)
    assert operation.execute(a, b) == expected

def test_division_by_zero():
    op = OperationFactory.create("divide")
    with pytest.raises(DivisionByZeroError):
        op.execute(5, 0)

def test_root_of_negative():
    op = OperationFactory.create("root")
    with pytest.raises(InvalidOperationError):
        op.execute(-4, 2)

def test_invalid_operation():
    with pytest.raises(InvalidOperationError):
        OperationFactory.create("squareroot")

@pytest.mark.parametrize("op_name, expected_class", [
    ("add", Addition),
    ("subtract", Subtraction),
    ("multiply", Multiplication),
    ("divide", Division),
    ("power", Power),
    ("root", Root),
])
def test_factory_returns_correct_class(op_name, expected_class):
    op = OperationFactory.create(op_name)
    assert isinstance(op, expected_class)