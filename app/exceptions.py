class InvalidInputError(Exception):
    """Raised when user input cannot be parsed as a number."""
    def __init__(self, message="Invalid input provided."):
        super().__init__(message)

class InvalidOperationError(Exception):
    """Raised when an unrecognized operation is requested."""
    def __init__(self, message="Invalid operation."):
        super().__init__(message)

class DivisionByZeroError(Exception):
    """Raised when division by zero is attempted."""
    def __init__(self, message="Cannot divide by zero."):
        super().__init__(message)

class HistoryError(Exception):
    """Raised when history save or load fails."""
    def __init__(self, message="History operation failed."):
        super().__init__(message)

class ConfigurationError(Exception):
    """Raised when a required config value is missing or invalid."""
    def __init__(self, message="Configuration error."):
        super().__init__(message)
