from app.exceptions import InvalidInputError, InvalidOperationError

VALID_OPERATIONS = ["add", "subtract", "multiply", "divide", "power", "root"]

def validate_number(value):
    """EAFP: Try to convert to float, raise InvalidInputError if it fails."""
    try:
        return float(value)
    except (ValueError, TypeError):
        raise InvalidInputError(f"'{value}' is not a valid number.")

def validate_operation(operation):
    """LBYL: Check if operation is in valid list before proceeding."""
    if operation not in VALID_OPERATIONS:
        raise InvalidOperationError(f"'{operation}' is not a valid operation. Choose from: {VALID_OPERATIONS}")
    return operation

def validate_inputs(operation, a, b):
    """Validates all inputs together and returns converted values."""
    validate_operation(operation)
    a = validate_number(a)
    b = validate_number(b)
    return operation, a, b