from app.exceptions import HistoryError

class Memento:
    """Stores a snapshot of the history DataFrame."""

    def __init__(self, df_snapshot):
        self._snapshot = df_snapshot.copy()

    def get_snapshot(self):
        """Returns the stored snapshot."""
        return self._snapshot.copy()


class MementoManager:
    """Manages undo and redo stacks using Memento snapshots."""

    def __init__(self, history):
        self._history = history
        self._undo_stack = []
        self._redo_stack = []

    def save_snapshot(self):
        """Saves current history state to the undo stack and clears redo stack."""
        snapshot = Memento(self._history.get_all())
        self._undo_stack.append(snapshot)
        self._redo_stack.clear()

    def undo(self):
        """Restores the previous state from the undo stack."""
        if not self._undo_stack:
            raise HistoryError("Nothing to undo.")
        current = Memento(self._history.get_all())
        self._redo_stack.append(current)
        previous = self._undo_stack.pop()
        self._history._df = previous.get_snapshot()

    def redo(self):
        """Re-applies a previously undone state from the redo stack."""
        if not self._redo_stack:
            raise HistoryError("Nothing to redo.")
        current = Memento(self._history.get_all())
        self._undo_stack.append(current)
        next_state = self._redo_stack.pop()
        self._history._df = next_state.get_snapshot()

    def can_undo(self):
        """Returns True if there is something to undo."""
        return len(self._undo_stack) > 0

    def can_redo(self):
        """Returns True if there is something to redo."""
        return len(self._redo_stack) > 0