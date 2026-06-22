from datetime import datetime
from app.operations import OperationFactory

class Calculation:
    """Represents a single calculation with its operands, operation, result, and timestamp."""

    def __init__(self, operation_name, a, b):
        self.operation_name = operation_name
        self.a = a
        self.b = b
        self.result = None
        self.timestamp = None

    def perform(self):
        """Executes the calculation and stores the result and timestamp."""
        operation = OperationFactory.create(self.operation_name)
        self.result = operation.execute(self.a, self.b)
        self.timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return self.result

    def to_dict(self):
        """Returns the calculation as a dictionary for storing in pandas DataFrame."""
        return {
            "operation": self.operation_name,
            "operand_a": self.a,
            "operand_b": self.b,
            "result": self.result,
            "timestamp": self.timestamp,
        }