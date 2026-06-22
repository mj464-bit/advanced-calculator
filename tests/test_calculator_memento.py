import pytest
from app.history import History
from app.calculation import Calculation
from app.calculator_memento import Memento, MementoManager
from app.exceptions import HistoryError

@pytest.fixture
def history():
    return History()

@pytest.fixture
def manager(history):
    return MementoManager(history)

def make_calc(op, a, b):
    calc = Calculation(op, a, b)
    calc.perform()
    return calc

def test_initial_cannot_undo(manager):
    assert not manager.can_undo()

def test_initial_cannot_redo(manager):
    assert not manager.can_redo()

def test_save_snapshot_enables_undo(manager, history):
    manager.save_snapshot()
    assert manager.can_undo()

def test_undo_restores_previous_state(manager, history):
    manager.save_snapshot()
    history.add(make_calc("add", 1, 2))
    manager.save_snapshot()
    history.add(make_calc("multiply", 3, 4))
    manager.undo()
    assert len(history.get_all()) == 1

def test_undo_enables_redo(manager, history):
    manager.save_snapshot()
    history.add(make_calc("add", 1, 2))
    manager.save_snapshot()
    manager.undo()
    assert manager.can_redo()

def test_redo_reapplies_state(manager, history):
    manager.save_snapshot()
    history.add(make_calc("add", 1, 2))
    manager.save_snapshot()
    manager.undo()
    manager.redo()
    assert len(history.get_all()) == 1

def test_undo_empty_raises(manager):
    with pytest.raises(HistoryError):
        manager.undo()

def test_redo_empty_raises(manager):
    with pytest.raises(HistoryError):
        manager.redo()

def test_new_action_clears_redo(manager, history):
    manager.save_snapshot()
    history.add(make_calc("add", 1, 2))
    manager.save_snapshot()
    manager.undo()
    manager.save_snapshot()
    assert not manager.can_redo()

def test_memento_stores_independent_copy(history):
    history.add(make_calc("add", 1, 2))
    from app.calculator_memento import Memento
    snapshot = Memento(history.get_all())
    history.clear()
    restored = snapshot.get_snapshot()
    assert len(restored) == 1