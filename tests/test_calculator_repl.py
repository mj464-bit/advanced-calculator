import pytest
from unittest.mock import patch, MagicMock
from app.calculator_repl import Calculator, LoggingObserver, AutoSaveObserver, run_repl, print_help
from app.calculator_config import CalculatorConfig
from app.exceptions import HistoryError


@pytest.fixture
def config(monkeypatch):
    monkeypatch.setenv("HISTORY_FILE", "data/test_history.csv")
    monkeypatch.setenv("AUTO_SAVE", "false")
    monkeypatch.setenv("LOG_LEVEL", "INFO")
    from importlib import reload
    import app.calculator_config as cm
    reload(cm)
    return cm.CalculatorConfig()


@pytest.fixture
def calculator(config):
    return Calculator(config=config)


def test_compute_add(calculator):
    result = calculator.compute("add", "3", "4")
    assert result == 7.0


def test_compute_subtract(calculator):
    result = calculator.compute("subtract", "10", "3")
    assert result == 7.0


def test_compute_multiply(calculator):
    result = calculator.compute("multiply", "3", "4")
    assert result == 12.0


def test_compute_divide(calculator):
    result = calculator.compute("divide", "10", "2")
    assert result == 5.0


def test_compute_power(calculator):
    result = calculator.compute("power", "2", "3")
    assert result == 8.0


def test_compute_root(calculator):
    result = calculator.compute("root", "4", "2")
    assert result == 2.0


def test_undo(calculator):
    calculator.compute("add", "1", "2")
    calculator.undo()
    assert calculator.history.is_empty()


def test_redo(calculator):
    calculator.compute("add", "1", "2")
    calculator.undo()
    calculator.redo()
    assert not calculator.history.is_empty()


def test_clear_history(calculator, capsys):
    calculator.compute("add", "1", "2")
    calculator.clear_history()
    assert calculator.history.is_empty()
    captured = capsys.readouterr()
    assert "cleared" in captured.out


def test_show_history_empty(calculator, capsys):
    calculator.show_history()
    captured = capsys.readouterr()
    assert "No history" in captured.out


def test_show_history_with_data(calculator, capsys):
    calculator.compute("add", "1", "2")
    calculator.show_history()
    captured = capsys.readouterr()
    assert "add" in captured.out


def test_logging_observer(calculator, capsys):
    calculator.compute("add", "2", "3")
    captured = capsys.readouterr()
    assert "[LOG]" in captured.out


def test_undo_empty_prints_error(calculator, capsys):
    with patch.object(calculator.memento_manager, "undo", side_effect=HistoryError("Nothing to undo.")):
        calculator.undo()
    captured = capsys.readouterr()
    assert "Error" in captured.out or "undo" in captured.out.lower()


def test_redo_empty_prints_error(calculator, capsys):
    with patch.object(calculator.memento_manager, "redo", side_effect=HistoryError("Nothing to redo.")):
        calculator.redo()
    captured = capsys.readouterr()
    assert "Error" in captured.out or "redo" in captured.out.lower()


def test_save_history(calculator, capsys, tmp_path):
    calculator.config.history_file = str(tmp_path / "data" / "history.csv")
    calculator.compute("add", "1", "2")
    calculator.save_history()
    captured = capsys.readouterr()
    assert "saved" in captured.out.lower()


def test_load_history(calculator, capsys, tmp_path):
    calculator.config.history_file = str(tmp_path / "data" / "history.csv")
    calculator.load_history()
    captured = capsys.readouterr()
    assert "could not" in captured.out.lower()


def test_print_help(capsys):
    print_help()
    captured = capsys.readouterr()
    assert "Commands" in captured.out


def test_repl_exit(capsys):
    with patch("builtins.input", side_effect=["exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


def test_repl_help(capsys):
    with patch("builtins.input", side_effect=["help", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Commands" in captured.out


def test_repl_compute(capsys):
    with patch("builtins.input", side_effect=["add 3 4", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "7" in captured.out


def test_repl_invalid_command(capsys):
    with patch("builtins.input", side_effect=["blah", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Unknown command" in captured.out


def test_repl_missing_args(capsys):
    with patch("builtins.input", side_effect=["add 3", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Usage" in captured.out


def test_repl_division_by_zero(capsys):
    with patch("builtins.input", side_effect=["divide 5 0", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_undo(capsys):
    with patch("builtins.input", side_effect=["add 1 2", "undo", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Undo" in captured.out


def test_repl_redo(capsys):
    with patch("builtins.input", side_effect=["add 1 2", "undo", "redo", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Redo" in captured.out


def test_repl_history(capsys):
    with patch("builtins.input", side_effect=["add 1 2", "history", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "add" in captured.out


def test_repl_clear(capsys):
    with patch("builtins.input", side_effect=["add 1 2", "clear", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "cleared" in captured.out.lower()


def test_repl_empty_input(capsys):
    with patch("builtins.input", side_effect=["", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Goodbye" in captured.out


def test_repl_eof(capsys):
    with patch("builtins.input", side_effect=EOFError):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Exiting" in captured.out


def test_auto_save_observer(tmp_path):
    from app.history import History
    from app.calculation import Calculation
    history = History()
    filepath = str(tmp_path / "data" / "history.csv")
    observer = AutoSaveObserver(history, filepath)
    calc = Calculation("add", 1, 2)
    calc.perform()
    history.add(calc)
    observer.update(calc)
    import os
    assert os.path.exists(filepath)


def test_repl_undo_error(capsys):
    with patch("builtins.input", side_effect=["undo", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_redo_error(capsys):
    with patch("builtins.input", side_effect=["redo", "exit"]):
        run_repl(Calculator(config=MagicMock(
            history_file="data/test.csv",
            auto_save=False,
            log_level="INFO"
        )))
    captured = capsys.readouterr()
    assert "Error" in captured.out


def test_repl_save(capsys, tmp_path):
    with patch("builtins.input", side_effect=["save", "exit"]):
        calc = Calculator(config=MagicMock(
            history_file=str(tmp_path / "data" / "history.csv"),
            auto_save=False,
            log_level="INFO"
        ))
        run_repl(calc)
    captured = capsys.readouterr()
    assert "saved" in captured.out.lower()


def test_repl_load(capsys, tmp_path):
    with patch("builtins.input", side_effect=["load", "exit"]):
        calc = Calculator(config=MagicMock(
            history_file=str(tmp_path / "data" / "history.csv"),
            auto_save=False,
            log_level="INFO"
        ))
        run_repl(calc)
    captured = capsys.readouterr()
    assert "could not" in captured.out.lower() or "loaded" in captured.out.lower()