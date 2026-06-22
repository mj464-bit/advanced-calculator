from abc import ABC, abstractmethod
from app.exceptions import DivisionByZeroError, InvalidOperationError

class Operation(ABC):
    """Abstract base class for all operations."""
    
    @abstractmethod
    def execute(self, a, b):
        pass  # pragma: no cover

class Addition(Operation):
    """Adds two numbers."""
    def execute(self, a, b):
        return a + b

class Subtraction(Operation):
    """Subtracts b from a."""
    def execute(self, a, b):
        return a - b

class Multiplication(Operation):
    """Multiplies two numbers."""
    def execute(self, a, b):
        return a * b

class Division(Operation):
    """Divides a by b."""
    def execute(self, a, b):
        if b == 0:
            raise DivisionByZeroError()
        return a / b

class Power(Operation):
    """Raises a to the power of b."""
    def execute(self, a, b):
        return a ** b

class Root(Operation):
    """Takes the b-th root of a."""
    def execute(self, a, b):
        if a < 0:
            raise InvalidOperationError("Cannot take root of a negative number.")
        return a ** (1 / b)

class OperationFactory:
    """Factory that returns the correct operation instance based on a string."""
    
    _operations = {
        "add": Addition,
        "subtract": Subtraction,
        "multiply": Multiplication,
        "divide": Division,
        "power": Power,
        "root": Root,
    }

    @staticmethod
    def create(operation_name):
        op_class = OperationFactory._operations.get(operation_name)
        if not op_class:
            raise InvalidOperationError(f"Unknown operation: {operation_name}")
        return op_class()