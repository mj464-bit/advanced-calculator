import pytest
import os
from app.history import History
from app.calculation import Calculation
from app.exceptions import HistoryError

@pytest.fixture
def history():
    return History()

@pytest.fixture
def sample_calc():
    calc = Calculation("add", 3, 4)
    calc.perform()
    return calc

def test_initial_history_is_empty(history):
    assert history.is_empty()

def test_add_calculation(history, sample_calc):
    history.add(sample_calc)
    assert not history.is_empty()

def test_get_all_returns_dataframe(history, sample_calc):
    history.add(sample_calc)
    df = history.get_all()
    assert len(df) == 1
    assert df.iloc[0]["operation"] == "add"
    assert df.iloc[0]["result"] == 7

def test_clear_history(history, sample_calc):
    history.add(sample_calc)
    history.clear()
    assert history.is_empty()

def test_undo_last(history, sample_calc):
    history.add(sample_calc)
    history.undo_last()
    assert history.is_empty()

def test_undo_last_empty_raises(history):
    with pytest.raises(HistoryError):
        history.undo_last()

def test_save_and_load(history, sample_calc, tmp_path):
    history.add(sample_calc)
    filepath = str(tmp_path / "history.csv")
    history.save(filepath)
    new_history = History()
    new_history.load(filepath)
    assert not new_history.is_empty()

def test_load_missing_file_raises(history):
    with pytest.raises(HistoryError):
        history.load("nonexistent.csv")

def test_save_multiple_calculations(history, tmp_path):
    for op, a, b in [("add", 1, 2), ("multiply", 3, 4), ("subtract", 10, 5)]:
        calc = Calculation(op, a, b)
        calc.perform()
        history.add(calc)
    filepath = str(tmp_path / "history.csv")
    history.save(filepath)
    new_history = History()
    new_history.load(filepath)
    assert len(new_history.get_all()) == 3