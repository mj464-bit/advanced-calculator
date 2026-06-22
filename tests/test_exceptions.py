import pytest
from app.exceptions import (
    InvalidInputError,
    InvalidOperationError,
    DivisionByZeroError,
    HistoryError,
    ConfigurationError
)

@pytest.mark.parametrize("exception_class, default_message", [
    (InvalidInputError, "Invalid input provided."),
    (InvalidOperationError, "Invalid operation."),
    (DivisionByZeroError, "Cannot divide by zero."),
    (HistoryError, "History operation failed."),
    (ConfigurationError, "Configuration error."),
])
def test_default_messages(exception_class, default_message):
    ex = exception_class()
    assert str(ex) == default_message

@pytest.mark.parametrize("exception_class", [
    InvalidInputError,
    InvalidOperationError,
    DivisionByZeroError,
    HistoryError,
    ConfigurationError,
])
def test_custom_messages(exception_class):
    ex = exception_class("custom error")
    assert str(ex) == "custom error"

@pytest.mark.parametrize("exception_class", [
    InvalidInputError,
    InvalidOperationError,
    DivisionByZeroError,
    HistoryError,
    ConfigurationError,
])
def test_is_exception(exception_class):
    assert issubclass(exception_class, Exception)

@pytest.mark.parametrize("exception_class", [
    InvalidInputError,
    InvalidOperationError,
    DivisionByZeroError,
    HistoryError,
    ConfigurationError,
])
def test_can_be_raised_and_caught(exception_class):
    with pytest.raises(exception_class):
        raise exception_class()