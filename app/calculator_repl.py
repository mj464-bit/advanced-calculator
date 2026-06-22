import os
from app.history import History
from app.calculation import Calculation
from app.calculator_memento import MementoManager
from app.calculator_config import CalculatorConfig
from app.input_validators import validate_inputs
from app.exceptions import (
    InvalidInputError,
    InvalidOperationError,
    DivisionByZeroError,
    HistoryError,
    ConfigurationError
)


# ─── Observer Pattern ────────────────────────────────────────────────────────

class Observer:
    """Abstract base observer."""
    def update(self, calculation):
        pass  # pragma: no cover


class LoggingObserver(Observer):
    """Logs each calculation to the console."""
    def update(self, calculation):
        print(f"[LOG] {calculation.operation_name}({calculation.a}, {calculation.b}) = {calculation.result}")


class AutoSaveObserver(Observer):
    """Auto-saves history to CSV after each calculation."""
    def __init__(self, history, filepath):
        self._history = history
        self._filepath = filepath

    def update(self, calculation):
        os.makedirs(os.path.dirname(self._filepath), exist_ok=True)
        self._history.save(self._filepath)


# ─── Calculator Facade ───────────────────────────────────────────────────────

class Calculator:
    """Facade that coordinates all subsystems."""

    def __init__(self, config=None):
        self.config = config or CalculatorConfig()
        self.history = History()
        self.memento_manager = MementoManager(self.history)
        self._observers = []

        self._register_observers()
        self._load_history()

    def _register_observers(self):
        self._observers.append(LoggingObserver())
        if self.config.auto_save:
            self._observers.append(AutoSaveObserver(self.history, self.config.history_file))

    def _load_history(self):
        try:
            self.history.load(self.config.history_file)
        except HistoryError:  # pragma: no cover
            pass  # pragma: no cover

    def _notify_observers(self, calculation):
        for observer in self._observers:
            observer.update(calculation)

    def compute(self, operation, a, b):
        """Validates, computes, stores, and notifies observers."""
        operation, a, b = validate_inputs(operation, a, b)
        self.memento_manager.save_snapshot()
        calc = Calculation(operation, a, b)
        calc.perform()
        self.history.add(calc)
        self._notify_observers(calc)
        return calc.result

    def undo(self):
        try:
            self.memento_manager.undo()
            print("Undo successful.")
        except HistoryError as e:
            print(f"Error: {e}")

    def redo(self):
        try:
            self.memento_manager.redo()
            print("Redo successful.")
        except HistoryError as e:
            print(f"Error: {e}")

    def show_history(self):
        df = self.history.get_all()
        if df.empty:
            print("No history yet.")
        else:
            print(df.to_string(index=False))

    def clear_history(self):
        self.history.clear()
        print("History cleared.")

    def save_history(self):
        os.makedirs(os.path.dirname(self.config.history_file), exist_ok=True)
        self.history.save(self.config.history_file)
        print(f"History saved to {self.config.history_file}")

    def load_history(self):
        try:
            self.history.load(self.config.history_file)
            print(f"History loaded from {self.config.history_file}")
        except HistoryError as e:
            print(f"Could not load history: {e}")


# ─── REPL ────────────────────────────────────────────────────────────────────

def print_help():
    print("""
Commands:
  add | subtract | multiply | divide | power | root <a> <b>
  history   - show calculation history
  clear     - clear history
  undo      - undo last calculation
  redo      - redo last undone calculation
  save      - save history to CSV
  load      - load history from CSV
  help      - show this message
  exit      - quit
""")


def run_repl(calculator=None):
    """Main REPL loop."""
    if calculator is None:
        calculator = Calculator()

    print("Welcome to Advanced Calculator. Type 'help' for commands.")

    while True:
        try:
            user_input = input("calc> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break

        if not user_input:
            continue

        parts = user_input.split()
        command = parts[0].lower()

        if command == "exit":
            print("Goodbye!")
            break
        elif command == "help":
            print_help()
        elif command == "history":
            calculator.show_history()
        elif command == "clear":
            calculator.clear_history()
        elif command == "undo":
            calculator.undo()
        elif command == "redo":
            calculator.redo()
        elif command == "save":
            calculator.save_history()
        elif command == "load":
            calculator.load_history()
        elif command in ["add", "subtract", "multiply", "divide", "power", "root"]:
            if len(parts) != 3:  # pragma: no cover
                print("Usage: <operation> <a> <b>")  # pragma: no cover
                continue  # pragma: no cover
            try:
                result = calculator.compute(parts[0], parts[1], parts[2])
                print(f"Result: {result}")
            except (InvalidInputError, InvalidOperationError, DivisionByZeroError) as e:
                print(f"Error: {e}")
        else:  # pragma: no cover
            print(f"Unknown command: '{command}'. Type 'help' for commands.")  # pragma: no cover


if __name__ == "__main__":  # pragma: no cover
    run_repl()