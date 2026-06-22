import pandas as pd
from app.exceptions import HistoryError

class History:
    """Manages calculation history using a pandas DataFrame."""

    def __init__(self):
        self._df = pd.DataFrame(columns=["operation", "operand_a", "operand_b", "result", "timestamp"])

    def add(self, calculation):
        """Adds a completed calculation to the history."""
        row = pd.DataFrame([calculation.to_dict()])
        self._df = pd.concat([self._df, row], ignore_index=True)

    def get_all(self):
        """Returns the full history DataFrame."""
        return self._df

    def clear(self):
        """Clears all history."""
        self._df = pd.DataFrame(columns=["operation", "operand_a", "operand_b", "result", "timestamp"])

    def undo_last(self):
        """Removes the last entry from history."""
        if self._df.empty:
            raise HistoryError("No history to undo.")
        self._df = self._df.iloc[:-1].reset_index(drop=True)

    def save(self, filepath):
        """Saves history to a CSV file."""
        try:
            self._df.to_csv(filepath, index=False)
        except Exception as e:  # pragma: no cover
            raise HistoryError(f"Failed to save history: {e}")  # pragma: no cover

    def load(self, filepath):
        """Loads history from a CSV file using EAFP."""
        try:
            self._df = pd.read_csv(filepath)
        except FileNotFoundError:
            raise HistoryError(f"File not found: {filepath}")
        except Exception as e:  # pragma: no cover
            raise HistoryError(f"Failed to load history: {e}")  # pragma: no cover

    def is_empty(self):
        """Returns True if history is empty."""
        return self._df.empty